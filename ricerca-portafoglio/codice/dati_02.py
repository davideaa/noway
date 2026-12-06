"""Dataset for Protocol 02: mensile.parquet + INNOV (French HiTec, EUR) + spliced Italian inflation. -> dati/processed/mensile_02.parquet"""
import json, sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from dati import RAW, PROC, fred, month_end, usd_per_eur, hicp_it


def hitec():
    rows, on = [], False
    for line in open(RAW / "fr/10_Industry_Portfolios.csv", encoding="latin-1"):
        if "Average Value Weighted Returns -- Monthly" in line:
            on = True; continue
        if on:
            p = [x.strip() for x in line.split(",")]
            if len(p) == 11 and len(p[0]) == 6 and p[0].isdigit():
                rows.append((pd.Timestamp(p[0][:4] + "-" + p[0][4:] + "-01"), float(p[5])))
            elif rows:
                break
    s = pd.Series(dict(rows)) / 100
    s.index = month_end(s.index)
    return s


def main():
    df = pd.read_parquet(PROC / "mensile.parquet")
    fx = usd_per_eur(); fxr = fx.shift(1) / fx
    df["INNOV"] = ((1 + hitec()) * fxr - 1).reindex(df.index)
    cpi = fred("ITACPIALLMINMEI"); cpi.index = month_end(cpi.index)
    h = hicp_it()
    j = json.load(open(RAW / "eurostat_hicp_minr_it.json"))   # new ECOICOP v2 dataset, same base 2015=100, carries 2026
    t = j["dimension"]["time"]["category"]["index"]
    new = pd.Series({k: j["value"][str(v)] for k, v in t.items() if str(v) in j["value"]}, dtype=float)
    new.index = month_end(pd.to_datetime(new.index))
    h = pd.concat([h, new.loc[new.index > h.index[-1]]]).sort_index()
    infl = pd.concat([cpi.pct_change().loc[:"1996-01-31"], h.pct_change().loc["1996-02-29":]])
    df["INFL"] = infl.reindex(df.index)
    df = df.loc[:"2026-09-30"].dropna(subset=["INNOV"])
    df["INNOV_idx"] = (1 + df.INNOV).cumprod()
    df.to_parquet(PROC / "mensile_02.parquet")
    print(df.index[0].date(), df.index[-1].date(), len(df), "INFL mancanti", int(df.INFL.isna().sum()),
          "INNOV cagr %.2f%% vol %.1f%%" % (((1 + df.INNOV).prod() ** (12 / len(df)) - 1) * 100, df.INNOV.std() * 12 ** .5 * 100))


if __name__ == "__main__":
    main()
