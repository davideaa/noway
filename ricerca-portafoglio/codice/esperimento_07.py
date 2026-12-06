"""Protocol 07: worst cases, BTP-held-to-maturity vs A, floor portfolios, gold windows. -> esperimenti/E07_casi_peggiori.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from dati import RAW, fred, month_end, usd_per_eur, gold_usd
from simula import run, TAX
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_parquet(ROOT / "dati/processed/mensile_02.parquet"); n = len(df)
g = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
def shift(s, target):
    lo, hi = -.05, .05
    for _ in range(60):
        k = (lo + hi) / 2; (lo, hi) = (k, hi) if g(s + k) < target else (lo, k)
    return s + k
SC = {"S1 storico": dict(BTP=.0468), "S2 prudente": dict(AZ=.06, INNOV=.06, ORO=.04, BTP=.0468, LIQ=.026),
      "S3 pessimista": dict(AZ=.04, INNOV=.04, ORO=.02, BTP=.0468, LIQ=.026)}
BTPF = (1 + .0468 * .875 - .002) ** 10; C = 250000 * BTPF
P = {"A": dict(AZ=.1, INNOV=.1, ORO=.3, BTP=.25, LIQ=.25), "mix di Davide": dict(INNOV=.2, ORO=.2, BTP=.25, LIQ=.35),
     "equilibrato": dict(AZ=.3, ORO=.2, BTP=.25, LIQ=.25)}
RISKY = dict(AZ=.5, INNOV=.25, ORO=.25)
NP = 10000; rng = np.random.default_rng(7)
IDX = ((rng.integers(0, n, size=(NP, 10))[:, :, None] + np.arange(12)) % n).reshape(NP, -1)
PCT = (1, 5, 10, 25, 50, 75, 90, 95)
def paths(d, w):
    r = run(d, w).ret.values; p = np.cumprod(1 + r[IDX], axis=1)
    mdd = (1 - p / np.maximum.accumulate(np.concatenate([np.ones((NP, 1)), p], 1), axis=1)[:, 1:]).max(1)
    v = p[:, -1]; return v - sum(w[a] * TAX[a] for a in w) * np.clip(v - 1, 0, None), mdd
def summ(fin, mdd):
    return dict(percentili={p: round(float(np.percentile(fin, p))) for p in PCT}, p_sotto_250k=float((fin < 250000).mean()),
                p_sotto_300k=float((fin < 300000).mean()), p_sotto_C=float((fin < C).mean()), p_400k=float((fin >= 400000).mean()),
                dd_mediana=float(np.median(mdd)), dd_p95=float(np.percentile(mdd, 95)))
R = {"C_valore_certo": round(C)}
for sc, tg in SC.items():
    d = df.copy()
    for a, t in tg.items(): d[a] = shift(df[a], t)
    out = {}
    for k, w in P.items():
        f, m = paths(d, w); out[k] = summ(f * 250000, m)
    for floor in (250000, 300000):
        b = floor / BTPF; rest = 250000 - b
        f, _ = paths(d, RISKY); wfull = {a: v * rest / 250000 for a, v in RISKY.items()}; wfull["BTP"] = b / 250000
        _, m = paths(d, wfull)
        out[f"D{floor//1000} (BTP {b/2500:.0f}%, rischio {rest/2500:.0f}%)"] = summ(floor + f * rest, m)
    R[sc] = out
# gold windows
fx = usd_per_eur(); gu = gold_usd().loc["1971-01":]; ge = gu / fx.reindex(gu.index)
cpi = fred("CPIAUCNS"); cpi.index = month_end(cpi.index); gr = gu / cpi.reindex(gu.index)
src = open(ROOT / "codice/esperimento_06.py").read().split("dates = ")[0]; ns = {"__file__": str(ROOT / "codice/esperimento_06.py")}; exec(src, ns)
mkt_usd = (1 + ns["S"]["MERCATO"]).cumprod(); fxr = fx.reindex(mkt_usd.index)
mkt_eur = (mkt_usd / fxr).dropna().loc["1971-01":]
def windows(lvl):
    o = {}
    for y in (2, 3, 5, 10):
        r = (lvl / lvl.shift(12 * y)).dropna() ** (1 / y) - 1
        o[f"{y}a"] = dict(quota_in_perdita=float((r < 0).mean()), peggiore=float(r.min()), mediana=float(r.median()), migliore=float(r.max()),
                          quota_sotto_meno20_totale=float(((1 + r) ** y < .8).mean()))
    return o
def crash(lvl, peak_by="1981"):
    pk = lvl.loc[:peak_by].idxmax(); after = lvl.loc[pk:]; back = after[after >= lvl[pk]].index
    return dict(picco=str(pk.date()), fondo=str(after.idxmin().date()), calo=float(1 - after.min() / lvl[pk]),
                anni_per_recuperare=round((len(lvl.loc[pk:back[1]]) - 1) / 12, 1) if len(back) > 1 else None)
R["oro"] = dict(eur_nominale=windows(ge), usd_reale=windows(gr), crollo_1980_eur=crash(ge), crollo_1980_usd_reale=crash(gr),
                crollo_2011_eur=crash(ge.loc["2005":], "2013"), azioni_usa_eur_confronto=windows(mkt_eur))
(ROOT / "esperimenti/E07_casi_peggiori.json").write_text(json.dumps(R, indent=1, ensure_ascii=False))
print("C =", round(C))
for sc in SC:
    print("\n==", sc)
    for k, v in R[sc].items():
        p = v["percentili"]; print(f"{k:32s}", " ".join(f"{p[q]/1000:5.0f}" for q in PCT), f"| <250k {v['p_sotto_250k']:.1%} <300k {v['p_sotto_300k']:.1%} <C {v['p_sotto_C']:.1%} ≥400k {v['p_400k']:.1%} | dd med {v['dd_mediana']:.1%} p95 {v['dd_p95']:.1%}")
print(json.dumps(R["oro"], indent=0))

# ---- deviation P07: paper drawdown of D with the BTP held to maturity
y = fred("IRLTLT01ITM156N"); y.index = month_end(y.index); dy = (y.diff() / 100).reindex(df.index).fillna(0).values
dy = dy - dy.mean()
def price(yld, m_left):  # annual-coupon bond, coupon .0468, m_left months to maturity
    t = np.arange(m_left % 12 or 12, m_left + 1, 12) / 12
    return float(sum(.0468 / (1 + yld) ** s for s in t) + 1 / (1 + yld) ** t[-1]) if m_left else 1.0
yl = .0468 + np.cumsum(dy[IDX], axis=1)
mats = np.arange(119, -1, -1)
grid = np.linspace(-.02, .15, 341); ptab = np.array([[price(v, m) for v in grid] for m in mats])
pp = np.empty_like(yl)
for j, m in enumerate(mats): pp[:, j] = np.interp(np.clip(yl[:, j], -.02, .15), grid, ptab[j])
coupons = .0468 * ((np.arange(1, 121) % 12) == 0).cumsum()
bond = pp + coupons
R["D_tenuto_a_scadenza_dd"] = {}
for sc, tg in SC.items():
    d = df.copy()
    for a, t in tg.items(): d[a] = shift(df[a], t)
    rp = np.cumprod(1 + run(d, RISKY).ret.values[IDX], axis=1); out = {}
    for floor in (250000, 300000):
        b = floor / BTPF / 250000; v = b * bond + (1 - b) * rp
        mdd = (1 - v / np.maximum.accumulate(np.concatenate([np.ones((NP, 1)), v], 1), axis=1)[:, 1:]).max(1)
        out[f"D{floor//1000}"] = dict(dd_mediana=float(np.median(mdd)), dd_p95=float(np.percentile(mdd, 95)), p_dd_oltre_15=float((mdd > .15).mean()))
    R["D_tenuto_a_scadenza_dd"][sc] = out
(ROOT / "esperimenti/E07_casi_peggiori.json").write_text(json.dumps(R, indent=1, ensure_ascii=False))
print(json.dumps(R["D_tenuto_a_scadenza_dd"], indent=0))
