# -*- coding: utf-8 -*-
"""Season 2 multi-universe loader: US (S&P 500, Sharadar), UK, EU, SCANDI (Yahoo cache, quarterly
Wikipedia membership), USS (US small cap, Sharadar, monthly ranks 1001-3000).

clean_yahoo(), rule v2, fixed 2026-10-01 after the first runs exposed Yahoo data errors (pence/pound
switches, broken dividend adjustment, e.g. TELIA1.HE x17,000, holiday rows where one exchange
traded):
  1. drop dates on which fewer than 50% of the usual number of stocks have a price (holidays);
  2. carry a price over interior gaps of up to 5 trading days;
  3. a daily move beyond +50% / -33% (|log| > log 1.5) is set to zero (level carried) -- since 2026-10-19 (rule v3) ONLY
     if it is a data error: it reverses within 5 trading days, or it is beyond a factor of 20 (unit switch); real
     crashes and jumps that stay are kept (P10_CLEAN=v2 restores the old rule);
  4. a stock with more than 3 such errors is removed from the panel (chronically broken series); a stock is never
     removed for falling (v2 removed collapsed stocks such as Cineworld, Home Retail, intu: a survivorship bias);
  5. prices are rebuilt from the cleaned returns.
Sharadar panels (US, USS) are not cleaned.
"""
import os

import numpy as np
import pandas as pd

SD = os.environ.get("P10_DATA", "/home/claude/p10/shared_data"); PIT = os.path.join(SD, "pit")
# 2026-12-02: P10_PIT_OVERLAY = a folder whose {code}_pit_*.parquet files are used INSTEAD of pit's, when present
# (the EODHD rebuild pit_eodhd_2026-12-02 for the private vendor rerun). Membership files always come from pit.
PIT_OVERLAY = os.environ.get("P10_PIT_OVERLAY", "")
FILES = {"UK": "UK", "EU": "EU", "SCANDI": "SC", "USS": "USS", "DK": "DK"}
LABEL = {"US": "US large cap (S&P 500)", "UK": "UK (FTSE 350)", "EU": "Europe (11 blue-chip indices)",
         "SCANDI": "Scandinavia (OMXC25, OMXS30, OMXH25)", "USS": "US small cap (ranks 1,001-3,000)", "WD": "World (US + UK + EU pooled)"}


KNOWN_BAD = ["DIA.MC", "ATO.PA", "ZEG.L", "SPM.MI", "VPLAY-B.ST", "TELIA1.HE", "AF.AS"]   # = Factsheets data.py KNOWN_BAD


def clean_yahoo(px):
    """Rule v2 (see module docstring). Returns (clean prices, info dict)."""
    px = px.where(px > 0)
    cov = px.notna().sum(axis=1); local = cov.rolling(21, center=True, min_periods=1).max()
    sparse = cov < 0.5 * local
    px = px.loc[~sparse]
    last = px.apply(lambda s: s.last_valid_index())
    pf = px.ffill(limit=5)
    for c in pf.columns:
        if last[c] is not None:
            pf.loc[pf.index > last[c], c] = np.nan
    L = np.log(pf); r = L.diff()
    big = r.abs() > np.log(1.5)
    if os.environ.get("P10_CLEAN", "v3") == "v2":   # the rule until 19 Oct 2026, kept for reproducing old results
        bad = big
    else:
        # v3 (19 Oct 2026, integrity finding 7, Henrik: "change it"): only data errors are removed. A big move is an error
        # if it reverses within 5 trading days (the price comes back to within a quarter of the jump: spike, wrong print,
        # pence/pound flip that is undone) or if it is beyond a factor of 20 (unit switches such as GBX/GBP x100).
        # Real crashes and jumps that stay are kept, and a stock is never dropped for falling.
        bad = pd.DataFrame(False, index=r.index, columns=r.columns)
        R = r.to_numpy(); B = big.to_numpy(); E = np.zeros_like(B)
        for j in np.where(B.any(axis=0))[0]:
            col = R[:, j]
            for i in np.where(B[:, j])[0]:
                if abs(col[i]) > np.log(20): E[i, j] = True; continue
                cum = 0.0
                for k in range(i, min(i + 6, len(col))):
                    cum += 0.0 if np.isnan(col[k]) else col[k]
                    if k > i and abs(cum) < 0.25 * abs(col[i]):
                        E[i, j] = True; E[k, j] = True; break
        bad = pd.DataFrame(E, index=r.index, columns=r.columns)
    nbad = bad.sum(axis=0)
    drop = list(nbad[nbad > 3 * (2 if os.environ.get("P10_CLEAN", "v3") != "v2" else 1)].index)   # v3 counts both legs of a spike
    if os.environ.get("P10_CLEAN", "v3") != "v2":
        # 19 Oct 2026, found re-running A21: v3 let TELIA1.HE back in (a thin secondary line whose total-return series
        # doubles every April from 0.0001; buy-and-hold grew x17,574). Series known to be bad stay out under v3 too.
        drop += [c for c in KNOWN_BAD if c in px.columns and c not in drop]
    r = r.mask(bad, 0.0).where(L.notna())
    out = {}
    for c in pf.columns:
        f = L[c].first_valid_index()
        if f is None or c in drop:
            continue
        s = r[c].copy(); s.loc[f] = L.at[f, c]
        out[c] = np.exp(s.loc[f:].fillna(0).cumsum().where(L[c].loc[f:].notna())).reindex(pf.index)
    clean = pd.DataFrame(out, index=pf.index)
    return clean, dict(sparse_rows=int(sparse.sum()), jump_days=int(bad.to_numpy().sum()), dropped=drop)


def snapshot_membership(idx, cols, mem):
    """Member from each snapshot date (inclusive) until the next snapshot."""
    mem = mem.copy(); mem["date"] = pd.to_datetime(mem["date"])
    snaps = sorted(mem["date"].unique()); pos = {t: j for j, t in enumerate(cols)}
    M = np.zeros((len(idx), len(cols)), bool)
    for k, d in enumerate(snaps):
        a = idx.searchsorted(d, side="left")
        b = idx.searchsorted(snaps[k + 1], side="left") if k + 1 < len(snaps) else len(idx)
        js = [pos[t] for t in mem.loc[mem["date"] == d, "ticker"] if t in pos]
        M[a:b, js] = True
    return M, float(mem["ticker"].isin(cols).mean())


def sp500_membership(idx, cols):
    e = pd.read_csv(os.path.join(SD, "sharadar_sp500_full_history.csv"), parse_dates=["date"])
    start, end = pd.Timestamp("2010-01-01"), pd.Timestamp("2099-12-31")
    current = set(e.loc[e.action == "current", "ticker"])
    ev = e[e.action.isin(["added", "removed"])].sort_values(["ticker", "date"]); iv = {}
    for t, g in ev.groupby("ticker"):
        opens, cur = [], None
        for r in g.itertuples():
            if r.action == "added":
                cur = r.date
            else:
                opens.append((start if cur is None else cur, r.date)); cur = None
        if cur is not None:
            opens.append((cur, end))
        iv[t] = opens
    for t in current:
        if t not in iv:
            iv[t] = [(start, end)]
        elif not any(b == end for a, b in iv[t]):
            iv[t].append((iv[t][-1][1], end))
    M = np.zeros((len(idx), len(cols)), bool)
    for j, t in enumerate(cols):
        for a, b in iv.get(t, []):
            M[(idx >= a) & (idx <= b), j] = True
    return M


def load_panel(code, end=None):
    """Returns (px DataFrame of adjusted closes, membership bool matrix, info dict) or None."""
    info = dict(code=code, label=LABEL.get(code, code))
    if code == "US":
        px = pd.read_csv(os.path.join(SD, "us_master_universe_prices.csv"), index_col=0, parse_dates=True).sort_index()
        px = px.where(px > 0); M = sp500_membership(px.index, list(px.columns)); info.update(coverage_names=1.0, cleaned_days=0)
    else:
        f = os.path.join(PIT, f"{FILES[code]}_pit_adjclose.parquet")
        if PIT_OVERLAY and os.path.exists(os.path.join(PIT_OVERLAY, os.path.basename(f))):
            f = os.path.join(PIT_OVERLAY, os.path.basename(f)); info["pit_overlay"] = PIT_OVERLAY
        if not os.path.exists(f):
            return None
        # 2026-10-05 (Henrik): total-return-corrected panel by default (missed dividends added back from EODHD;
        # DataCockpit/TOTAL_RETURN_CHECK_2026-10-05.md). P10_TR_FIX=0 gives the old (UK mostly price-only) panel.
        ftr = f.replace("_pit_adjclose.parquet", "_pit_adjclose_tr.parquet")
        if os.environ.get("P10_TR_FIX", "1") != "0" and code in ("UK", "EU", "SCANDI"):
            if os.path.exists(ftr):
                f = ftr; info["total_return_fix"] = True
            else:
                print(f"[{code}] WARNING: {ftr} missing, using the uncorrected panel", flush=True)
        px = pd.read_parquet(f).sort_index(); px.index = pd.to_datetime(px.index).astype("datetime64[ns]")
        px = px.where(px > 0)
        if code == "USS":
            nb = 0
        else:
            px, ci = clean_yahoo(px); nb = ci["jump_days"]; info["dropped_stocks"] = ci["dropped"]; info["sparse_rows"] = ci["sparse_rows"]
        M, cov = snapshot_membership(px.index, list(px.columns), pd.read_csv(os.path.join(PIT, f"members_{FILES[code]}.csv")))
        info.update(coverage_names=cov, cleaned_days=nb)
    if end is not None:
        keep = px.index <= pd.Timestamp(end); px = px.loc[keep]; M = M[keep]
    return px, M, info
