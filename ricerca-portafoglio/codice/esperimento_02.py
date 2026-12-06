"""Protocol 02: 15% drawdown portfolio, role audit, stock-bond correlation regime, walk-forward choices.
Run: python3 codice/esperimento_02.py -> esperimenti/E02_*.json/csv
"""
import itertools, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from simula import run, max_dd, cagr, boot_dd_prob

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "esperimenti"
df = pd.read_parquet(ROOT / "dati/processed/mensile_02.parquet")
IDX = df.index
CRISI = {"BTP e lira 1992": ("1992-06", "1993-03"), "obbligazioni 1994": ("1994-01", "1994-12"),
         "dot-com 2000-2003": ("2000-04", "2003-03"), "crisi 2008-2009": ("2007-11", "2009-03"),
         "debito sovrano 2011": ("2011-04", "2011-12"), "shock 2018": ("2018-10", "2018-12"),
         "Covid 2020": ("2020-02", "2020-03"), "tassi 2022": ("2022-01", "2022-10")}
ASSETS = ["AZ", "INNOV", "BUND", "BTP", "LIQ", "ORO"]


ESTESO = "--esteso" in sys.argv
TAG = "E02b" if ESTESO else "E02"
ORO_G = [round(.05 * i, 2) for i in range(11 if ESTESO else 7)]
INN_G = [round(.05 * i, 2) for i in range(7 if ESTESO else 3)]


def grid():
    ports = {}
    for az, oro, inn in itertools.product([0, .1, .2, .3, .4, .5, .6], ORO_G, INN_G):
        rest = round(1 - az - oro - inn, 4)
        if rest < -1e-9 or az + inn > .7 + 1e-9:
            continue
        for share, kind in [(0, "-")] + list(itertools.product([.5, 1.0], ["BUND", "BTP", "MIX"])):
            b = rest * share
            w = dict(AZ=az, ORO=oro, INNOV=inn, LIQ=round(rest - b, 6), BUND=0.0, BTP=0.0)
            if kind == "MIX":
                w["BUND"] = w["BTP"] = b / 2
            elif kind != "-":
                w[kind] = b
            ports[(round(az, 2), round(oro, 2), round(inn, 2), share, kind)] = {k: v for k, v in w.items() if v > 1e-12}
    return ports


def label(w):
    return " ".join(f"{k}{w[k]*100:.0f}" for k in ASSETS if w.get(k, 0) > 1e-9)


def neighbours(key):
    az, oro, inn, share, kind = key
    return [(round(az + d, 2), oro, inn, share, kind) for d in (-.1, .1)] + \
           [(az, round(oro + d, 2), inn, share, kind) for d in (-.05, .05)]


def choose(keys_metrics, limit, plimit):
    """keys_metrics: dict key -> dict(cagr, dd, p). Return best compatible with plateau>=2."""
    comp = {k for k, m in keys_metrics.items() if m["dd"] <= limit and m["p"] <= plimit}
    for k in sorted(comp, key=lambda k: -keys_metrics[k]["cagr"]):
        if sum(n in comp for n in neighbours(k)) >= 2:
            return k, len(comp)
    return None, len(comp)


def roll_share(a, b, win):
    """share of rolling windows where cumulative a beats cumulative b."""
    ca, cb = np.log1p(a).rolling(win).sum(), np.log1p(b).rolling(win).sum()
    d = (ca - cb).dropna()
    return float((d > 0).mean()), len(d)


def decades():
    return [("1991", "2000"), ("2001", "2010"), ("2011", "2020"), ("2021", "2026")]


def tot(x):
    return float((1 + x).prod() - 1)


def main():
    ports = grid()
    print("portafogli:", len(ports))
    R, NETC, rows = {}, {}, []
    for k, w in ports.items():
        o = run(df, w)
        R[k] = o.ret.values
        NETC[k] = cagr(o.NET.iloc[-1], len(o))
    # ---------- full-period choice (15%) ----------
    full = {}
    for k in ports:
        dd = max_dd(np.cumprod(1 + R[k]))
        p15 = boot_dd_prob(R[k], .15, n=5000)[0] if dd <= .15 else 1.0
        p10 = boot_dd_prob(R[k], .10, n=5000)[0] if dd <= .15 else None
        full[k] = dict(cagr=NETC[k], dd=dd, p=p15, p10=p10)
        rows.append(dict(portafoglio=label(ports[k]), cagr_netto=NETC[k], max_dd=dd, p_dd15_10anni=p15, p_dd10_10anni=p10,
                         **{a: ports[k].get(a, 0) for a in ASSETS}))
    pd.DataFrame(rows).to_csv(OUT / f"{TAG}_griglia.csv", index=False, float_format="%.5f")
    k15, n15 = choose(full, .15, .10)
    k12, n12 = choose(full, .12, .05)
    k10, n10 = choose(full, .10, .10)
    print("scelta 15%:", label(ports[k15]), full[k15], "compatibili", n15)
    print("rigorosa 12%:", label(ports[k12]) if k12 else None)
    print("limite 10% (stesso universo):", label(ports[k10]) if k10 else None, full.get(k10))

    # ---------- crises, years, euros for chosen and comparators ----------
    comp = {"scelto_15": ports[k15], "rigoroso_12": ports[k12], "limite_10": ports[k10],
            "60_40": dict(AZ=.6, BUND=.4), "liquidita": dict(LIQ=1.0)}
    crisi_port = {}
    for nm, w in comp.items():
        o = run(df, w)
        yr = (1 + o.ret).groupby(o.index.year).prod() - 1
        crisi_port[nm] = dict(
            pesi=w, etichetta=label(w), cagr_netto=cagr(o.NET.iloc[-1], len(o)), max_dd=max_dd(o.V.values),
            perdita_max_euro=max_dd(o.V.values) * 250000,
            crisi={c: dict(rend=tot(o.ret.loc[a:b]), dd=max_dd(np.cumprod(1 + o.ret.loc[a:b].values))) for c, (a, b) in CRISI.items()},
            annuali={int(y): float(v) for y, v in yr.items()},
            reale=float(((1 + o.ret).prod() / (1 + df.INFL.fillna(0)).prod()) ** (12 / len(o)) - 1),
            valore_finale_250k_netto=float(o.NET.iloc[-1] * 250000))
    asset_crisi = {a: {c: tot(df[a].loc[x:y]) for c, (x, y) in CRISI.items()} for a in ASSETS}

    # ---------- role audit ----------
    az, liq, infl = df.AZ, df.LIQ, df.INFL.fillna(0)
    bad = az < -0.05
    ruoli = {}
    s, n = roll_share(df.AZ, df.LIQ, 120)
    ruoli["AZ premio al rischio"] = dict(prova="AZ batte LIQ su 10 anni mobili", quota=s, finestre=n, soglia=.7, svolto=s >= .7,
                                         decenni={f"{a}-{b}": tot(az.loc[a:b]) - tot(liq.loc[a:b]) for a, b in decades()})
    s, n = roll_share(df.INNOV, df.AZ, 120)
    ruoli["INNOV innovazione"] = dict(prova="INNOV batte AZ su 10 anni mobili", quota=s, finestre=n, soglia=.6, svolto=s >= .6,
                                      decenni={f"{a}-{b}": tot(df.INNOV.loc[a:b]) - tot(az.loc[a:b]) for a, b in decades()})
    for a, nm in (("BUND", "BUND difesa"), ("ORO", "ORO protezione crisi")):
        m = float(df[a][bad].mean())
        pos = sum(asset_crisi[a][c] > 0 for c in CRISI)
        ruoli[nm] = dict(prova=f"rendimento medio quando AZ < -5% nel mese; crisi positive su 8", media_mesi_neri=m, mesi_neri=int(bad.sum()),
                         crisi_positive=pos, svolto=bool(m > 0 and pos >= 5),
                         decenni={f"{x}-{y}": float(df[a].loc[x:y][bad.loc[x:y]].mean()) if bad.loc[x:y].any() else None for x, y in decades()})
    s, n = roll_share(df.BTP, df.BUND, 120)
    ruoli["BTP carry"] = dict(prova="BTP batte BUND su 10 anni mobili", quota=s, finestre=n, soglia=.6, svolto=s >= .6,
                              decenni={f"{a}-{b}": tot(df.BTP.loc[a:b]) - tot(df.BUND.loc[a:b]) for a, b in decades()})
    s, n = roll_share(df.LIQ, infl, 60)
    ruoli["LIQ riserva reale"] = dict(prova="LIQ batte l'inflazione su 5 anni mobili", quota=s, finestre=n, soglia=.7, svolto=s >= .7,
                                      decenni={f"{a}-{b}": tot(liq.loc[a:b]) - tot(infl.loc[a:b]) for a, b in decades()})
    yi = (1 + infl).groupby(IDX.year).prod() - 1
    yo = (1 + df.ORO).groupby(IDX.year).prod() - 1
    hi = yi[yi > .03].index
    oro_inf = float(((1 + yo.loc[hi]) / (1 + yi.loc[hi]) - 1).mean())
    ruoli["ORO protezione inflazione"] = dict(prova="rendimento reale medio negli anni con inflazione > 3%", anni=[int(x) for x in hi],
                                             reale_medio=oro_inf, svolto=oro_inf > 0)
    for a in ("BUND", "BTP", "AZ", "LIQ"):
        ruoli.setdefault("inflazione_alta_altri", {})[a] = float(((1 + ((1 + df[a]).groupby(IDX.year).prod() - 1).loc[hi]) / (1 + yi.loc[hi]) - 1).mean())

    # ---------- correlation regime ----------
    corr = df.AZ.rolling(36).corr(df.BUND)
    inf36 = (np.log1p(infl).rolling(36).sum() / 3).apply(np.expm1)
    ok = corr.notna() & inf36.notna()
    reg = dict(corr_media_inflazione_alta=float(corr[ok & (inf36 > .03)].mean()), mesi_alta=int((ok & (inf36 > .03)).sum()),
               corr_media_inflazione_bassa=float(corr[ok & (inf36 <= .03)].mean()), mesi_bassa=int((ok & (inf36 <= .03)).sum()),
               per_periodo={f"{a}-{b}": float(corr.loc[a:b].mean()) for a, b in decades()},
               serie=[[d.strftime("%Y-%m"), round(float(c), 3), round(float(i), 4)] for d, c, i in zip(corr.index, corr, inf36) if not np.isnan(c)])
    reg["ipotesi_confermata"] = reg["corr_media_inflazione_alta"] > reg["corr_media_inflazione_bassa"]

    # ---------- walk-forward ----------
    wf = []
    rng_seed = 0
    for year in (2001, 2006, 2011, 2016, 2021):
        dec = pd.Timestamp(f"{year}-01-31")
        t0 = IDX.get_loc(dec)
        for L in (5, 10, 20, 30):
            if t0 - 12 * L < 0:
                wf.append(dict(decisione=year, finestra_anni=L, calcolabile=False)); continue
            sl = slice(t0 - 12 * L, t0)
            mets = {}
            for k in ports:
                r = R[k][sl]
                dd = max_dd(np.cumprod(1 + r))
                c = float(np.prod(1 + r) ** (12 / len(r)) - 1)
                p = boot_dd_prob(r, .15, n=1000, seed=rng_seed)[0] if dd <= .15 else 1.0
                mets[k] = dict(cagr=c, dd=dd, p=p)
            k, ncomp = choose(mets, .15, .10)
            ev = slice(t0, min(t0 + 60, len(IDX)))
            rec = dict(decisione=year, finestra_anni=L, calcolabile=True, compatibili=ncomp)
            if k is None:
                rec.update(scelta=None)
            else:
                r = R[k][ev]
                rec.update(scelta=label(ports[k]), cagr_finestra=mets[k]["cagr"], dd_finestra=mets[k]["dd"],
                           cagr_dopo=float(np.prod(1 + r) ** (12 / len(r)) - 1), dd_dopo=max_dd(np.cumprod(1 + r)),
                           rispettato_15=bool(max_dd(np.cumprod(1 + r)) <= .15), mesi_dopo=len(r))
            r6040 = run(df, dict(AZ=.6, BUND=.4)).ret.values[ev]
            rH = R[k15][ev]
            rec.update(cagr_dopo_60_40=float(np.prod(1 + r6040) ** (12 / len(r6040)) - 1), dd_dopo_60_40=max_dd(np.cumprod(1 + r6040)),
                       cagr_dopo_scelto_col_senno_di_poi=float(np.prod(1 + rH) ** (12 / len(rH)) - 1),
                       dd_dopo_scelto_col_senno_di_poi=max_dd(np.cumprod(1 + rH)))
            wf.append(rec)
            print(year, L, rec.get("scelta"), "dopo: cagr %.1f%% dd %.1f%%" % (rec.get("cagr_dopo", np.nan) * 100, rec.get("dd_dopo", np.nan) * 100) if rec.get("scelta") else "")

    res = dict(configurazioni=len(ports), scelta_15=dict(etichetta=label(ports[k15]), **full[k15], n_compatibili=n15),
               rigorosa_12=dict(etichetta=label(ports[k12]), **full[k12], n_compatibili=n12) if k12 else None,
               limite_10=dict(etichetta=label(ports[k10]), **full[k10], n_compatibili=n10) if k10 else None,
               portafogli=crisi_port, crisi_per_attivita=asset_crisi, ruoli=ruoli, regime_correlazione=reg, walk_forward=wf)
    (OUT / f"{TAG}_ruoli_risultati.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
