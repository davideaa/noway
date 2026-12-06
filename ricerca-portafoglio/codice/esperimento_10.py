"""Protocol 10: definitive comparison (Tranquilla, Equilibrata, Crescita, S&P 500), inflation 3.5% (stress 4.5%),
block bootstrap vs iid reshuffle, T1 (Sharpe real? t, block sign-flip permutation, DSR), T2 (Crescita > Equilibrata?).
-> esperimenti/E10_confronto.json"""
import json, math
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import norm, skew, kurtosis
ROOT = Path(__file__).resolve().parents[1]
ns = {"__file__": str(ROOT / "codice/esperimento_09.py")}
exec((ROOT / "codice/esperimento_09.py").read_text().split("out = dict(A={}")[0], ns)
g, W, n, SC, RISKY, A, NP, IDX, PP, cash, CAP, FLOOR_F, run, TAX, shift, SP, stats_paths, YLD = tuple(ns[k] for k in
    "g W n SC RISKY A NP IDX PP cash CAP FLOOR_F run TAX shift SP stats_paths".split()) + (ns["ns"]["YLD"],)
dy, price = ns["ns"]["dy"], ns["ns"]["price"]
INF, INF_S = 1.035, 1.045
rng = np.random.default_rng(10)
IDX_IID = rng.integers(0, n, size=(NP, 120))
def pp_for(ix):
    yl = YLD + np.cumsum(dy[ix], axis=1); grid = np.linspace(-.02, .15, 341); P = np.empty_like(yl)
    for j in range(120):
        m = 119 - j; tab = np.array([price(v, m) for v in grid]); P[:, j] = np.interp(np.clip(yl[:, j], -.02, .15), grid, tab)
    return P
PPS = {"blocchi": (IDX, PP), "rimescolati": (IDX_IID, pp_for(IDX_IID))}
rf_m = 1.026 ** (1 / 12) - 1
BF = np.arange(100000, 1500001, 20000); BD = np.arange(0, 0.71, 0.01)
def extra(V, fin):
    V1 = np.concatenate([np.ones((V.shape[0], 1)), V], 1); R = V1[:, 1:] / V1[:, :-1] - 1
    mdd = (1 - V1 / np.maximum.accumulate(V1, 1)).max(1); f = CAP * fin
    return dict(media_aritmetica=float(np.median(R.mean(1) * 12)), finale={p: round(float(np.percentile(f, p))) for p in (5, 25, 50, 75, 95)},
                media_finale=round(float(f.mean())), p400=float((f >= 400000).mean()), p_perde_potere=float((f < CAP * INF ** 10).mean()),
                p_perde_potere_stress=float((f < CAP * INF_S ** 10).mean()), p_calo_oltre_15=float((mdd > .15).mean()),
                distr_finale=np.histogram(np.clip(f, BF[0], BF[-1] - 1), BF)[0].tolist(), distr_calo=np.histogram(np.clip(mdd, 0, .699), BD)[0].tolist())
out = dict(inflazione=INF, inflazione_stress=INF_S, pareggio=CAP * INF ** 10, pareggio_stress=CAP * INF_S ** 10, bins_finale=BF.tolist(), bins_calo=BD.tolist(), sim={}, storia={}, test={})
for meth, (ix, P) in PPS.items():
    out["sim"][meth] = {}
    for sc, tg in SC.items():
        d = W.copy()
        for a, t in tg.items(): d[a] = shift(W[a], t)
        rg = np.cumprod(1 + run(d, RISKY).ret.values[ix], axis=1); rn = rg - .26 * np.clip(rg - 1, 0, None)
        ag = np.cumprod(1 + run(d, A).ret.values[ix], axis=1); an = ag - sum(A[k] * TAX[k] for k in A) * np.clip(ag - 1, 0, None)
        spr = shift(SP, {"base": g(SP), "prudente": .06, "pessimista": .04}[sc]).values
        sg_ = np.cumprod((1 + spr[ix]) * (1 - (.0007 + .002) / 12), axis=1); sn = sg_ - .26 * np.clip(sg_ - 1, 0, None)
        res = {}
        for nome, floor in (("Tranquilla", 300000), ("Equilibrata", 250000)):
            b = floor / FLOOR_F / CAP; r = 1 - b; V = b * (P + cash) + r * rg; fin = b * (1 + cash[-1]) + r * rn[:, -1]
            res[nome] = {**stats_paths(V, fin, rf_m), **extra(V, fin)}
        res["Crescita"] = {**stats_paths(ag, an[:, -1], rf_m), **extra(ag, an[:, -1])}
        res["S&P 500"] = {**stats_paths(sg_, sn[:, -1], rf_m), **extra(sg_, sn[:, -1])}
        out["sim"][meth][sc] = res
        print(meth, sc, {k: (v["finale"][50] // 1000, v["finale"][5] // 1000, round(v["sharpe"], 2), round(v["calo"]["caso_brutto"], 3), round(v["p_calo_oltre_15"], 2), round(v["p_perde_potere"], 2)) for k, v in res.items()})
# history 2006-2026 and tests
dsr0 = json.loads((ROOT / "app/dati_app.json").read_text())["dsr"]; N = 3086 + 1138; gam = 0.5772156649
SR0 = math.sqrt(dsr0["var_sr"]) * ((1 - gam) * norm.ppf(1 - 1 / N) + gam * norm.ppf(1 - 1 / (N * math.e)))
liq = W["LIQ"].values; series = {}
for nome, floor in (("Tranquilla", 300000), ("Equilibrata", 250000), ("Crescita", None)):
    w = A if floor is None else {"BTP": floor / FLOOR_F / CAP, **{k: v * (1 - floor / FLOOR_F / CAP) for k, v in RISKY.items()}}
    o = run(W, w); series[nome] = (o.ret.values, o.NET.values)
v = np.cumprod((1 + SP.values) * (1 - (.0007 + .002) / 12)); series["S&P 500"] = (np.concatenate([[v[0] - 1], v[1:] / v[:-1] - 1]), v - .26 * np.clip(v - 1, 0, None))
prng = np.random.default_rng(11); NPERM = 20000; nb = n // 12
signs = np.repeat(prng.choice([-1.0, 1.0], size=(NPERM, nb)), 12, axis=1)
def perm_p(x):
    x = x[:nb * 12]; obs = x.mean(); return float(((signs * x).mean(1) >= obs).mean())
for nome, (R, NET) in series.items():
    ex = R - liq; sr = ex.mean() / ex.std(ddof=1); sk, ku = skew(ex), kurtosis(ex, fisher=False)
    dsr = norm.cdf((sr - SR0) * math.sqrt(n - 1) / math.sqrt(1 - sk * sr + (ku - 1) / 4 * sr ** 2))
    V = np.cumprod(1 + R)
    st = stats_paths(V[None, :], np.array([NET[-1] ** (120 / n)]), liq.mean())
    for k in ("oltre_5", "oltre_10"): st["episodi_10anni"][k] /= 2
    st["rend_annuo_lordo"] = float(V[-1] ** (12 / n) - 1); st["calmar"] = st["rend_annuo_lordo"] / st["calo"]["medio"]   # 20 years, not 10
    p = perm_p(ex)
    out["storia"][nome] = {**st, "rend_annuo_netto": float(NET[-1] ** (12 / n) - 1), "media_aritmetica": float(R.mean() * 12), "finale_20anni": round(float(NET[-1] * CAP)),
                           "t": float(ex.mean() / ex.std(ddof=1) * math.sqrt(n)), "p_permutazione": p, "sharpe_annuo": float(sr * math.sqrt(12)), "dsr": float(dsr),
                           "asimmetria": float(sk), "curtosi": float(ku), "sharpe_dimostrato": bool(p < .05 and dsr > .95)}
    print("storia", nome, {k: round(out["storia"][nome][k], 3) for k in ("t", "p_permutazione", "sharpe_annuo", "dsr", "rend_annuo_netto", "media_aritmetica")})
out["test"]["SR0_annuo"] = SR0 * math.sqrt(12); out["test"]["N_prove"] = N
diff = series["Crescita"][0] - series["Equilibrata"][0]; p_pair = perm_p(diff)
B = out["sim"]["blocchi"]
c2 = all(B[s]["Crescita"]["finale"][50] >= B[s]["Equilibrata"]["finale"][50] and B[s]["Crescita"]["finale"][5] >= B[s]["Equilibrata"]["finale"][5] for s in SC)
c3 = all(B[s]["Crescita"]["p_calo_oltre_15"] <= B[s]["Equilibrata"]["p_calo_oltre_15"] for s in SC)
out["test"]["T2"] = dict(p_appaiato=p_pair, t_appaiato=float(diff.mean() / diff.std(ddof=1) * math.sqrt(n)), cond1=p_pair < .05, cond2=c2, cond3=c3, crescita_migliore=bool(p_pair < .05 and c2 and c3))
print("T2", out["test"]["T2"], "SR0 annuo", round(out["test"]["SR0_annuo"], 3))
(ROOT / "esperimenti/E10_confronto.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
