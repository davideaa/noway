"""Protocol 05: probability of >= 400k net in 10 years across a grid. -> esperimenti/E05_obiettivo_400k.json + csv"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from simula import run, max_dd, TAX
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_parquet(ROOT / "dati/processed/mensile_02.parquet"); n = len(df)
g = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
lo, hi = -.05, .05
for _ in range(60):
    c = (lo + hi) / 2; (lo, hi) = (c, hi) if g(df.INNOV + c) < g(df.AZ) else (lo, c)
df0 = df.copy(); df0["INNOV"] = df.INNOV + c            # INNOV without its edge over AZ
BTP_OGGI = 0.0468                                         # FRED IRLTLT01ITM156N, 2026-10 (deviation P05.2)
lo, hi = -.05, .05
for _ in range(60):
    k = (lo + hi) / 2; (lo, hi) = (k, hi) if g(df.BTP + k) < BTP_OGGI else (lo, k)
dfb = df.copy(); dfb["BTP"] = df.BTP + k; dfb0 = dfb.copy(); dfb0["INNOV"] = df0.INNOV
rng = np.random.default_rng(5); NP, H, B = 5000, 120, 12
IDX = ((rng.integers(0, n, size=(NP, H // B))[:, :, None] + np.arange(B)) % n).reshape(NP, -1)
CI = np.prod(1 + df.INFL.values[IDX], axis=1); T = 400000 / 250000

def ev(d, w):
    o = run(d, w); r = o.ret.values; p = np.cumprod(1 + r[IDX], axis=1); v = p[:, -1]
    mdd = (1 - p / np.maximum.accumulate(np.concatenate([np.ones((NP, 1)), p], 1), axis=1)[:, 1:]).max(1)
    net = v - sum(w[a] * TAX[a] for a in w) * np.clip(v - 1, 0, None)
    return dict(p400=float((net >= T).mean()), p400_reale=float((net / CI >= T).mean()), mediana=float(np.median(net) * 250000),
                p5=float(np.percentile(net, 5) * 250000), dd=max_dd(o.V.values), p_dd15=float((mdd > .15).mean()))
rows = []
for az in range(0, 61, 10):
    for inn in range(0, 21, 5):
        for oro in range(0, 61, 5):
            rest = 100 - az - inn - oro
            if rest < 0: continue
            for split in ("BTP", "LIQ", "meta") if rest else ("-",):
                w = {k: v / 100 for k, v in dict(AZ=az, INNOV=inn, ORO=oro).items() if v}
                if rest: w.update({"BTP": rest / 100} if split == "BTP" else {"LIQ": rest / 100} if split == "LIQ" else {"BTP": rest / 200, "LIQ": rest / 200})
                a = ev(df, w); b = ev(df0, w) if inn else a
                c1 = ev(dfb, w) if "BTP" in w else a; c2 = (ev(dfb0, w) if inn else c1) if "BTP" in w else b
                rows.append(dict(AZ=az, INNOV=inn, ORO=oro, resto=rest, in_=split, **a, p400_senza_vantaggio_tech=b["p400"], dd_senza=b["dd"], p_dd15_senza=b["p_dd15"],
                                 p400_btp_oggi=c1["p400"], dd_btp=c1["dd"], pdd_btp=c1["p_dd15"], med_btp=c1["mediana"], p5_btp=c1["p5"], p400r_btp=c1["p400_reale"],
                                 p400_btp_oggi_senza_tech=c2["p400"], dd_btp0=c2["dd"], pdd_btp0=c2["p_dd15"]))
G = pd.DataFrame(rows); G["compatibile"] = (G.dd <= .15) & (G.p_dd15 <= .10)
G["compatibile_senza"] = (G.dd_senza <= .15) & (G.p_dd15_senza <= .10)
G["comp_btp"] = (G.dd_btp <= .15) & (G.pdd_btp <= .10); G["comp_btp0"] = (G.dd_btp0 <= .15) & (G.pdd_btp0 <= .10)
G.to_csv(ROOT / "esperimenti/E05_griglia.csv", index=False)
cols = ["AZ", "INNOV", "ORO", "resto", "in_", "p400", "p400_reale", "mediana", "p5", "dd", "p_dd15", "p400_senza_vantaggio_tech"]
out = dict(prove=len(G), compatibili=int(G.compatibile.sum()))
out["miglior_compatibile"] = G[G.compatibile].sort_values("p400", ascending=False).head(8)[cols].to_dict("records")
out["miglior_compatibile_senza_vantaggio_tech"] = G[G.compatibile_senza].sort_values("p400_senza_vantaggio_tech", ascending=False).head(5)[cols].to_dict("records")
for s in (.7, .8, .9):
    out[f"soglia_{int(s*100)}"] = dict(con_tech=G[G.p400 >= s].sort_values("dd").head(3)[cols].to_dict("records"),
                                      senza_vantaggio_tech=G[G.p400_senza_vantaggio_tech >= s].sort_values("dd_senza").head(3)[cols + ["dd_senza"]].to_dict("records"))
out["p400_massima_griglia"] = G.p400.max(); out["p400_reale_massima"] = G.p400_reale.max()
c3 = ["AZ", "INNOV", "ORO", "resto", "in_", "p400_btp_oggi", "p400r_btp", "med_btp", "p5_btp", "dd_btp", "pdd_btp", "p400_btp_oggi_senza_tech"]
out["btp_oggi_miglior_compatibile"] = G[G.comp_btp].sort_values("p400_btp_oggi", ascending=False).head(8)[c3].to_dict("records")
out["btp_oggi_senza_tech_miglior_compatibile"] = G[G.comp_btp0].sort_values("p400_btp_oggi_senza_tech", ascending=False).head(5)[c3].to_dict("records")
for s_ in (.7, .8): out[f"btp_oggi_soglia_{int(s_*100)}"] = G[G.p400_btp_oggi >= s_].sort_values("dd_btp").head(3)[c3].to_dict("records")
print("\nBTP OGGI compatibili\n", G[G.comp_btp].sort_values("p400_btp_oggi", ascending=False).head(8)[c3].round(3).to_string())
print("\nBTP OGGI + senza tech, compatibili\n", G[G.comp_btp0].sort_values("p400_btp_oggi_senza_tech", ascending=False).head(5)[c3].round(3).to_string())
for s_ in (.7, .8): print(f"\nBTP OGGI soglia {s_}: rischio minimo\n", G[G.p400_btp_oggi >= s_].sort_values("dd_btp").head(3)[c3].round(3).to_string())
(ROOT / "esperimenti/E05_obiettivo_400k.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
pd.set_option("display.width", 250)
print("prove", len(G), "compatibili", int(G.compatibile.sum()), "P400 max", round(G.p400.max(), 3), "P400 reale max", round(G.p400_reale.max(), 3))
print("\nMIGLIORI COMPATIBILI\n", G[G.compatibile].sort_values("p400", ascending=False).head(8)[cols].round(3).to_string())
print("\nMIGLIORI COMPATIBILI senza vantaggio tech\n", G[G.compatibile_senza].sort_values("p400_senza_vantaggio_tech", ascending=False).head(5)[cols].round(3).to_string())
for s in (.7, .8, .9):
    print(f"\nSOGLIA {s}: rischio minimo con tech\n", G[G.p400 >= s].sort_values("dd").head(3)[cols].round(3).to_string())
    print(" senza vantaggio tech\n", G[G.p400_senza_vantaggio_tech >= s].sort_values("dd_senza").head(3)[cols + ["dd_senza"]].round(3).to_string())
for lab, q in (("tuo mix esatto", "AZ==0 & INNOV==20 & ORO==20 & in_=='meta'"),) and ():
    pass
for lab, q in (("tuo mix", "AZ==0 & INNOV==20 & ORO==20 & in_=='meta'"), ("M1 vicino", "AZ==20 & INNOV==10 & ORO==20 & in_=='meta'"), ("equilibrato vicino", "AZ==30 & INNOV==0 & ORO==20 & in_=='meta'")):
    print(lab, G.query(q)[cols + ["p400_btp_oggi", "p400_btp_oggi_senza_tech", "dd_btp"]].round(3).to_string(header=False))
