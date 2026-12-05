"""Known-answer tests for the simulator. Run: python3 codice/test_simula.py"""
import csv, sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from simula import ASSETS, run, max_dd, boot_dd_prob, cagr

ROOT = Path(__file__).resolve().parents[1]
res = []


def check(name, ok, detail=""):
    res.append(dict(test=name, esito="OK" if ok else "FALLITO", dettaglio=detail))
    print(("OK  " if ok else "NO  ") + name, detail)


def synth(n=120, **mu):
    idx = pd.date_range("2000-01-31", periods=n, freq="ME")
    d = pd.DataFrame({a: np.full(n, mu.get(a, 0.0)) for a in ASSETS}, index=idx)
    d["AZ_idx"] = (1 + d.AZ).cumprod(); d["ORO_idx"] = (1 + d.ORO).cumprod()
    return d


# 1. no costs, no taxes, constant 1%/month in AZ -> exact compounding
d = synth(AZ=0.01)
o = run(d, dict(AZ=1.0), costs=False, taxes=False)
check("compounding esatto", abs(o.V.iloc[-1] - 1.01 ** 120) < 1e-9, f"{o.V.iloc[-1]:.6f}")
# 2. TER only: 0.20%/yr drag
o2 = run(d, dict(AZ=1.0), costs=True, taxes=False)
exp = (1.01 * (1 - 0.002 / 12) * (1 - 0.002 / 12)) ** 120
check("TER e bollo applicati", abs(o2.V.iloc[-1] - exp) < 1e-9, f"{o2.V.iloc[-1]:.6f} vs {exp:.6f}")
# 3. liquidation tax: 26% of gain on AZ
o3 = run(d, dict(AZ=1.0), costs=False, taxes=True)
check("tassa latente 26%", abs(o3.NET.iloc[-1] - (1 + 0.74 * (1.01 ** 120 - 1))) < 1e-9)
# 4. rebalancing realises gains and pays tax: AZ rises, LIQ flat -> January sells AZ
d4 = synth(AZ=0.02)
o4 = run(d4, dict(AZ=0.5, LIQ=0.5), costs=False, taxes=True)
check("tasse pagate al ribilanciamento", o4.tasse.sum() > 0, f"{o4.tasse.sum():.4f}")
# 5. no gains -> no tax
d5 = synth(AZ=-0.01)
o5 = run(d5, dict(AZ=0.5, LIQ=0.5), costs=False, taxes=True)
check("nessuna tassa sulle perdite", o5.tasse.sum() == 0)
# 6. max drawdown known answer
check("drawdown noto", abs(max_dd([1.1, 0.88, 1.0, 1.2]) - 0.2) < 1e-12)
# 7. R1 exits a falling asset: AZ falls -> after 10 months moved to LIQ
d7 = synth(AZ=-0.02, LIQ=0.001)
o7 = run(d7, dict(AZ=1.0), rule="R1", costs=False, taxes=False)
check("R1 esce dal ribasso", o7.V.iloc[-1] > run(d7, dict(AZ=1.0), costs=False, taxes=False).V.iloc[-1])
# 8. no look-ahead: changing the last month does not change earlier values
d8 = synth(AZ=0.01).copy(); rng = np.random.default_rng(1)
d8["AZ"] = rng.normal(0.005, 0.04, len(d8)); d8["AZ_idx"] = (1 + d8.AZ).cumprod()
a = run(d8, dict(AZ=0.6, LIQ=0.4), rule="R1")
d8b = d8.copy(); d8b.iloc[-1, d8b.columns.get_loc("AZ")] = -0.5; d8b["AZ_idx"] = (1 + d8b.AZ).cumprod()
b = run(d8b, dict(AZ=0.6, LIQ=0.4), rule="R1")
check("nessun look-ahead", np.allclose(a.V.values[:-1], b.V.values[:-1]))
# 9. bootstrap: flat positive returns -> probability 0; very volatile -> high
check("bootstrap zero rischio", boot_dd_prob(np.full(200, 0.001))[0] == 0.0)
check("bootstrap alto rischio", boot_dd_prob(rng.normal(0, 0.08, 300))[0] > 0.9)
# 10. cagr
check("cagr noto", abs(cagr(1.21, 24) - 0.1) < 1e-12)

with open(ROOT / "registri/TEST_SIMULATORE.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["test", "esito", "dettaglio"]); w.writeheader(); w.writerows(res)
print(sum(r["esito"] == "OK" for r in res), "/", len(res))
