"""P(250k -> 500k in 10 years) and risk, for portfolios of increasing risk.
Circular block bootstrap (12-month blocks) of each portfolio's monthly returns 1991-04..2026-10,
simulated with TER, trading costs, stamp duty and taxes on rebalancing (simula.run);
liquidation tax at the end approximated with the portfolio's weighted tax rate. Output esperimenti/E02_obiettivo.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from simula import run, TAX

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_parquet(ROOT / "dati/processed/mensile.parquet")
P = {
 "A prudente (limite ~8%)": dict(AZ=.2, ORO=.15, LIQ=.65),
 "B scelta (limite 10%)": dict(AZ=.1, ORO=.2, BUND=.175, BTP=.175, LIQ=.35),
 "limite 15%": dict(AZ=.3, ORO=.2, BUND=.25, BTP=.25),
 "limite 20%": dict(AZ=.4, ORO=.05, BTP=.55),
 "60/40": dict(AZ=.6, BUND=.4),
 "80% azioni 20% oro": dict(AZ=.8, ORO=.2),
 "100% azioni": dict(AZ=1.0),
 "100% BTP 10 anni": dict(BTP=1.0),
}
C0, H, B, N = 250_000, 120, 12, 10_000
rng = np.random.default_rng(42)
out = {}
for name, w in P.items():
    r = run(df, w).ret.values
    m = len(r)
    starts = rng.integers(0, m, size=(N, H // B))
    idx = ((starts[:, :, None] + np.arange(B)) % m).reshape(N, -1)
    v = np.cumprod(1 + r[idx], axis=1)
    peak = np.maximum.accumulate(np.concatenate([np.ones((N, 1)), v], axis=1), axis=1)[:, 1:]
    mdd = (1 - v / peak).max(axis=1)
    tax = sum(w[a] * TAX[a] for a in w)
    fin = v[:, -1]
    net = C0 * (fin - tax * np.clip(fin - 1, 0, None))
    out[name] = dict(
        p_500k=float((net >= 500_000).mean()),
        p_400k=float((net >= 400_000).mean()),
        p_sotto_250k=float((net < C0).mean()),
        mediana=float(np.median(net)), peggior_5pct=float(np.percentile(net, 5)), miglior_5pct=float(np.percentile(net, 95)),
        p_perdita_conto_10=float((mdd > .10).mean()), p_perdita_conto_20=float((mdd > .20).mean()),
        p_perdita_conto_30=float((mdd > .30).mean()), perdita_conto_mediana=float(np.median(mdd)),
        perdita_conto_peggior_5pct=float(np.percentile(mdd, 95)))
(ROOT / "esperimenti/E02_obiettivo.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
for k, o in out.items():
    print(f"{k:26s} P500k {o['p_500k']*100:5.1f}%  P400k {o['p_400k']*100:5.1f}%  sotto250k {o['p_sotto_250k']*100:5.1f}%  "
          f"mediana {o['mediana']/1000:5.0f}k  peggio5% {o['peggior_5pct']/1000:5.0f}k  meglio5% {o['miglior_5pct']/1000:5.0f}k  "
          f"| DD>10 {o['p_perdita_conto_10']*100:4.0f}% DD>20 {o['p_perdita_conto_20']*100:4.0f}% DD>30 {o['p_perdita_conto_30']*100:4.0f}% DDmed {o['perdita_conto_mediana']*100:4.1f}% DD95 {o['perdita_conto_peggior_5pct']*100:4.1f}%")
