"""Protocol 03: inflation-linked bonds (US TIPS 10y, EUR hedged, synthetic). -> esperimenti/E03_risultati.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from dati import PROC, fred, month_end, bond_return
from simula import run, max_dd, cagr

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_parquet(PROC / "mensile_02.parquet")
ry = fred("FII10"); cpi = fred("CPIAUCNS"); de3 = fred("IR3TIB01DEM156N"); us3 = fred("IR3TIB01USM156N")
for s in (ry, cpi, de3, us3):
    s.index = month_end(s.index)
# fill gaps: rates carried forward; missing CPI month (Oct 2025, US shutdown) log-interpolated
mi = pd.date_range("2003-01-31", "2026-11-30", freq="ME")
ry, de3, us3 = (x.reindex(mi).ffill() for x in (ry, de3, us3))
cpi = np.exp(np.log(cpi.reindex(cpi.index.union(mi))).interpolate(limit_area="inside")).reindex(mi)
ilb = bond_return(ry) + cpi.pct_change() + ((de3 - us3).shift(1) / 100 / 12)
df["ILB"] = ilb.reindex(df.index)
d = df.loc["2003-02-28":].dropna(subset=["ILB"]).copy()
d["AZ_idx"] = (1 + d.AZ).cumprod(); d["ORO_idx"] = (1 + d.ORO).cumprod()
df.to_parquet(PROC / "mensile_03.parquet")
infl = d.INFL.fillna(0)
yi = (1 + infl).groupby(d.index.year).prod() - 1
hi = [y for y in yi[yi > .03].index if (d.index.year == y).sum() == 12]
real_hi = {a: float(np.mean([(1 + ((1 + d[a].loc[str(y)]).prod() - 1)) / (1 + yi.loc[y]) - 1 for y in hi])) for a in ["ILB", "BUND", "BTP", "ORO", "LIQ", "AZ"]}
y2022 = {a: float((1 + d[a].loc["2022"]).prod() - 1) for a in ["ILB", "BUND", "BTP", "ORO", "LIQ", "AZ"]}
stats = {a: dict(cagr=float((1 + d[a]).prod() ** (12 / len(d)) - 1), vol=float(d[a].std() * 12 ** .5), max_dd=max_dd((1 + d[a]).cumprod().values),
                 corr_AZ=float(d[a].corr(d.AZ))) for a in ["ILB", "BUND", "BTP", "ORO", "LIQ", "AZ"]}
non_az = ["ILB", "BUND", "BTP", "ORO", "LIQ"]
ruolo = real_hi["ILB"] > 0 and real_hi["ILB"] == max(real_hi[a] for a in non_az)
P = {"P1": dict(AZ=.3, BTP=.25, LIQ=.25, ORO=.2), "P1+ILB": dict(AZ=.3, BTP=.25, LIQ=.15, ORO=.2, ILB=.1),
     "P2": dict(AZ=.1, INNOV=.1, BTP=.2, LIQ=.2, ORO=.4), "P2+ILB": dict(AZ=.1, INNOV=.1, BTP=.2, LIQ=.1, ORO=.4, ILB=.1)}
port = {}
for k, w in P.items():
    o = run(d, w)
    yr = (1 + o.ret).groupby(o.index.year).prod() - 1
    port[k] = dict(cagr_netto=cagr(o.NET.iloc[-1], len(o)), max_dd=max_dd(o.V.values),
                   reale_anni_inflazione_alta=float(np.mean([(1 + yr.loc[y]) / (1 + yi.loc[y]) - 1 for y in hi])),
                   anno_2022=float(yr.loc[2022]),
                   reale=float(((1 + o.ret).prod() / (1 + infl).prod()) ** (12 / len(o)) - 1))
adozione = {}
for a, b in (("P1", "P1+ILB"), ("P2", "P2+ILB")):
    x, y = port[a], port[b]
    adozione[b] = dict(migliora_inflazione=y["reale_anni_inflazione_alta"] > x["reale_anni_inflazione_alta"],
                       dd_peggiora_pt=(y["max_dd"] - x["max_dd"]) * 100, cagr_cambia_pt=(y["cagr_netto"] - x["cagr_netto"]) * 100)
    adozione[b]["ok"] = bool(adozione[b]["migliora_inflazione"] and adozione[b]["dd_peggiora_pt"] <= 1 and adozione[b]["cagr_cambia_pt"] >= -.3)
res = dict(periodo=[str(d.index[0].date()), str(d.index[-1].date())], anni_inflazione_alta=hi, reale_anni_inflazione_alta=real_hi,
           anno_2022=y2022, statistiche=stats, ruolo_svolto=bool(ruolo), portafogli=port, adozione=adozione,
           ILB_adottato=all(v["ok"] for v in adozione.values()))
(ROOT / "esperimenti/E03_risultati.json").write_text(json.dumps(res, indent=1, default=float))
print(json.dumps(res, indent=1, default=lambda x: round(float(x), 4)))
