# -*- coding: utf-8 -*-
"""A09: Santa Claus rally, turn of the month, pre-FOMC drift, post-publication, placebo-tested."""
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from eventstudies import core  # noqa: E402

D, OUT = os.path.join(ROOT, "data"), os.path.join(ROOT, "results")
os.makedirs(OUT, exist_ok=True)
SEED, DRAWS, GATE = 42, 10000, 0.05 / 3


def load(f):
    s = pd.read_csv(os.path.join(D, f), index_col=0, parse_dates=True)["close"].sort_index().dropna()
    return s[~s.index.duplicated()]


def santa_windows(px):
    """(start_pos, end_pos) = first of the last 5 December sessions -> 2nd January session."""
    idx = px.index; out = {}
    for y in sorted(set(idx.year)):
        dec = np.where((idx.year == y) & (idx.month == 12))[0]
        jan = np.where((idx.year == y + 1) & (idx.month == 1))[0]
        if len(dec) >= 5 and len(jan) >= 2:
            out[y] = (dec[-5], jan[1])
    return out


def tom_windows(px):
    """last session of month m -> 3rd session of month m+1, keyed by month m."""
    idx = px.index; per = idx.to_period("M"); out = {}
    ups = np.unique(per)
    for i in range(len(ups) - 1):
        cur = np.where(per == ups[i])[0]; nxt = np.where(per == ups[i + 1])[0]
        if len(cur) and len(nxt) >= 3:
            out[str(ups[i])] = (cur[-1], nxt[2])
    return out


def win_ret(P, a, b):
    return P[b] / P[a - 1] - 1


def test(px, windows, keys, length, label):
    P = px.to_numpy(float)
    r = pd.Series({k: win_ret(P, *windows[k]) for k in keys if windows[k][0] >= 1})
    plc = core.placebo_window_means(px, len(r), (1, length), DRAWS, SEED)
    p = core.placebo_pvalue(r.mean(), plc, "greater")
    h = len(r) // 2
    plc_mean = plc.mean()
    return dict(label=label, n=len(r), first=str(r.index[0]), last=str(r.index[-1]), mean=float(r.mean()), placebo_mean=float(plc_mean),
                placebo_sd=float(plc.std()), excess=float(r.mean() - plc_mean), p=float(p), hit=float((r > 0).mean()),
                excess_h1=float(r.iloc[:h].mean() - plc_mean), excess_h2=float(r.iloc[h:].mean() - plc_mean)), r


def main():
    spx = load("GSPC_daily_close.csv"); S = {}
    sw = santa_windows(spx); tw = tom_windows(spx)
    fomc = pd.to_datetime(pd.read_csv(os.path.join(D, "fed_days_long.csv"))["Date"], format="%d-%m-%Y")
    pos = core.align_dates(fomc, spx.index)
    fw = {str(d.date()): (int(p), int(p)) for d, p in zip(fomc, pos) if p > 0 and spx.index[p] == d}
    specs = {
        "A09-1": (sw, [y for y in sw if 1972 <= y <= 2025], 7, "Santa Claus rally, Dec 1972 - Jan 2026"),
        "A09-2": (tw, [k for k in tw if "1987-12" <= k <= "2026-07"], 4, "Turn of the month, 1988-01 - 2026-08"),
        "A09-3": (fw, [k for k in fw if "2012-01-01" <= k <= "2023-12-31"], 1, "Pre-FOMC day, 2012-2023"),
    }
    series = {}
    for tid, (w, keys, L, lab) in specs.items():
        res, r = test(spx, w, keys, L, lab)
        res["passed"] = bool(res["p"] < GATE and res["excess_h1"] > 0 and res["excess_h2"] > 0)
        S[tid] = res; series[tid] = r
    # reported
    rep = {}
    for key, (w, keys, L, lab) in {
        "santa_pre": (sw, [y for y in sw if y <= 1971], 7, "Santa, 1927-1971 (pre-publication)"),
        "tom_pre": (tw, [k for k in tw if k <= "1987-11"], 4, "Turn of month, 1928-1987 (pre-publication)"),
        "fomc_insample": (fw, [k for k in fw if "1994-01-01" <= k <= "2011-12-31"], 1, "FOMC day 1994-2011 (Lucca-Moench sample)"),
        "santa_since_2000": (sw, [y for y in sw if 2000 <= y <= 2025], 7, "Santa, 2000-2025"),
    }.items():
        rep[key], _ = test(spx, w, keys, L, lab)
    for f, name in (("FTSE_daily_close.csv", "FTSE 100"), ("990100_USD_STRD_daily_close.csv", "MSCI World")):
        px = load(f); w = santa_windows(px)
        rep["santa_" + name], _ = test(px, w, [y for y in w if 1972 <= y <= 2025], 7, f"Santa, {name}")
    S["reported"] = rep
    # Santa daily path (average cumulative return, day -10 .. +10 around the window start)
    P = spx.to_numpy(float); rows = []
    for y in [y for y in sw if 1972 <= y <= 2025]:
        a, _ = sw[y]
        if a - 11 >= 0 and a + 12 < len(P):
            rows.append(P[a - 11:a + 12] / P[a - 1] - 1)
    path = pd.DataFrame(rows, columns=range(-11, 12)).mean()
    path.to_csv(os.path.join(OUT, "santa_path.csv"), header=["cum"])
    for tid, r in series.items():
        r.to_csv(os.path.join(OUT, f"{tid}_events.csv"), header=["ret"])
    # placebo distribution for the Santa figure
    plc = core.placebo_window_means(spx, S["A09-1"]["n"], (1, 7), DRAWS, SEED)
    np.save(os.path.join(OUT, "santa_placebo.npy"), plc)
    json.dump(S, open(os.path.join(OUT, "summary.json"), "w"), indent=2)
    print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main()
