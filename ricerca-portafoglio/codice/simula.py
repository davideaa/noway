"""Portfolio simulator for Protocol 01: monthly, EUR, with TER, trading costs, stamp duty and Italian taxes.

Rules are those written in fasi/PROTOCOLLO_01_allocazione.md (committed before any run).
"""
import numpy as np
import pandas as pd

ALL_ASSETS = ["AZ", "BUND", "BTP", "LIQ", "ORO", "INNOV", "ILB"]
ASSETS = ALL_ASSETS[:5]
TER = dict(AZ=0.0020, BUND=0.0015, BTP=0.0015, LIQ=0.0010, ORO=0.0015, INNOV=0.0035, ILB=0.0012)
TAX = dict(AZ=0.26, BUND=0.125, BTP=0.125, LIQ=0.125, ORO=0.26, INNOV=0.26, ILB=0.125)
TRADE = 0.0010
BOLLO = 0.0020


def run(df, w, rule=None, rebalance=True, costs=True, taxes=True):
    """Simulate one portfolio. w: dict target weights. rule: None|'R1'|'R2'|'R3'.
    Signals use data up to month t-1 end; returns of month t then apply.
    Returns DataFrame with value V (mark-to-market), net liquidation value, monthly return, turnover."""
    ASSETS = [a for a in ALL_ASSETS if a in df.columns]
    assert all(a in ASSETS for a in w), w
    r = df[ASSETS].values
    n, k = r.shape
    tgt0 = np.array([w.get(a, 0.0) for a in ASSETS])
    assert abs(tgt0.sum() - 1) < 1e-9, w
    iaz, iliq, ioro = ASSETS.index("AZ"), ASSETS.index("LIQ"), ASSETS.index("ORO")
    ter = np.array([TER[a] for a in ASSETS]) / 12 if costs else np.zeros(k)
    tax = np.array([TAX[a] for a in ASSETS]) if taxes else np.zeros(k)
    azi, oroi = df.AZ_idx.values, df.ORO_idx.values
    months = df.index.month

    def target(t, dd, brake):
        x = tgt0.copy()
        if rule == "R1" and t >= 10:
            for i, lvl in ((iaz, azi), (ioro, oroi)):
                if lvl[t - 1] < lvl[t - 10:t].mean():
                    x[iliq] += x[i]; x[i] = 0.0
        elif rule == "R2" and brake:
            x[iliq] += x[iaz] / 2; x[iaz] /= 2
        elif rule == "R3" and t >= 12:
            vol = r[t - 12:t, iaz].std(ddof=1) * np.sqrt(12)
            s = min(1.0, 0.15 / vol) if vol > 0 else 1.0
            x[iliq] += x[iaz] * (1 - s); x[iaz] *= s
        return x

    h = tgt0.copy()                      # holdings value, start = 1
    basis = h.copy()
    prev_tgt, peak, brake = None, 1.0, False
    V, NET, RET, TURN, TAXP = [], [], [], [], []
    for t in range(n):
        v0 = h.sum()
        dd = 1 - v0 / peak
        if rule == "R2":
            brake = True if dd > 0.05 else (False if dd < 0.025 else brake)
        tg = target(t, dd, brake)
        trade_now = t == 0 or (rebalance and months[t] == 1) or \
            (rule is not None and prev_tgt is not None and not np.allclose(tg, prev_tgt))
        turn = taxpaid = 0.0
        if trade_now and t > 0:
            d = tg * v0 - h
            sells = np.clip(-d, 0, None)
            with np.errstate(invalid="ignore", divide="ignore"):
                frac = np.where(h > 0, sells / h, 0.0)
            gain = sells - basis * frac
            taxpaid = float((tax * np.clip(gain, 0, None)).sum())
            basis = basis * (1 - frac) + np.clip(d, 0, None)
            h = h + d
            tc = (TRADE * np.abs(d).sum() if costs else 0.0) + taxpaid
            scale = (v0 - tc) / v0
            h, basis = h * scale, basis * scale
            turn = float(np.abs(d).sum() / 2 / v0)
        prev_tgt = tg
        h = h * (1 + r[t]) * (1 - ter)
        if costs:
            h = h * (1 - BOLLO / 12)
        v1 = h.sum()
        peak = max(peak, v1)
        latent = float((tax * np.clip(h - basis, 0, None)).sum())
        V.append(v1); NET.append(v1 - latent); TURN.append(turn); TAXP.append(taxpaid)
        RET.append(v1 / (v0 if t else 1.0) - 1)
    out = pd.DataFrame(dict(V=V, NET=NET, ret=RET, turnover=TURN, tasse=TAXP), index=df.index)
    return out


def max_dd(v):
    v = np.asarray(v, float)
    v = np.concatenate([[1.0], v])
    peak = np.maximum.accumulate(v)
    return float((1 - v / peak).max())


def cagr(v, months, start=1.0):
    return float((v / start) ** (12 / months) - 1)


def boot_dd_prob(ret, limit=0.10, horizon=120, block=12, n=5000, seed=0):
    """Circular block bootstrap of monthly returns: P(max drawdown > limit within horizon months)."""
    r = np.asarray(ret, float)
    m = len(r)
    rng = np.random.default_rng(seed)
    nb = int(np.ceil(horizon / block))
    starts = rng.integers(0, m, size=(n, nb))
    idx = (starts[:, :, None] + np.arange(block)[None, None, :]) % m
    paths = r[idx.reshape(n, -1)[:, :horizon]]
    v = np.cumprod(1 + paths, axis=1)
    v = np.concatenate([np.ones((n, 1)), v], axis=1)
    dd = 1 - v / np.maximum.accumulate(v, axis=1)
    mdd = dd.max(axis=1)
    return float((mdd > limit).mean()), float(np.percentile(mdd, 95))


def recovery_months(v):
    """Longest time (months) spent below a previous peak."""
    v = np.concatenate([[1.0], np.asarray(v, float)])
    peak, longest, cur = v[0], 0, 0
    for x in v[1:]:
        if x >= peak:
            peak, cur = x, 0
        else:
            cur += 1; longest = max(longest, cur)
    return longest
