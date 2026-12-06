"""Protocol 01: grid of portfolios x rules, in-sample selection, one-shot out-of-sample check.
Run: python3 codice/esperimento_01.py  -> esperimenti/E01_*.csv/json
"""
import itertools, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from simula import run, max_dd, cagr, boot_dd_prob, recovery_months

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "esperimenti"; OUT.mkdir(exist_ok=True)
df = pd.read_parquet(ROOT / "dati/processed/mensile.parquet")
IS = df.loc[:"2023-11-30"]
OOS_START = "2023-12-31"


ESTESO = "--oro-esteso" in sys.argv
ORO_GRID = [0, .05, .10, .15, .20, .25, .30] if ESTESO else [0, .05, .10, .15]
TAG = "E01b" if ESTESO else "E01"


def grid():
    ports = []
    for az, oro in itertools.product([0, .1, .2, .3, .4, .5, .6], ORO_GRID):
        if az + oro > 1 + 1e-9:
            continue
        rest = round(1 - az - oro, 4)
        ports.append(dict(AZ=az, ORO=oro, LIQ=rest))
        for share, kind in itertools.product([.5, 1.0], ["BUND", "BTP", "MIX"]):
            b = rest * share
            p = dict(AZ=az, ORO=oro, LIQ=round(rest - b, 4))
            if kind == "MIX":
                p["BUND"] = b / 2; p["BTP"] = b / 2
            else:
                p[kind] = b
            ports.append(p)
    return ports


def name(p):
    s = f"AZ{int(round(p.get('AZ',0)*100))} ORO{int(round(p.get('ORO',0)*100))}"
    for k in ("BUND", "BTP", "LIQ"):
        if p.get(k, 0) > 1e-9:
            s += f" {k}{int(round(p[k]*100))}"
    return s


def metrics(o, d):
    m = len(o)
    r = o.ret.values
    rf = d.LIQ.values
    ex = r - rf
    p10, dd95 = boot_dd_prob(r, 0.10)
    p5, _ = boot_dd_prob(r, 0.05)
    infl = d.INFL.dropna()
    return dict(
        cagr_netto=cagr(o.NET.iloc[-1], m), cagr_lordo_tasse_latenti=cagr(o.V.iloc[-1], m),
        vol=float(r.std(ddof=1) * np.sqrt(12)), max_dd=max_dd(o.V.values),
        sharpe=float(ex.mean() / ex.std(ddof=1) * np.sqrt(12)) if ex.std() > 0 else 0.0,
        p_dd10_10anni=p10, p_dd5_10anni=p5, dd95_10anni=dd95,
        mesi_recupero=recovery_months(o.V.values), rotazione_annua=float(o.turnover.sum() / m * 12),
        tasse_pagate=float(o.tasse.sum()),
        cagr_reale_dal_1996=float(((1 + o.ret.loc[infl.index]).prod() / (1 + infl).prod()) ** (12 / len(infl)) - 1),
    )


def main():
    ports = grid()
    rows = []
    for rule in [None, "R1", "R2", "R3"]:
        for p in ports:
            o = run(IS, p, rule=rule)
            m = metrics(o, IS)
            sub = {}
            for a, b in (("1991", "2001"), ("2002", "2012"), ("2013", "2023")):
                oo = o.loc[a:b]
                sub[f"cagr_{a}_{b}"] = float((oo.V.iloc[-1] / (oo.V.iloc[0] / (1 + oo.ret.iloc[0]))) ** (12 / len(oo)) - 1)
            rows.append(dict(regola=rule or "statico", portafoglio=name(p), **{k: p.get(k, 0.0) for k in ("AZ", "ORO", "BUND", "BTP", "LIQ")}, **m, **sub))
    R = pd.DataFrame(rows)
    R["compatibile"] = (R.max_dd <= 0.10) & (R.p_dd10_10anni <= 0.10)
    R["rigorosa"] = (R.max_dd <= 0.08) & (R.p_dd10_10anni <= 0.05)
    R.to_csv(OUT / f"{TAG}_griglia.csv", index=False, float_format="%.5f")

    def plateau_ok(row, sub):
        same = sub[(sub.regola == row.regola)]
        def comp(az, oro):
            # same bond mix shape: same BUND/BTP split ratio of the remainder and same bond share
            rest0 = 1 - row.AZ - row.ORO
            rest1 = 1 - az - oro
            if rest1 < -1e-9:
                return None
            f = rest1 / rest0 if rest0 > 0 else 0
            c = same[np.isclose(same.AZ, az) & np.isclose(same.ORO, oro) &
                     np.isclose(same.BUND, row.BUND * f) & np.isclose(same.BTP, row.BTP * f)]
            return None if c.empty else bool(c.compatibile.iloc[0])
        nb = [comp(row.AZ + d, row.ORO) for d in (-.1, .1)] + [comp(row.AZ, row.ORO + d) for d in (-.05, .05)]
        return sum(x is True for x in nb)

    scelte = {}
    for rule, sub in R.groupby("regola"):
        c = sub[sub.compatibile].sort_values("cagr_netto", ascending=False)
        pick = None
        for _, row in c.iterrows():
            if plateau_ok(row, R) >= 2:
                pick = row; break
        cr = sub[sub.rigorosa].sort_values("cagr_netto", ascending=False)
        pick_r = None
        for _, row in cr.iterrows():
            if plateau_ok(row, R) >= 2:
                pick_r = row; break
        scelte[rule] = dict(compatibile=None if pick is None else pick.to_dict(),
                            rigorosa=None if pick_r is None else pick_r.to_dict(),
                            n_compatibili=int(sub.compatibile.sum()), n_rigorose=int(sub.rigorosa.sum()))

    # rule adoption test
    base = scelte["statico"]["compatibile"]
    adozione = {}
    for rule in ("R1", "R2", "R3"):
        s = scelte[rule]["compatibile"]
        if s is None or base is None:
            adozione[rule] = dict(adottata=False, motivo="nessun portafoglio compatibile"); continue
        diff = s["cagr_netto"] - base["cagr_netto"]
        subs = [s[f"cagr_{a}_{b}"] - base[f"cagr_{a}_{b}"] for a, b in (("1991", "2001"), ("2002", "2012"), ("2013", "2023"))]
        adozione[rule] = dict(vantaggio_annuo=diff, vantaggi_sottoperiodi=subs,
                              adottata=bool(diff >= 0.005 and sum(x > 0 for x in subs) >= 2))

    # benchmarks in-sample
    bench = {}
    for nm, p, rb in (("liquidita_100", dict(LIQ=1.0), True), ("60_40", dict(AZ=.6, BUND=.4), True),
                      ("buy_and_hold_scelto", None, False)):
        if p is None:
            if base is None:
                continue
            p = {k: base[k] for k in ("AZ", "ORO", "BUND", "BTP", "LIQ")}
        o = run(IS, p, rebalance=rb)
        bench[nm] = dict(portafoglio=name(p), **metrics(o, IS))

    # out-of-sample, once, on the chosen portfolios (warm-up uses full history for rule signals)
    oos = {}
    for rule in scelte:
        for kind in ("compatibile", "rigorosa"):
            s = scelte[rule][kind]
            if s is None:
                continue
            p = {k: s[k] for k in ("AZ", "ORO", "BUND", "BTP", "LIQ")}
            o = run(df.loc["2022-12-31":], p, rule=None if rule == "statico" else rule).loc[OOS_START:]
            v = o.V / (o.V.iloc[0] / (1 + o.ret.iloc[0]))
            d = df.loc[OOS_START:]
            oos[f"{rule}|{kind}"] = dict(portafoglio=s["portafoglio"], mesi=len(o), rend_totale=float(v.iloc[-1] - 1),
                                        cagr=cagr(v.iloc[-1], len(o)), max_dd=max_dd(v.values),
                                        liquidita_totale=float((1 + d.LIQ).prod() - 1),
                                        inflazione_totale=float((1 + d.INFL.dropna()).prod() - 1),
                                        rispetta_10=bool(max_dd(v.values) <= 0.10))
    # frontier: best compatible-like return for each drawdown cap (static)
    st = R[R.regola == "statico"]
    frontiera = []
    for cap in (0.05, 0.08, 0.10, 0.12, 0.15, 0.20, 0.25, 0.30):
        c = st[(st.max_dd <= cap)].sort_values("cagr_netto", ascending=False)
        if len(c):
            b = c.iloc[0]
            frontiera.append(dict(limite_dd=cap, portafoglio=b.portafoglio, cagr_netto=b.cagr_netto, max_dd=b.max_dd,
                                  p_dd10_10anni=b.p_dd10_10anni))
    res = dict(tentativi=len(R), scelte=scelte, adozione_regole=adozione, benchmark=bench, fuori_campione=oos,
               frontiera=frontiera)
    (OUT / f"{TAG}_risultati.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(dict(tentativi=len(R), n={k: (v["n_compatibili"], v["n_rigorose"]) for k, v in scelte.items()},
                          scelte={k: (v["compatibile"] or {}).get("portafoglio") for k, v in scelte.items()},
                          scelte_rig={k: (v["rigorosa"] or {}).get("portafoglio") for k, v in scelte.items()},
                          adozione=adozione), indent=1, default=float))


if __name__ == "__main__":
    main()
