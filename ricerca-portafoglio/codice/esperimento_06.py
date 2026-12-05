"""Protocol 06: do recent windows forecast better than the full history? -> esperimenti/E06_finestre.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from dati import RAW, fred, month_end
from simula import run, max_dd, TAX
ROOT = Path(__file__).resolve().parents[1]
F = RAW / "fr/10_Industry_Portfolios.csv"
IND = ["NoDur", "Durbl", "Manuf", "Enrgy", "HiTec", "Telcm", "Shops", "Hlth", "Utils", "Other"]

def section(title):
    rows, on = [], False
    for line in open(F, encoding="latin-1"):
        if line.strip() == title: on = True; continue
        if on:
            p = [x.strip() for x in line.split(",")]
            if len(p) == 11 and len(p[0]) == 6 and p[0].isdigit():
                rows.append([pd.Timestamp(p[0][:4] + "-" + p[0][4:] + "-01")] + [float(x) for x in p[1:]])
            elif rows: break
    d = pd.DataFrame(rows, columns=["d"] + IND).set_index("d"); d.index = month_end(d.index)
    return d.replace([-99.99, -999], np.nan)

vw = section("Average Value Weighted Returns -- Monthly") / 100
ew = section("Average Equal Weighted Returns -- Monthly") / 100
cap = section("Number of Firms in Portfolios") * section("Average Firm Size")
cpi = fred("CPIAUCNS"); cpi.index = month_end(cpi.index); inf = cpi.pct_change()
S = vw.copy(); S["MERCATO"] = (vw * cap).sum(axis=1) / cap.sum(axis=1); S["HiTec_EW"] = ew.HiTec
S = S.join(inf.rename("INF"), how="inner").dropna()
R = S.drop(columns="INF").apply(lambda c: (1 + c) / (1 + S.INF) - 1)
LR = np.log1p(R)
dates = [d for d in R.index if d.month == 12 and 1951 <= d.year <= 2016]
Ls = [5, 10, 15, 20, 25]
ann = lambda x: float(np.expm1(x.mean() * 12))
A = {}
for col in R.columns:
    s = LR[col]; fut, pred = [], {L: [] for L in Ls + ["tutta"]}
    for d in dates:
        i = s.index.get_loc(d)
        fut.append(ann(s.iloc[i + 1:i + 121]))
        for L in Ls: pred[L].append(ann(s.iloc[i + 1 - 12 * L:i + 1]))
        pred["tutta"].append(ann(s.iloc[:i + 1]))
    fut = np.array(fut)
    A[col] = {str(k): dict(rmse=float(np.sqrt(np.mean((np.array(v) - fut) ** 2))), corr=float(np.corrcoef(v, fut)[0, 1])) for k, v in pred.items()}
verdetto = {}
for L in Ls:
    wins = sum(A[c][str(L)]["rmse"] < A[c]["tutta"]["rmse"] for c in R.columns)
    verdetto[str(L)] = dict(serie_dove_batte_tutta_storia=int(wins), su=len(R.columns),
                           batte_sul_mercato=bool(A["MERCATO"][str(L)]["rmse"] < A["MERCATO"]["tutta"]["rmse"]),
                           sostenuta=bool(wins >= 8 and A["MERCATO"][str(L)]["rmse"] < A["MERCATO"]["tutta"]["rmse"]))
# B: does the trailing winner keep winning?
B = {}
for L in (5, 10, 20):
    hits, ht_hits, ht_n, names = [], [], 0, {}
    for d in dates:
        i = LR.index.get_loc(d)
        past = LR[IND].iloc[i + 1 - 12 * L:i + 1].sum(); top = past.idxmax(); names[top] = names.get(top, 0) + 1
        nxt = LR.iloc[i + 1:i + 121].sum()
        hits.append(nxt[top] > nxt["MERCATO"])
        if top == "HiTec": ht_n += 1; ht_hits.append(nxt["HiTec"] > nxt["MERCATO"])
    B[str(L)] = dict(quota_vincitore_batte_mercato_dopo=float(np.mean(hits)), date=len(hits), vincitori=names,
                     volte_vincitore_HiTec=ht_n, quota_HiTec_vincitore_batte_dopo=float(np.mean(ht_hits)) if ht_hits else None)
# C: portfolios using only recent data
df = pd.read_parquet(ROOT / "dati/processed/mensile_02.parquet")
g = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
P = {"A (Mondo10 Tech10 Oro30 BTP25 Liq25)": dict(AZ=.1, INNOV=.1, ORO=.3, BTP=.25, LIQ=.25),
     "mix di Davide (Tech20 Oro20 BTP25 Liq35)": dict(INNOV=.2, ORO=.2, BTP=.25, LIQ=.35),
     "equilibrato (Mondo30 Oro20 BTP25 Liq25)": dict(AZ=.3, ORO=.2, BTP=.25, LIQ=.25)}
C = {}
for y in (1991, 1995, 2000, 2005, 2010):
    d = df.loc[f"{y}-01":].copy(); lo, hi = -.05, .05
    for _ in range(60):
        k = (lo + hi) / 2; (lo, hi) = (k, hi) if g(d.BTP + k) < .0468 else (lo, k)
    d["BTP"] = d.BTP + k; n = len(d)
    rng = np.random.default_rng(6); NP = 5000
    idx = ((rng.integers(0, n, size=(NP, 10))[:, :, None] + np.arange(12)) % n).reshape(NP, -1)
    C[str(y)] = dict(mesi=n, rend_storico={a: round(float(g(d[a])), 4) for a in ("AZ", "INNOV", "ORO", "BTP", "LIQ")})
    for nome, w in P.items():
        r = run(d, w).ret.values; p = np.cumprod(1 + r[idx], axis=1); v = p[:, -1]
        mdd = (1 - p / np.maximum.accumulate(np.concatenate([np.ones((NP, 1)), p], 1), axis=1)[:, 1:]).max(1)
        net = v - sum(w[a] * TAX[a] for a in w) * np.clip(v - 1, 0, None)
        C[str(y)][nome] = dict(p400=float((net >= 1.6).mean()), mediana=round(float(np.median(net)) * 250000), caso_brutto=round(float(np.percentile(net, 5)) * 250000),
                               p_dd15=float((mdd > .15).mean()), dd_storica=max_dd(run(d, w).V.values))
res = dict(A_previsione=A, A_verdetto=verdetto, B_vincitori=B, C_finestre_portafogli=C, date=[dates[0].year, dates[-1].year])
(ROOT / "esperimenti/E06_finestre.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
print("RMSE (punti %) per metodo"); print(pd.DataFrame({c: {k: round(v["rmse"] * 100, 2) for k, v in A[c].items()} for c in A}).T.to_string())
print("\ncorrelazione previsione-realtà"); print(pd.DataFrame({c: {k: round(v["corr"], 2) for k, v in A[c].items()} for c in A}).T.to_string())
print("\n", json.dumps(verdetto, indent=0)); print(json.dumps(B, indent=0))
for y, v in C.items():
    print("\nDAL", y, v["rend_storico"])
    for k in P: print("  ", k, v[k])
