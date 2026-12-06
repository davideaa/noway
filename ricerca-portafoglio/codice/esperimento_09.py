"""Protocol 09: full statistics of the 3 options (+S&P 500), causes of drawdowns, rate-based predictability (H1-H4).
-> esperimenti/E09_statistiche.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.api as sm
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "codice"))
src = (ROOT / "codice/esperimento_08.py").read_text().split("INF = {")[0]          # E08 setup: data, scenarios, bootstrap, BTP paths
ns = {"__file__": str(ROOT / "codice/esperimento_08.py")}; exec(src, ns)
g, W, n, SC, RISKY, A, NP, IDX, PP, cash, CAP, FLOOR_F, run, TAX, shift, SP, sp_net_paths = (ns[k] for k in
    "g W n SC RISKY A NP IDX PP cash CAP FLOOR_F run TAX shift SP sp_net_paths".split())
from dati import fred, month_end

def stats_paths(V, net_final, rf_m):
    """V: NP x 120 gross values (start 1 implied). Returns dict of medians / distributions across paths."""
    V1 = np.concatenate([np.ones((V.shape[0], 1)), V], 1); R = V1[:, 1:] / V1[:, :-1] - 1; ex = R - rf_m
    sd = R.std(1, ddof=1); sharpe = ex.mean(1) / sd * np.sqrt(12)
    dn = np.sqrt((np.minimum(ex, 0) ** 2).mean(1)); sortino = ex.mean(1) / np.where(dn > 0, dn, np.nan) * np.sqrt(12)
    pos, neg = np.where(R > 0, R, 0).sum(1), -np.where(R < 0, R, 0).sum(1); pf = pos / np.where(neg > 0, neg, np.nan)
    peak = np.maximum.accumulate(V1, 1); dd = 1 - V1 / peak; mdd = dd.max(1)
    def episodes(th):
        c = np.zeros(V.shape[0])
        for p in range(V.shape[0]):
            k, armed = 0, True
            for t in range(1, 121):
                if dd[p, t] == 0: armed = True
                elif armed and dd[p, t] >= th: k += 1; armed = False
            c[p] = k
        return c
    uw = dd[:, 1:] > 1e-9; spells = []
    for p in range(0, V.shape[0], 10):
        L = 0
        for x in uw[p]:
            if x: L += 1
            elif L: spells.append(L); L = 0
        if L: spells.append(L)
    cagr_net = net_final ** (1 / 10) - 1; ann = (V1[:, -1]) ** (1 / 10) - 1
    r12 = V1[:, 12:] / V1[:, :-12] - 1
    h = np.histogram(mdd * 100, bins=np.arange(0, 101, 1))[0]
    e5, e10 = episodes(.05), episodes(.10)
    return dict(rend_annuo_netto=float(np.median(cagr_net)), rend_annuo_lordo=float(np.median(ann)), volatilita=float(np.median(sd) * np.sqrt(12)),
                sharpe=float(np.nanmedian(sharpe)), sortino=float(np.nanmedian(sortino)), calmar=float(np.median(ann / np.maximum(mdd, 1e-9))),
                profit_factor=float(np.nanmedian(pf)), mesi_positivi=float((R > 0).mean()), peggior_mese_tipico=float(np.median(R.min(1))),
                peggior_mese_1su20=float(np.percentile(R.min(1), 5)), peggiori_12m_tipico=float(np.median(r12.min(1))),
                calo=dict(medio=float(mdd.mean()), mediano=float(np.median(mdd)), piu_frequente=float(h.argmax() + .5) / 100, caso_brutto=float(np.percentile(mdd, 95))),
                episodi_10anni=dict(oltre_5=float(e5.mean()), oltre_10=float(e10.mean()), p_almeno_uno_5=float((e5 > 0).mean()), p_almeno_uno_10=float((e10 > 0).mean())),
                mesi_sotto_massimo=dict(quota=float(uw.mean()), durata_media=float(np.mean(spells)) if spells else 0.0))

out = dict(A={}, B={}, C={})
rf_m = (1.026) ** (1 / 12) - 1
for sc, tg in SC.items():
    d = W.copy()
    for a, t in tg.items(): d[a] = shift(W[a], t)
    rg = np.cumprod(1 + run(d, RISKY).ret.values[IDX], axis=1); rn = rg - .26 * np.clip(rg - 1, 0, None)
    ag = np.cumprod(1 + run(d, A).ret.values[IDX], axis=1); an = ag - sum(A[k] * TAX[k] for k in A) * np.clip(ag - 1, 0, None)
    res, cause = {}, {}
    for nome, floor in (("Tranquilla", 300000), ("Equilibrata", 250000)):
        b = floor / FLOOR_F / CAP; r = 1 - b; Bp = PP + cash; V = b * Bp + r * rg
        res[nome] = stats_paths(V, b * (1 + cash[-1]) + r * rn[:, -1], rf_m)
        V1 = np.concatenate([np.ones((NP, 1)), V], 1); B1 = np.concatenate([np.ones((NP, 1)), Bp], 1); G1 = np.concatenate([np.ones((NP, 1)), rg], 1)
        peak = np.maximum.accumulate(V1, 1); tt = (1 - V1 / peak).argmax(1)
        tp = np.array([int(np.argmax(V1[p, :tt[p] + 1])) for p in range(NP)]); ix = np.arange(NP)
        dB = b * (B1[ix, tt] - B1[ix, tp]) / V1[ix, tp]; dR = r * (G1[ix, tt] - G1[ix, tp]) / V1[ix, tp]
        quando = np.array([2026 + (t - 1) // 12 for t in tt])
        cause[nome] = dict(perdita_da_btp_media=float(dB.mean()), perdita_da_rischio_media=float(dR.mean()),
                           btp_causa_principale=float((dB < dR).mean()), mesi_dall_inizio_mediana=float(np.median(tt)),
                           calo_nei_primi_3_anni=float((tt <= 36).mean()))
    res["Crescita"] = stats_paths(ag, an[:, -1], rf_m)
    spr = shift(SP, {"base": g(SP), "prudente": .06, "pessimista": .04}[sc]).values
    sg_, sn = sp_net_paths(spr); res["S&P 500"] = stats_paths(sg_, sn[:, -1], rf_m)
    out["A"][sc] = res; out["B"][sc] = cause
    print(sc, {k: (round(v["sharpe"], 2), round(v["profit_factor"], 2), round(v["calo"]["mediano"], 3), round(v["episodi_10anni"]["oltre_5"], 2)) for k, v in res.items()})

# history Oct 2006 - Sep 2026 (constant-maturity BTP, as E08)
hist, contrib = {}, {}
rfh = W["LIQ"].values
for nome, floor in (("Tranquilla", 300000), ("Equilibrata", 250000), ("Crescita", None)):
    w = A if floor is None else {"BTP": floor / FLOOR_F / CAP, **{k: v * (1 - floor / FLOOR_F / CAP) for k, v in RISKY.items()}}
    o = run(W, w); V = o.V.values / o.V.values[0] * (1 + o.ret.values[0]); hist[nome] = (V, o.NET.values, w)
v = np.cumprod((1 + SP.values) * (1 - (.0007 + .002) / 12)); hist["S&P 500"] = (v, v - .26 * np.clip(v - 1, 0, None), {})
out["A"]["storia"] = {}
for nome, (V, NET, w) in hist.items():
    s = stats_paths(V[None, :], np.array([NET[-1] ** (120 / n)]), rfh.mean())
    s["rend_annuo_netto"] = float(NET[-1] ** (12 / n) - 1); s["rend_annuo_lordo"] = float(V[-1] ** (12 / n) - 1); s["calmar"] = s["rend_annuo_lordo"] / s["calo"]["medio"]   # fix: 20 years, not 10 (declared in DEVIAZIONI P09)
    for k in ("oltre_5", "oltre_10"): s["episodi_10anni"][k] /= 2           # 20 years -> per 10 years
    out["A"]["storia"][nome] = s
    # episodes > 5% with per-asset contribution (target weights x asset return peak->trough, approximate)
    V1 = np.concatenate([[1], V]); peak = np.maximum.accumulate(V1); dd = 1 - V1 / peak; eps = []; t = 1
    while t <= n:
        if dd[t] >= .05:
            s0 = t
            while s0 > 0 and dd[s0 - 1] > 0: s0 -= 1
            e = t
            while e <= n and dd[e] > 0: e += 1
            tr = s0 + int(np.argmax(dd[s0:e])); pk = s0 - 1
            cr = {a: round(float(wa * ((1 + W[a].iloc[pk:tr]).prod() - 1)), 4) for a, wa in w.items() if wa > 0} if w else {"SP500": round(float((1 + SP.iloc[pk:tr]).prod() - 1), 4)}
            eps.append(dict(inizio=str(W.index[pk].date())[:7], fondo=str(W.index[tr - 1].date())[:7], recupero=str(W.index[e - 1].date())[:7] if e <= n else "non ancora",
                            calo=round(float(dd[tr]), 4), contributi=cr))
            t = e
        t += 1
    contrib[nome] = eps
out["B"]["storia"] = contrib
for k, v in contrib.items(): print(k, [(e["inizio"], e["fondo"], e["calo"], e["contributi"]) for e in v])

# Part C: predictability from rates
yi, yd, s3 = (month_end(x.index) for x in ()), None, None
def ser(sid): s = fred(sid); s.index = month_end(s.index); return s / 100
yi, yd, s3 = ser("IRLTLT01ITM156N"), ser("IRLTLT01DEM156N"), ser("IR3TIB01DEM156N")
df = pd.read_parquet(ROOT / "dati/processed/mensile_02.parquet")
F = pd.DataFrame(dict(BTP=df.BTP, BUND=df.BUND, AZ=df.AZ, LIQ=df.LIQ, yi=yi, yd=yd, s3=s3)).loc["1991-04":"2026-09"]
fwd = lambda r: (1 + r).rolling(12).apply(np.prod, raw=True).shift(-12) - 1
F["xBTP"] = fwd(F.BTP) - fwd(F.LIQ); F["xBB"] = fwd(F.BTP) - fwd(F.BUND); F["xAZ"] = fwd(F.AZ) - fwd(F.LIQ)
F["H1"] = F.yi - F.s3; F["H2"] = F.yi - F.yd; F["H3"] = F.yi - F.yi.shift(12); F["H4"] = F.yd - F.s3
HYP = {"H1": ("xBTP", "BTP", "LIQ"), "H2": ("xBB", "BTP", "BUND"), "H3": ("xBTP", "BTP", "LIQ"), "H4": ("xAZ", "AZ", "LIQ")}
OOS0 = pd.Timestamp("2006-01-31")
for h, (y, inst, alt) in HYP.items():
    D = F[[h, y]].dropna()
    m = sm.OLS(D[y], sm.add_constant(D[h])).fit(cov_type="HAC", cov_kwds=dict(maxlags=12))
    preds, bench, real, dates = [], [], [], []
    for t in F.index[F.index >= OOS0]:
        if pd.isna(F.at[t, h]): continue
        tr = D[D.index <= t - pd.offsets.MonthEnd(12)]                     # only targets already known at t
        if len(tr) < 60: continue
        b = np.polyfit(tr[h], tr[y], 1); preds.append(b[0] * F.at[t, h] + b[1]); bench.append(tr[y].mean()); real.append(F.at[t, y]); dates.append(t)
    P = pd.DataFrame(dict(p=preds, b=bench, y=real), index=dates)
    PK = P.dropna(); r2 = 1 - ((PK.y - PK.p) ** 2).sum() / ((PK.y - PK.b) ** 2).sum()
    # timing rule: signal at t decides month t+1; costs 0.1% per switch
    sig = (P.p > 0).astype(float); rr = F[inst].shift(-1).reindex(P.index); ra = F[alt].shift(-1).reindex(P.index); rf = F.LIQ.shift(-1).reindex(P.index)
    ok = rr.notna() & ra.notna()
    sig, rr, ra, rf = sig[ok], rr[ok], ra[ok], rf[ok]
    sw = sig.diff().abs().fillna(0); strat = sig * rr + (1 - sig) * ra - .001 * sw
    shp = lambda x: float((x - rf).mean() / (x - rf).std() * np.sqrt(12))
    sh_s, sh_b = shp(strat), shp(rr)
    passed = abs(m.tvalues[h]) > 2.5 and r2 > 0 and sh_s - sh_b >= .10
    out["C"][h] = dict(beta=float(m.params[h]), t_nw=float(m.tvalues[h]), r2_in=float(m.rsquared), n=int(m.nobs), r2_oos=float(r2),
                       sharpe_regola=sh_s, sharpe_tenere=sh_b, quota_mesi_dentro=float(sig.mean()), cambi=int(sw.sum()), passa=bool(passed),
                       segnale_oggi=float(F[h].dropna().iloc[-1]), data_segnale=str(F[h].dropna().index[-1].date()), previsione_oggi=float(preds[-1]) if preds else None)
    print(h, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in out["C"][h].items()})
(ROOT / "esperimenti/E09_statistiche.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
