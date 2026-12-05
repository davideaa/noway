"""Italian inflation history and 10-year real outcomes under inflation scenarios; tax drag of rebalancing.
Output esperimenti/E04_inflazione.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from simula import run, max_dd, cagr, TAX
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_parquet(ROOT / "dati/processed/mensile_02.parquet")
inf = df.INFL
yr = (1 + inf).groupby(df.index.year).prod() - 1
storia = dict(media_1991_2026=float((1 + inf).prod() ** (12 / len(inf)) - 1),
              per_decennio={f"{a}-{b}": float((1 + inf.loc[str(a):str(b)]).prod() ** (12 / len(inf.loc[str(a):str(b)])) - 1) for a, b in ((1991, 2000), (2001, 2010), (2011, 2020), (2021, 2026))},
              anno_max=[int(yr.idxmax()), float(yr.max())], anno_min=[int(yr.idxmin()), float(yr.min())], anni_negativi=[int(y) for y in yr[yr < 0].index])
P = {"tuo mix (INNOV20 ORO20 BTP25 LIQ35)": dict(INNOV=.2, ORO=.2, BTP=.25, LIQ=.35),
     "15% equilibrato (AZ30 BTP25 LIQ25 ORO20)": dict(AZ=.3, BTP=.25, LIQ=.25, ORO=.2),
     "15% senno di poi": dict(AZ=.1, INNOV=.1, BTP=.2, LIQ=.2, ORO=.4)}
H, B, Np = 120, 12, 5000
rng = np.random.default_rng(3)
out = {}
for k, w in P.items():
    o = run(df, w); nr = run(df, w, rebalance=False)
    r = o.ret.values; n = len(r)
    idx = ((rng.integers(0, n, size=(Np, H // B))[:, :, None] + np.arange(B)) % n).reshape(Np, -1)
    v = np.prod(1 + r[idx], axis=1)
    tax = sum(w[a] * TAX[a] for a in w)
    net = v - tax * np.clip(v - 1, 0, None)
    ci_hist = np.prod(1 + inf.values[idx], axis=1)
    sc = {}
    for nome, ci in (("inflazione storica rimescolata", ci_hist), ("2% fisso (obiettivo BCE)", 1.02 ** 10), ("3% fisso", 1.03 ** 10), ("4% fisso", 1.04 ** 10), ("6% fisso (come 2022-23 per 10 anni)", 1.06 ** 10)):
        real = net / ci
        sc[nome] = dict(reale_annuo_mediano=float(np.median(real) ** .1 - 1), p_perdita_reale=float((real < 1).mean()),
                        reale_annuo_caso_brutto=float(np.percentile(real, 5) ** .1 - 1))
    out[k] = dict(nominale_netto_annuo_mediano=float(np.median(net) ** .1 - 1), scenari=sc,
                  storico=dict(cagr_netto=cagr(o.NET.iloc[-1], n), max_dd=max_dd(o.V.values), tasse_pagate_ribilanciando=float(o.tasse.sum()),
                               cagr_netto_senza_ribilanciare=cagr(nr.NET.iloc[-1], n), max_dd_senza_ribilanciare=max_dd(nr.V.values)))
res = dict(storia_inflazione=storia, portafogli=out)
(ROOT / "esperimenti/E04_inflazione.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
f = lambda x: f"{x*100:.2f}%"
print("inflazione Italia media", f(storia["media_1991_2026"]), {a: f(b) for a, b in storia["per_decennio"].items()}, "max", storia["anno_max"], "min", storia["anno_min"], storia["anni_negativi"])
for k, v in out.items():
    print("\n", k, "| nominale netto mediano 10a", f(v["nominale_netto_annuo_mediano"]), "| storico", f(v["storico"]["cagr_netto"]), "dd", f(v["storico"]["max_dd"]), "| senza ribil.", f(v["storico"]["cagr_netto_senza_ribilanciare"]), "dd", f(v["storico"]["max_dd_senza_ribilanciare"]))
    for s, x in v["scenari"].items(): print("   ", s, "reale mediano", f(x["reale_annuo_mediano"]), "P perdita reale", f(x["p_perdita_reale"]), "caso brutto", f(x["reale_annuo_caso_brutto"]))
