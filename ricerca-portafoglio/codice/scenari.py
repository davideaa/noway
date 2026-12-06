"""Crisis behaviour, yearly returns and euro amounts for the shortlisted portfolios. Output esperimenti/E01_scenari.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from simula import run, max_dd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_parquet(ROOT / "dati/processed/mensile.parquet")
P = {
 "A_prudente": dict(AZ=.2, ORO=.15, LIQ=.65),
 "B_scelto": dict(AZ=.1, ORO=.2, BUND=.175, BTP=.175, LIQ=.35),
 "C_oltre_vincolo_15": dict(AZ=.3, ORO=.2, BUND=.25, BTP=.25),
 "60_40": dict(AZ=.6, BUND=.4),
 "liquidita": dict(LIQ=1.0),
}
CRISI = {"BTP e lira 1992": ("1992-06", "1993-03"), "obbligazioni 1994": ("1994-01", "1994-12"),
         "dot-com 2000-2003": ("2000-04", "2003-03"), "crisi 2008-2009": ("2007-11", "2009-03"),
         "debito sovrano 2011": ("2011-04", "2011-12"), "shock 2018": ("2018-10", "2018-12"),
         "Covid 2020": ("2020-02", "2020-03"), "tassi 2022": ("2022-01", "2022-10")}
out = {}
for k, w in P.items():
    w = {a: v for a, v in w.items()}; s = sum(w.values()); w = {a: v / s for a, v in w.items()}
    o = run(df, w)
    crisi = {}
    for c, (a, b) in CRISI.items():
        oo = o.loc[a:b]; v = (1 + oo.ret).cumprod()
        crisi[c] = dict(rend=float(v.iloc[-1] - 1), dd=max_dd(v.values))
    yr = (1 + o.ret).groupby(o.index.year).prod() - 1
    v = o.V.values; peak = np.maximum.accumulate(np.concatenate([[1], v]))[1:]
    worst_eur = float((1 - v / peak).max() * 250000)
    out[k] = dict(pesi=w, crisi=crisi, anno_peggiore=[int(yr.idxmin()), float(yr.min())],
                  anno_migliore=[int(yr.idxmax()), float(yr.max())], anni_negativi=int((yr < 0).sum()), anni=len(yr),
                  perdita_max_euro_su_250k=worst_eur, annuali={int(a): float(b) for a, b in yr.items()})
(ROOT / "esperimenti/E01_scenari.json").write_text(json.dumps(out, indent=1))
for k, v in out.items():
    print(k, "anno peggiore", v["anno_peggiore"][0], f"{v['anno_peggiore'][1]*100:.1f}%", "negativi", v["anni_negativi"], "/", v["anni"], "perdita max €", round(v["perdita_max_euro_su_250k"]))
    print("   ", {c: f"{x['rend']*100:+.1f}% (dd {x['dd']*100:.1f})" for c, x in v["crisi"].items()})
