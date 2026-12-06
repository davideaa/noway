"""Protocol 08: the 3 final options under 3 futures (last-20-year months), availability over time. -> esperimenti/E08_tre_opzioni.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from dati import fred, month_end, usd_per_eur
from simula import run, TAX
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_parquet(ROOT / "dati/processed/mensile_02.parquet"); W = df.iloc[-240:].copy(); n = len(W)
g = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
def shift(s, t):
    lo, hi = -.05, .05
    for _ in range(60):
        k = (lo + hi) / 2; (lo, hi) = (k, hi) if g(s + k) < t else (lo, k)
    return s + k
CPN, YLD, CAP = .0428 * .875, .0428, 250000   # 4,28%: mercato 4/12/2026 (era 4,68% = media mensile OCSE di ottobre, deviazione P11)
FLOOR_F = 1 + 10 * CPN - 10 * .002                     # guaranteed, no reinvestment
SC = {"base": dict(BTP=YLD, LIQ=.026), "prudente": dict(AZ=.06, INNOV=.06, ORO=.04, BTP=YLD, LIQ=.026),
      "pessimista": dict(AZ=.04, INNOV=.04, ORO=.02, BTP=YLD, LIQ=.026)}
RISKY = dict(AZ=.5, INNOV=.25, ORO=.25); A = dict(AZ=.1, INNOV=.1, ORO=.3, BTP=.25, LIQ=.25)
NP = 10000; rng = np.random.default_rng(8)
IDX = ((rng.integers(0, n, size=(NP, 10))[:, :, None] + np.arange(12)) % n).reshape(NP, -1)
# S&P 500 proxy: French US market, EUR (deviation P08.1)
ns = {"__file__": str(ROOT / "codice/esperimento_06.py")}; exec(open(ROOT / "codice/esperimento_06.py").read().split("dates = ")[0], ns)
fx = usd_per_eur(); fxr = fx.shift(1) / fx
mk = ((ns["vw"] * ns["cap"]).sum(axis=1) / ns["cap"].sum(axis=1)).dropna()
SP = ((1 + mk) * fxr.reindex(mk.index) - 1).reindex(W.index)
assert SP.notna().all()
SP_TER = .0007
def sp_net_paths(r):
    v = np.cumprod((1 + r[IDX]) * (1 - (SP_TER + .002) / 12), axis=1); return v, v - .26 * np.clip(v - 1, 0, None)
# bond price path, BTP bought today at par and held
y = fred("IRLTLT01ITM156N"); y.index = month_end(y.index); dy = (y.diff() / 100).reindex(W.index).fillna(0).to_numpy(copy=True); dy = dy - dy.mean()
yl = YLD + np.cumsum(dy[IDX], axis=1)
def price(yv, m):
    if m == 0: return 1.0
    t = np.arange(m % 12 or 12, m + 1, 12) / 12
    return float(sum(YLD / (1 + yv) ** s for s in t) + 1 / (1 + yv) ** t[-1])
grid = np.linspace(-.02, .15, 341); PP = np.empty_like(yl)
for j in range(120):
    m = 119 - j; tab = np.array([price(v, m) for v in grid]); PP[:, j] = np.interp(np.clip(yl[:, j], -.02, .15), grid, tab)
liq_m = (1 + .026 * .875) ** (1 / 12)
cash = np.zeros(120); c = 0.0                          # coupons (net) minus stamp duty, kept in cash, per 1 € of BTP
for t in range(120):
    c *= liq_m
    if (t + 1) % 12 == 0: c += CPN - .002
    cash[t] = c
INF = {"3,5%": 1.035, "4,5%": 1.045}  # 3,5% centrale su richiesta di Davide (6/12) (storia IT: 2,1% 20 anni, 2,5% dal 1991, 4,3% ultimi 5)
PCT = (5, 25, 50, 75, 95)
def pct(x): return {p: round(float(np.percentile(x, p))) for p in PCT}
def mdd(v):
    v = np.concatenate([np.ones((NP, 1)), v], 1); return (1 - v / np.maximum.accumulate(v, 1)).max(1)
out = dict(pavimento_fattore=FLOOR_F, btp_solo_garantito=round(CAP * FLOOR_F), btp_solo_con_cedole_in_liquidita=round(CAP * (1 + cash[-1])), finestra=[str(W.index[0].date()), str(W.index[-1].date())], scenari={})
for sc, tg in SC.items():
    d = W.copy()
    for a, t in tg.items(): d[a] = shift(W[a], t)
    rg = np.cumprod(1 + run(d, RISKY).ret.values[IDX], axis=1); rn = rg - .26 * np.clip(rg - 1, 0, None)
    ag = np.cumprod(1 + run(d, A).ret.values[IDX], axis=1); an = ag - sum(A[k] * TAX[k] for k in A) * np.clip(ag - 1, 0, None)
    res = {}
    for nome, floor in (("Tranquilla", 300000), ("Equilibrata", 250000), ("Crescita", None)):
        if floor:
            b = floor / FLOOR_F / CAP; r = 1 - b
            netp = CAP * (b * (PP + cash) + r * rn); gross = b * (PP + cash) + r * rg
            liq = {f"{y}": dict(libero_senza_toccare_pavimento=pct(CAP * r * rn[:, 12 * y - 1]), cedole_in_cassa=round(CAP * b * cash[12 * y - 1]),
                               btp_prezzo_su_100=dict(mediana=round(float(np.median(PP[:, 12 * y - 1])) * 100, 1), caso_brutto=round(float(np.percentile(PP[:, 12 * y - 1], 5)) * 100, 1),
                                                      p_sotto_100=float((PP[:, 12 * y - 1] < 1).mean())),
                               totale_se_vendi_tutto=pct(netp[:, 12 * y - 1])) for y in (1, 3, 5, 7)}
            comp = dict(btp=b, rischio=r, btp_euro=round(CAP * b), rischio_euro=round(CAP * r))
        else:
            netp = CAP * an; gross = ag
            liq = {f"{y}": dict(subito_liquidita_bot=round(CAP * .25), totale_se_vendi_tutto=pct(netp[:, 12 * y - 1]), p_sotto_250k=float((netp[:, 12 * y - 1] < CAP).mean())) for y in (1, 3, 5, 7)}
            comp = A
        fin = netp[:, -1]; dd = mdd(gross)
        fan = [[CAP] * 5] + [[round(float(np.percentile(netp[:, 12 * t - 1], p))) for p in PCT] for t in range(1, 11)]
        res[nome] = dict(composizione=comp, pavimento=floor, finale=pct(fin), finale_oggi=pct(fin / 1.035 ** 10), p400=float((fin >= 400000).mean()),
                         p_perdita_potere=float((fin < CAP * 1.035 ** 10).mean()), p_perdita_potere_stress=float((fin < CAP * 1.045 ** 10).mean()),
                         p_sotto_btp_solo=float((fin < CAP * (1 + cash[-1])).mean()), calo=dict(mediana=float(np.median(dd)), caso_brutto=float(np.percentile(dd, 95)), p_oltre_15=float((dd > .15).mean())),
                         ventaglio=fan, disponibilita=liq)
    spr = shift(SP, {"base": g(SP), "prudente": .06, "pessimista": .04}[sc]).values
    sg_, sn = sp_net_paths(spr); netp = CAP * sn; fin = netp[:, -1]; dd = mdd(sg_)
    res["S&P 500"] = dict(composizione={"SP500": 1.0}, pavimento=None, finale=pct(fin), finale_oggi=pct(fin / 1.035 ** 10), p400=float((fin >= 400000).mean()),
                          p_perdita_potere=float((fin < CAP * 1.035 ** 10).mean()), p_perdita_potere_stress=float((fin < CAP * 1.045 ** 10).mean()),
                          p_sotto_btp_solo=float((fin < CAP * (1 + cash[-1])).mean()), calo=dict(mediana=float(np.median(dd)), caso_brutto=float(np.percentile(dd, 95)), p_oltre_15=float((dd > .15).mean())),
                          ventaglio=[[CAP] * 5] + [[round(float(np.percentile(netp[:, 12 * t - 1], p))) for p in PCT] for t in range(1, 11)],
                          disponibilita={f"{y}": dict(totale_se_vendi_tutto=pct(netp[:, 12 * y - 1]), p_sotto_250k=float((netp[:, 12 * y - 1] < CAP).mean())) for y in (1, 3, 5, 7)})
    out["scenari"][sc] = res
# historical curves Oct 2006 - Sep 2026 (deviation P08.2)
hist = {}
for nome, floor in (("Tranquilla", 300000), ("Equilibrata", 250000)):
    b = floor / FLOOR_F / CAP; w = {"BTP": b, **{k: v * (1 - b) for k, v in RISKY.items()}}
    o = run(W, w); hist[nome] = o.NET.values
hist["Crescita"] = run(W, A).NET.values
v = np.cumprod((1 + SP.values) * (1 - (SP_TER + .002) / 12)); hist["S&P 500"] = v - .26 * np.clip(v - 1, 0, None)
def mdd1(x):
    x = np.concatenate([[1], x]); return float((1 - x / np.maximum.accumulate(x)).max())
out["storia"] = dict(date=[d.strftime("%Y-%m") for d in W.index], serie={k: [round(float(x) * CAP) for x in v] for k, v in hist.items()},
                     sintesi={k: dict(finale=round(float(v[-1]) * CAP), annuo=float(v[-1] ** (12 / n) - 1), calo_max=mdd1(v)) for k, v in hist.items()})
print("STORIA", json.dumps(out["storia"]["sintesi"]))
# data for the in-page simulator (app/robot.js), same 7-decimal rounding as the app
out["robot"] = dict(date=[d.strftime("%Y-%m") for d in W.index], dy=[round(float(x), 7) for x in dy],
                    **{a: [round(float(x), 7) for x in W[a].values] for a in ("AZ", "INNOV", "ORO", "LIQ")},
                    scenari={k: {a: t for a, t in v.items() if a != "BTP"} for k, v in SC.items()}, btp_oggi=YLD, liq=.026)
(ROOT / "esperimenti/E08_tre_opzioni.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print("fattore pavimento", round(FLOOR_F, 4), "BTP solo garantito", out["btp_solo_garantito"], "con cedole in liquidità", out["btp_solo_con_cedole_in_liquidita"])
for sc, res in out["scenari"].items():
    print("\n==", sc)
    for k, v in res.items():
        f, fo = v["finale"], v["finale_oggi"]
        print(f"{k:12s} conto {f[5]//1000}/{f[25]//1000}/{f[50]//1000}/{f[75]//1000}/{f[95]//1000}k  oggi {fo[5]//1000}/{fo[50]//1000}k  P400 {v['p400']:.0%}  perdePotere {v['p_perdita_potere']:.0%} (4,5%: {v["p_perdita_potere_stress"]:.0%})  <BTP {v['p_sotto_btp_solo']:.0%}  calo med {v['calo']['mediana']:.1%} brutto {v['calo']['caso_brutto']:.1%} P>15 {v['calo']['p_oltre_15']:.0%}")
    for k in ():
        print("  ", k, res[k]["composizione"]["btp_euro"], res[k]["composizione"]["rischio_euro"], {y: (x["libero_senza_toccare_pavimento"][50], x["libero_senza_toccare_pavimento"][5], x["btp_prezzo_su_100"], x["cedole_in_cassa"]) for y, x in res[k]["disponibilita"].items()})
    pass  # print("   Crescita", {y: (x["totale_se_vendi_tutto"][5], round(x["p_sotto_250k"], 3)) for y, x in res["Crescita"]["disponibilita"].items()})
