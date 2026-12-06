"""Protocol 04: Davide's mix and the 'US tech' thesis. -> esperimenti/E04b_mix_davide.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from dati import RAW, fred, month_end, usd_per_eur
from simula import run, max_dd, cagr, TAX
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

vw, ew = section("Average Value Weighted Returns -- Monthly") / 100, section("Average Equal Weighted Returns -- Monthly") / 100
cap = section("Number of Firms in Portfolios") * section("Average Firm Size")   # beginning-of-month market cap by industry
mkt = (vw * cap).sum(axis=1) / cap.sum(axis=1)
cpi = fred("CPIAUCNS"); cpi.index = month_end(cpi.index); uinf = cpi.pct_change()

def stats(r):  # monthly returns series
    v = (1 + r).cumprod().values; pk = np.maximum.accumulate(np.concatenate([[1], v]))[1:]
    dd = 1 - v / pk; under, lng = 0, 0
    for x in dd: under = under + 1 if x > 0 else 0; lng = max(lng, under)
    return dict(cagr=float(v[-1] ** (12 / len(v)) - 1), vol=float(r.std() * 12 ** .5), max_dd=float(dd.max()), mesi_sottacqua_max=int(lng))

def roll(r, m=120): return ((1 + r).rolling(m).apply(np.prod, raw=True) ** (12 / m) - 1).dropna()

# ---- D: long US history, real USD
U = pd.concat(dict(MKT=mkt, HT=vw.HiTec, HT_EW=ew.HiTec, INF=uinf), axis=1, sort=True).dropna()
D = {"periodo": [str(U.index[0].date()), str(U.index[-1].date())]}
for k in ("MKT", "HT", "HT_EW"):
    real = (1 + U[k]) / (1 + U.INF) - 1
    rr = roll(real); D[k] = dict(**stats(real), quota_10a_perdita_reale=float((rr < 0).mean()), peggior_10a_reale=[str(rr.idxmin().date()), float(rr.min())])
for k in ("HT", "HT_EW"):
    D[k]["quota_10a_batte_mercato"] = float((roll(U[k]) > roll(U.MKT)).mean())
    D[k]["quota_10a_batte_mercato_dal_1991"] = float((roll(U[k]).loc["2001":] > roll(U.MKT).loc["2001":]).mean())
def recovery(r):  # dot-com: peak before 2003, trough, months until the peak level is regained
    L = (1 + r).cumprod(); pk = L.loc[:"2002"].idxmax(); after = L.loc[pk:]; back = after[after >= L[pk]].index
    return dict(picco=str(pk.date()), fondo=str(after.idxmin().date()), calo=float(1 - after.min() / L[pk]),
                mesi_per_recuperare=int(len(L.loc[pk:back[1]]) - 1) if len(back) > 1 else None)
D["bolla_2000"] = dict(HT_usd_nominale=recovery(U.HT), HT_usd_reale=recovery((1 + U.HT) / (1 + U.INF) - 1))

# ---- EUR dataset with EW tech
df = pd.read_parquet(ROOT / "dati/processed/mensile_02.parquet")
fx = usd_per_eur(); fxr = fx.shift(1) / fx
ew_eur = ((1 + ew.HiTec) * fxr - 1).reindex(df.index)
df_ew = df.copy(); df_ew["INNOV"] = ew_eur.values
D["bolla_2000"].update(HT_eur_nominale=recovery(df.INNOV), HT_eur_reale_it=recovery((1 + df.INNOV) / (1 + df.INFL) - 1), mondo_eur_nominale=recovery(df.AZ))
n = len(df); g = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
gap = g(df.INNOV) - g(df.AZ)
def shifted(frac):  # remove frac of INNOV's geometric edge over AZ, keeping its shape
    d = df.copy(); target = g(df.INNOV) - frac * gap; lo, hi = -.05, .05
    for _ in range(60):
        c = (lo + hi) / 2; (lo, hi) = (c, hi) if g(df.INNOV + c) < target else (lo, c)
    d["INNOV"] = df.INNOV + c; return d

P = {"M0 mix di Davide": dict(INNOV=.2, ORO=.2, BTP=.25, LIQ=.35), "M1 correzione": dict(AZ=.15, INNOV=.1, ORO=.2, BTP=.3, LIQ=.25),
     "15% equilibrato": dict(AZ=.3, BTP=.25, LIQ=.25, ORO=.2)}
inf = df.INFL.values; liq = df.LIQ.values
rng = np.random.default_rng(4); NP, H, B = 10000, 120, 12
IDX = ((rng.integers(0, n, size=(NP, H // B))[:, :, None] + np.arange(B)) % n).reshape(NP, -1)

def boot(r, w):
    paths = np.cumprod(1 + r[IDX], axis=1); v = paths[:, -1]; v5 = paths[:, 59]
    mdd = (1 - paths / np.maximum.accumulate(np.concatenate([np.ones((NP, 1)), paths], 1), axis=1)[:, 1:]).max(1)
    tax = sum(w[a] * TAX[a] for a in w); net = v - tax * np.clip(v - 1, 0, None); real = net / np.prod(1 + inf[IDX], axis=1)
    pc = lambda x: {p: round(float(np.percentile(x, p)) * 250000) for p in (5, 25, 50, 75, 95)}
    return dict(finale_lordo=pc(v), finale_netto=pc(net), finale_reale=pc(real), p_finale_sotto_250k=float((net < 1).mean()),
                p_perdita_reale=float((real < 1).mean()), p_anno5_sotto_250k=float((v5 < 1).mean()), p_dd_oltre_15=float((mdd > .15).mean()),
                dd_mediana=float(np.median(mdd)), dd_p95=float(np.percentile(mdd, 95)), reale_annuo_mediano=float(np.median(real) ** .1 - 1))

def full(d, w):
    o = run(d, w); gr = run(d, w, costs=False, taxes=False); r = o.ret.values; ex = r - liq
    neg = np.minimum(ex, 0); v = o.V.values; dd = 1 - v / np.maximum.accumulate(np.concatenate([[1], v]))[1:]
    ci = np.cumprod(1 + inf); realv = o.NET.values / ci
    r12 = pd.Series(v).pct_change(12).min(); r60 = pd.Series(realv).pct_change(60)
    A = dict(cagr_lordo=cagr(gr.V.iloc[-1], n), cagr_netto=cagr(o.NET.iloc[-1], n), cagr_netto_reale=float((o.NET.iloc[-1] / ci[-1]) ** (12 / n) - 1),
             vol=float(r.std() * 12 ** .5), sharpe=float(ex.mean() / ex.std() * 12 ** .5), sortino=float(ex.mean() / np.sqrt((neg ** 2).mean()) * 12 ** .5),
             max_dd=max_dd(v), cvar5_mensile=float(np.sort(r)[: max(1, int(.05 * n))].mean()), ulcer=float(np.sqrt((dd ** 2).mean())),
             peggiori_12m=float(r12), peggiori_5a_reali=float(r60.min()))
    # E: every historical start month
    starts = {}
    for m in (60, 120):
        out = np.array([v[i + m - 1] / (v[i - 1] if i else 1) for i in range(n - m + 1)])
        outr = np.array([realv[i + m - 1] / (realv[i - 1] if i else 1) for i in range(n - m + 1)])
        starts[f"{m//12}a"] = dict(partenze=len(out), quota_meno_soldi=float((out < 1).mean()), quota_perdita_reale=float((outr < 1).mean()),
                                   peggiore_annuo=float(out.min() ** (12 / m) - 1), mediano_annuo=float(np.median(out) ** (12 / m) - 1))
    return dict(storia=A, partenze=starts, bootstrap=boot(r, w), compatibile=bool(A["max_dd"] <= .15 and boot(r, w)["p_dd_oltre_15"] <= .10))

R = {k: full(df, w) for k, w in P.items()}
R["M0-EW (tech equal weight, NON investibile)"] = full(df_ew, P["M0 mix di Davide"])
for frac, lab in ((1, "M0 senza vantaggio tech"), (.5, "M0 con metà vantaggio tech")):
    R[lab] = full(shifted(frac), P["M0 mix di Davide"])
yr = (1 + df.INFL).groupby(df.index.year).prod() - 1; yr = yr[yr.index < 2026]
Finf = dict(aritmetica_annua=float(yr.mean()), geometrica_annua=float((1 + yr).prod() ** (1 / len(yr)) - 1), mediana_annua=float(yr.median()),
            dev_std_annua=float(yr.std()), anni=[int(yr.index[0]), int(yr.index[-1])], vantaggio_tech_annuo_su_AZ=float(gap))
res = dict(D_storia_usa=D, portafogli=R, F_inflazione=Finf)
(ROOT / "esperimenti/E04b_mix_davide.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
print(json.dumps(res, indent=1, ensure_ascii=False))
