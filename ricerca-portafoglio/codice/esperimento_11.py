"""Protocol 11: rebalancing rules for the risky part of Equilibrata (R0 never, R1 yearly, R2 bands 5pp, R3 yearly for 3 years then never),
simulated asset by asset on each path; anatomy of the 1-in-20 drawdown. -> esperimenti/E11_ribilanciamento.json"""
import json
from collections import Counter
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
ns = {"__file__": str(ROOT / "codice/esperimento_08.py")}
exec((ROOT / "codice/esperimento_08.py").read_text().split("INF = {")[0], ns)
W, SC, NP, IDX, PP, cash, CAP, FLOOR_F, shift, yl = (ns[k] for k in "W SC NP IDX PP cash CAP FLOOR_F shift yl".split())
E08 = json.loads((ROOT / "esperimenti/E08_tre_opzioni.json").read_text())
AS = ["AZ", "INNOV", "ORO"]; TW = np.array([.5, .25, .25]); TER = np.array([.0020, .0035, .0015]); BOLLO, TRADE, TAX = .002, .001, .26
INF = 1.035; b = 250000 / FLOOR_F / CAP; r = 1 - b
def simulate(rets, rule):
    """rets: NP x 120 x 3 monthly returns. Returns dict of paths: risky gross value, latent tax, taxes paid."""
    h = np.tile(r * TW, (NP, 1)); basis = h.copy(); paid = np.zeros(NP); Vr = np.empty((NP, 120)); trades = 0
    for t in range(120):
        h = h * (1 + rets[:, t, :]) * (1 - TER / 12) * (1 - BOLLO / 12)
        m = t + 1
        if m < 120:
            v = h.sum(1, keepdims=True)
            if rule == "R1": do = np.full(NP, m % 12 == 0)
            elif rule == "R3": do = np.full(NP, m % 12 == 0 and m <= 36)
            elif rule == "R2": do = (np.abs(h / v - TW) > .05).any(1)
            else: do = np.zeros(NP, bool)
            if do.any():
                d = np.where(do[:, None], TW * v - h, 0.0); sell = np.clip(-d, 0, None)
                frac = np.where(h > 0, sell / np.where(h > 0, h, 1), 0); gain = sell - basis * frac
                tax = TAX * np.clip(gain, 0, None).sum(1); tc = TRADE * np.abs(d).sum(1) + tax
                basis = basis * (1 - frac) + np.clip(d, 0, None); h = h + d
                sc = ((v[:, 0] - tc) / v[:, 0])[:, None]; h *= sc; basis *= sc; paid += tax; trades += int(do.sum())
        Vr[:, t] = h.sum(1)
    latent = TAX * np.clip(h - basis, 0, None).sum(1)
    return Vr, Vr[:, -1] - latent, paid, h / h.sum(1, keepdims=True), trades / NP
out = dict(btp_quota=b, regole={}, criterio={}, anatomia={})
P = lambda x, q: float(np.percentile(x, q))
for sc, tg in SC.items():
    d = W.copy()
    for a, t in tg.items(): d[a] = shift(W[a], t)
    rets = np.stack([d[a].values[IDX] for a in AS], axis=2)
    out["regole"][sc] = {}
    for rule in ("R0", "R1", "R2", "R3"):
        Vr, rnet, paid, wend, ntr = simulate(rets, rule)
        V = b * (PP + cash) + Vr; V1 = np.concatenate([np.ones((NP, 1)), V], 1); dd = 1 - V1 / np.maximum.accumulate(V1, 1); mdd = dd.max(1)
        fin = CAP * (b * (1 + cash[-1]) + rnet)
        out["regole"][sc][rule] = dict(finale={q: round(P(fin, q)) for q in (5, 25, 50, 75, 95)}, finale_oggi_tipico=round(P(fin, 50) / INF ** 10),
            p400=float((fin >= 400000).mean()), p_perde_potere=float((fin < CAP * INF ** 10).mean()),
            calo_tipico=P(mdd, 50), calo_1su20=P(mdd, 95), p_calo_15=float((mdd > .15).mean()),
            p_sotto_250k_dopo_3_anni=float((V[:, 36:] < 1).any(1).mean()), p_sotto_250k_mai=float((V < 1).any(1).mean()),
            tasse_pagate_lungo_la_strada=round(float(paid.mean() * CAP)), ribilanciamenti_medi=ntr,
            peso_finale_oro=float(np.median(wend[:, 2])), peso_finale_tech=float(np.median(wend[:, 1])), peso_finale_oro_1su20=P(wend[:, 2], 95))
        o = out["regole"][sc][rule]
        print(sc, rule, o["finale"][50] // 1000, o["finale"][5] // 1000, round(o["calo_1su20"], 3), round(o["p_sotto_250k_dopo_3_anni"], 3), round(o["p_perde_potere"], 2), o["tasse_pagate_lungo_la_strada"], round(o["peso_finale_oro"], 2))
        if rule == "R1" and sc == "base":
            # anatomy of the 1-in-20 drawdown
            tt = dd.argmax(1); bad = mdd >= P(mdd, 95); ix = np.where(bad)[0]
            tp = np.array([int(np.argmax(V1[p, :tt[p] + 1])) for p in ix]); tb = tt[ix]
            B1 = np.concatenate([np.ones((NP, 1)), PP + cash], 1); R1v = np.concatenate([np.full((NP, 1), r), Vr], 1); Y1 = np.concatenate([np.full((NP, 1), ns["YLD"]), yl], 1)
            dB = b * (B1[ix, tb] - B1[ix, tp]) / V1[ix, tp]; dR = (R1v[ix, tb] - R1v[ix, tp]) / V1[ix, tp]; dy_ = Y1[ix, tb] - Y1[ix, tp]
            yrs = Counter()
            for p, a0, a1 in zip(ix, tp, tb):
                for m in range(a0, a1): yrs[str(W.index[IDX[p, m]].year)] += 1
            tot = sum(yrs.values())
            out["anatomia"] = dict(n_percorsi=int(bad.sum()), calo_medio=float(mdd[bad].mean()), da_btp=float(dB.mean()), da_rischio=float(dR.mean()),
                                   rialzo_rendimento_btp=float(np.median(dy_)), mesi_alla_discesa=float(np.median(tb - tp)), anno_del_fondo_mediano=float(np.median(tb) / 12),
                                   anni_storici=[(y, round(c / tot, 3)) for y, c in yrs.most_common(8)])
            print("ANATOMIA", out["anatomia"])
    e = E08["scenari"][sc]["Equilibrata"]["finale"]; print("   E08 Equilibrata (pesi fissi)", e["50"] // 1000, e["5"] // 1000)
for rule in ("R0", "R2", "R3"):
    ok = {}
    for sc in SC:
        a, c = out["regole"][sc][rule], out["regole"][sc]["R1"]
        ok[sc] = dict(c1=a["finale"][50] >= c["finale"][50], c2=a["finale"][5] >= c["finale"][5] * .99, c3=a["calo_1su20"] <= c["calo_1su20"] + .01,
                      c4=a["p_sotto_250k_dopo_3_anni"] <= c["p_sotto_250k_dopo_3_anni"] + .01)
    out["criterio"][rule] = dict(dettaglio=ok, sostituisce_R1=all(all(v.values()) for v in ok.values()))
    print(rule, out["criterio"][rule])
(ROOT / "esperimenti/E11_ribilanciamento.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
