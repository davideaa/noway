"""Build the monthly EUR total-return dataset (index proxies) used by Protocol 01.

Output: dati/processed/mensile.parquet with columns AZ, BUND, BTP, LIQ, ORO (simple monthly returns, EUR)
plus AZ_idx/ORO_idx levels and INFL (monthly Italian HICP inflation). Also dati/quality/qualita.json.
Run: python3 codice/dati.py
"""
import io, json, zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC, QUAL = ROOT / "dati/raw", ROOT / "dati/processed", ROOT / "dati/quality"


def fred(sid):
    s = pd.read_csv(RAW / f"fred_{sid}.csv", index_col=0, parse_dates=True).iloc[:, 0]
    return pd.to_numeric(s, errors="coerce").dropna()


def month_end(idx):
    return idx.to_period("M").to_timestamp("M")


def bond_return(y, maturity=10.0):
    """Constant-maturity par bond: buy at par with coupon y[t-1], reprice after 1 month at y[t]."""
    y = y / 100.0
    c, yt, m = y.shift(1), y, maturity - 1 / 12
    ann = ((1 - (1 + yt) ** -m) / yt).where(yt.abs() > 1e-9, m)   # annuity factor; limit m when yield is exactly 0
    price = c * ann + (1 + yt) ** -m
    return (price - 1 + c / 12).dropna()


def french_dev():
    z = zipfile.ZipFile(RAW / "french_dev3.zip")
    txt = z.read(z.namelist()[0]).decode("latin-1").splitlines()
    rows = []
    for line in txt:
        p = [x.strip() for x in line.split(",")]
        if len(p) == 5 and len(p[0]) == 6 and p[0].isdigit():
            rows.append((pd.Timestamp(p[0][:4] + "-" + p[0][4:] + "-01"), float(p[1]), float(p[4])))
        elif "Annual" in line:
            break
    d = pd.DataFrame(rows, columns=["d", "mkt_rf", "rf"]).set_index("d")
    d.index = month_end(d.index)
    return (d.mkt_rf + d.rf) / 100.0


def usd_per_eur():
    pre = 1.95583 / fred("EXGEUS")                     # monthly average, DEM-based synthetic euro
    pre.index = month_end(pre.index)
    post = fred("DEXUSEU").resample("ME").last()       # end of month from 1999
    return pd.concat([pre.loc[:"1998-12-31"], post.loc["1999-01-31":]])


def gold_usd():
    d = pd.read_excel(RAW / "wb_cmo.xlsx", "Monthly Prices", header=4)
    d = d[[d.columns[0], "Gold"]].dropna()
    d = d[d.iloc[:, 0].astype(str).str.match(r"^\d{4}M\d{2}$")]
    idx = pd.to_datetime(d.iloc[:, 0].str.replace("M", "-") + "-01")
    s = pd.Series(pd.to_numeric(d["Gold"], errors="coerce").values, index=month_end(pd.DatetimeIndex(idx)))
    return s.dropna()


def hicp_it():
    j = json.load(open(RAW / "eurostat_hicp_it.json"))
    tidx = j["dimension"]["time"]["category"]["index"]
    vals = {k: j["value"][str(v)] for k, v in tidx.items() if str(v) in j["value"]}
    s = pd.Series(vals)
    s.index = month_end(pd.to_datetime(s.index))
    return s.sort_index().astype(float)


def main():
    fx = usd_per_eur()
    fxr = fx.shift(1) / fx                             # USD return -> EUR return multiplier
    az = ((1 + french_dev()) * fxr - 1).dropna()
    g = gold_usd()
    oro = ((g / g.shift(1)) * fxr - 1).dropna()
    yde, yit, s3 = fred("IRLTLT01DEM156N"), fred("IRLTLT01ITM156N"), fred("IR3TIB01DEM156N")
    for s in (yde, yit, s3):
        s.index = month_end(s.index)
    bund, btp = bond_return(yde), bond_return(yit)
    liq = (s3.shift(1) / 100 / 12).dropna()            # rate known at start of month
    infl = hicp_it().pct_change()

    df = pd.concat(dict(AZ=az, BUND=bund, BTP=btp, LIQ=liq, ORO=oro), axis=1).loc["1991-04-30":"2026-10-31"]
    df["INFL"] = infl.reindex(df.index)
    df = df.dropna(subset=["AZ", "BUND", "BTP", "LIQ", "ORO"])
    df["AZ_idx"] = (1 + df.AZ).cumprod()
    df["ORO_idx"] = (1 + df.ORO).cumprod()
    PROC.mkdir(parents=True, exist_ok=True); QUAL.mkdir(parents=True, exist_ok=True)
    df.to_parquet(PROC / "mensile.parquet")

    a = df[["AZ", "BUND", "BTP", "LIQ", "ORO"]]
    q = dict(
        inizio=str(df.index[0].date()), fine=str(df.index[-1].date()), mesi=len(df),
        mesi_mancanti=int(len(pd.date_range(df.index[0], df.index[-1], freq="ME")) - len(df)),
        inflazione_mancante=int(df.INFL.isna().sum()),
        rendimento_annuo_composto={c: round(float((1 + a[c]).prod() ** (12 / len(a)) - 1) * 100, 2) for c in a},
        volatilita_annua={c: round(float(a[c].std() * np.sqrt(12)) * 100, 2) for c in a},
        peggior_mese={c: [str(a[c].idxmin().date()), round(float(a[c].min()) * 100, 2)] for c in a},
        miglior_mese={c: [str(a[c].idxmax().date()), round(float(a[c].max()) * 100, 2)] for c in a},
        mesi_oltre_15pct={c: int((a[c].abs() > 0.15).sum()) for c in a},
    )
    (QUAL / "qualita.json").write_text(json.dumps(q, indent=1, ensure_ascii=False))
    print(json.dumps(q, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
