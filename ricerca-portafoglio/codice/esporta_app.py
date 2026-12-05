"""Export data + static results for the interactive page, and parity fixtures for app/motore.js.
Run: python3 codice/esporta_app.py   (then: node app/test_motore.js ; then build)"""
import json, math, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import norm
sys.path.insert(0, str(Path(__file__).parent))
from simula import run, max_dd, cagr
import esperimento_02 as e2

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app"
df = pd.read_parquet(ROOT / "dati/processed/mensile_03.parquet")
COLS = ["AZ", "BUND", "BTP", "LIQ", "ORO", "INNOV", "ILB"]
D = {"date": [d.strftime("%Y-%m") for d in df.index]}
for c in COLS + ["INFL"]:
    D[c] = [None if pd.isna(x) else float(x) for x in df[c].round(7).values]   # same rounding as the parity fixtures
ILB0 = int(np.argmax(df.ILB.notna().values))

PRESET = {
    "A (consigliato)": dict(AZ=.1, INNOV=.1, ORO=.3, BTP=.25, LIQ=.25),
    "Mix di Davide": dict(INNOV=.2, ORO=.2, BTP=.25, LIQ=.35),
    "A prudente": dict(AZ=.2, ORO=.15, LIQ=.65),
    "B limite 10%": dict(AZ=.1, ORO=.2, BUND=.175, BTP=.175, LIQ=.35),
    "15% equilibrato": dict(AZ=.3, BTP=.25, LIQ=.25, ORO=.2),
    "15% senno di poi": dict(AZ=.1, INNOV=.1, BTP=.2, LIQ=.2, ORO=.4),
    "60/40": dict(AZ=.6, BUND=.4),
    "100% azioni": dict(AZ=1.0),
    "Liquidità": dict(LIQ=1.0),
}

# --- Deflated Sharpe constants from the 15% search (E02b grid, monthly excess Sharpe over LIQ) ---
d2 = df.drop(columns=["ILB"])
ports = e2.grid() if e2.ESTESO else None
e2.ORO_G[:] = [round(.05 * i, 2) for i in range(11)]; e2.INN_G[:] = [round(.05 * i, 2) for i in range(7)]
ports = e2.grid()
liq = d2.LIQ.values
srs, escl = [], 0
for w in ports.values():
    r = run(d2, w).ret.values - liq
    if r.std(ddof=1) < 0.001:          # near-cash portfolios: excess vol ~0 makes Sharpe meaningless and blows up the variance
        escl += 1; continue
    srs.append(r.mean() / r.std(ddof=1))
srs = np.array(srs); N = len(srs); g = 0.5772156649
sr0 = math.sqrt(srs.var(ddof=1)) * ((1 - g) * norm.ppf(1 - 1 / N) + g * norm.ppf(1 - 1 / (N * math.e)))

# --- parity fixtures (on the same 7-decimal data the page uses) ---
dfr = df.copy()
for c in COLS:
    dfr[c] = dfr[c].round(7)
fix = []
for name, w in PRESET.items():
    for start in (0, ILB0):
        o = run(dfr.iloc[start:].drop(columns=["ILB"]) if "ILB" not in w else dfr.iloc[start:], w)
        fix.append(dict(nome=name, i0=start, V_fine=float(o.V.iloc[-1]), NET_fine=float(o.NET.iloc[-1]), dd=max_dd(o.V.values)))
w = dict(AZ=.3, BTP=.25, LIQ=.15, ORO=.2, ILB=.1)
o = run(dfr.iloc[ILB0:], w)
fix.append(dict(nome="con ILB", pesi=w, i0=ILB0, V_fine=float(o.V.iloc[-1]), NET_fine=float(o.NET.iloc[-1]), dd=max_dd(o.V.values)))
(APP / "fixtures.json").write_text(json.dumps(dict(D=D, preset=PRESET, fix=fix), ensure_ascii=False))

r2 = json.load(open(ROOT / "esperimenti/E02b_ruoli_risultati.json"))
r3 = json.load(open(ROOT / "esperimenti/E03_risultati.json"))
r1 = json.load(open(ROOT / "esperimenti/E01b_risultati.json"))
r7 = json.load(open(ROOT / "esperimenti/E07_casi_peggiori.json"))
r6 = json.load(open(ROOT / "esperimenti/E06_finestre.json"))
uni = pd.read_csv(ROOT / "registri/UNIVERSO_ETF.csv").fillna("").to_dict("records")
data = dict(
    aggiornato="2026-12-05", D=D, ilb0=ILB0, preset=PRESET,
    dsr=dict(sr0=sr0, n=N, var_sr=float(srs.var(ddof=1)), esclusi=escl, totale=len(ports)),
    crisi=e2.CRISI, ruoli=r2["ruoli"], walk_forward=r2["walk_forward"],
    corr=r2["regime_correlazione"], ilb=r3, frontiera=r1["frontiera"], universo=uni,
    crisi_attivita=r2["crisi_per_attivita"],
    e07=r7, e06=dict(previsione={k: r6["A_previsione"][k] for k in ("MERCATO", "HiTec")}, vincitori=r6["B_vincitori"]),
    btp_oggi=0.0468, scenari={"S1": dict(BTP=.0468), "S2": dict(AZ=.06, INNOV=.06, ORO=.04, BTP=.0468, LIQ=.026), "S3": dict(AZ=.04, INNOV=.04, ORO=.02, BTP=.0468, LIQ=.026)},
)
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=float).replace("</", "<\\/")
(APP / "dati_app.json").write_text(blob)
print("ok", len(blob) // 1024, "KB; trial", N, "esclusi", escl, "SR0 mensile", round(sr0, 4), "annuo", round(sr0 * 12 ** .5, 3))
