"""Protocol 12: harsh futures (pessimista, decennio perduto, disastro), BTP 1.5x rate volatility, inflation 2-6%,
rebalancing rules R0-R3 with counts, Solo BTP and S&P 500 comparison, alternative floors. -> esperimenti/E12_futuri_duri.json"""
import json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
g = {"__file__": str(ROOT / "codice/esperimento_11.py")}
exec((ROOT / "codice/esperimento_11.py").read_text().split("out = dict(")[0], g)
ns, W, NP, IDX, PP, cash, CAP, shift, simulate, b, AS = (g[k] for k in "ns W NP IDX PP cash CAP shift simulate b AS".split())
YLD, dy, grid, price, SP = ns["YLD"], ns["dy"], ns["grid"], ns["price"], ns["SP"]
SC = {"pessimista": dict(AZ=.04, INNOV=.04, ORO=.02), "decennio_perduto": dict(AZ=.0, INNOV=-.03, ORO=.0),
      "disastro": dict(AZ=-.04, INNOV=-.08, ORO=-.03)}
INFL = {"2%": 1.02, "3,5%": 1.035, "4,5%": 1.045, "6%": 1.06}
P = lambda x, q: float(np.percentile(x, q))
def mdd(V):
    V1 = np.concatenate([np.ones((len(V), 1)), V], 1); return (1 - V1 / np.maximum.accumulate(V1, 1)).max(1)
# B. nervous BTP: 1.5x monthly yield changes
yl2 = YLD + 1.5 * np.cumsum(dy[IDX], axis=1); PP2 = np.empty_like(yl2)
for j in range(120):
    m = 119 - j; tab = np.array([price(v, m) for v in grid]); PP2[:, j] = np.interp(np.clip(yl2[:, j], -.02, .15), grid, tab)
solo_fin = CAP * (1 + cash[-1])
out = dict(btp_quota=b, futuri=SC, inflazioni=list(INFL), regole={}, criterio={}, solo_btp={}, sp500={}, paracadute={})
for nb, PPx in (("normale", PP), ("nervoso", PP2)):
    Vs = PPx + cash; out["solo_btp"][nb] = dict(finale=round(solo_fin), calo_1su20=P(mdd(Vs), 95), calo_peggiore=float(mdd(Vs).max()),
                                                 p_sotto_250k_dopo_3_anni=float((Vs[:, 36:] < 1).any(1).mean()))
out["solo_btp"]["oggi"] = {k: round(solo_fin / v ** 10) for k, v in INFL.items()}
for sc, tg in SC.items():
    d = W.copy()
    for a, t in tg.items(): d[a] = shift(W[a], t)
    rets = np.stack([d[a].values[IDX] for a in AS], axis=2)
    out["regole"][sc] = {}
    for rule in ("R0", "R1", "R2", "R3"):
        Vr, rnet, paid, wend, ntr = simulate(rets, rule)
        fin = CAP * (b * (1 + cash[-1]) + rnet); o = {}
        for nb, PPx in (("normale", PP), ("nervoso", PP2)):
            V = b * (PPx + cash) + Vr; dd = mdd(V)
            o[nb] = dict(calo_tipico=P(dd, 50), calo_1su20=P(dd, 95), calo_peggiore=float(dd.max()), p_calo_15=float((dd > .15).mean()),
                         p_sotto_250k_dopo_3_anni=float((V[:, 36:] < 1).any(1).mean()), p_sotto_250k_mai=float((V < 1).any(1).mean()))
        o.update(finale={q: round(P(fin, q)) for q in (5, 50, 95)}, finale_minimo=round(float(fin.min())), p400=float((fin >= 400000).mean()),
                 oggi_tipico={k: round(P(fin, 50) / v ** 10) for k, v in INFL.items()},
                 oggi_1su20={k: round(P(fin, 5) / v ** 10) for k, v in INFL.items()},
                 p_perde_potere={k: float((fin < CAP * v ** 10).mean()) for k, v in INFL.items()},
                 p_sotto_solo_btp=float((fin < solo_fin).mean()), tasse_pagate=round(float(paid.mean() * CAP)), ribilanciamenti_medi=ntr)
        out["regole"][sc][rule] = o
        print(sc, rule, o["finale"], o["finale_minimo"], round(o["normale"]["calo_1su20"], 3), round(o["nervoso"]["calo_1su20"], 3),
              round(o["normale"]["p_sotto_250k_dopo_3_anni"], 3), round(o["p_sotto_solo_btp"], 2), o["tasse_pagate"], round(ntr, 1))
    # S&P 500 all-in, same target as world equities
    r = shift(SP, tg["AZ"]).values[IDX]; v = np.cumprod((1 + r) * (1 - (.0007 + .002) / 12), axis=1); net = CAP * (v[:, -1] - .26 * np.clip(v[:, -1] - 1, 0, None))
    out["sp500"][sc] = dict(finale={q: round(P(net, q)) for q in (5, 50, 95)}, calo_tipico=P(mdd(v), 50), calo_1su20=P(mdd(v), 95),
                           p_sotto_250k_fine=float((net < CAP).mean()), oggi_tipico_3_5=round(P(net, 50) / 1.035 ** 10))
    print("  S&P", out["sp500"][sc])
for rule in ("R0", "R2", "R3"):
    ok = {}
    for sc in SC:
        a, c = out["regole"][sc][rule], out["regole"][sc]["R1"]
        ok[sc] = dict(c1=a["finale"][50] >= c["finale"][50], c2=a["finale"][5] >= c["finale"][5] * .99,
                      c3=a["normale"]["calo_1su20"] <= c["normale"]["calo_1su20"] + .01,
                      c4=a["normale"]["p_sotto_250k_dopo_3_anni"] <= c["normale"]["p_sotto_250k_dopo_3_anni"] + .01)
    out["criterio"][rule] = dict(dettaglio=ok, sostituisce_R1=all(all(v.values()) for v in ok.values()))
    print(rule, out["criterio"][rule]["sostituisce_R1"], ok)
out["criterio"]["paracadute_regge"] = all(out["regole"][sc][r]["finale_minimo"] >= 250000 for sc in SC for r in ("R0", "R1", "R2", "R3"))
out["criterio"]["calo_nervoso_oltre_20"] = {sc: out["regole"][sc]["R1"]["nervoso"]["calo_1su20"] > .20 for sc in SC}
# E. alternative floors (deterministic)
ff = lambda y: 1 + 10 * y * .875 - 10 * .002
STATI = {"Italia": .0428, "Spagna": .0382, "Portogallo": .0372, "Germania": .0334, "Francia": .0471}
par = {k: dict(rendimento=y, serve=round(250000 / ff(y)), resta_a_rischio=round(CAP - 250000 / ff(y))) for k, y in STATI.items()}
y5 = (STATI["Italia"] + STATI["Germania"]) / 2; par["Meta_Italia_meta_Germania"] = dict(rendimento=y5, serve=round(250000 / ff(y5)), resta_a_rischio=round(CAP - 250000 / ff(y5)))
out["paracadute"]["stati"] = par
amt = CAP * b; RR = .0165
def linker(i):   # nominal value in 2036 of amt in BTP€i at real yield RR, tax 12.5% on nominal gain, stamp 0.2%/yr
    gross = (1 + RR) ** 10 * i ** 10; return amt * (1 + (gross - 1) * .875) * (1 - .002) ** 10
nominal = amt * ff(YLD)
lk = {k: dict(btp_nominale_oggi=round(nominal / v ** 10), btpei_oggi=round(linker(v) / v ** 10), btpei_nominale=round(linker(v))) for k, v in INFL.items()}
lo, hi = 1.0, 1.08
for _ in range(60):
    m = (lo + hi) / 2; (lo, hi) = (m, hi) if linker(m) < nominal else (lo, m)
out["paracadute"]["btpei"] = dict(importo=round(amt), rendimento_reale=RR, per_inflazione=lk, inflazione_pareggio=round(lo - 1, 4),
                                  minimo_nominale_deflazione_zero=round(linker(1.0)))
print(json.dumps(out["paracadute"], indent=1)); print(out["solo_btp"]); print(out["criterio"]["paracadute_regge"], out["criterio"]["calo_nervoso_oltre_20"])
(ROOT / "esperimenti/E12_futuri_duri.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
