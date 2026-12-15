# -*- coding: utf-8 -*-
"""A10: the 1,000-rule universe (base rules + seeded random AND/OR combinations)."""
import numpy as np
import pandas as pd


def rsi(p, n):
    d = p.diff(); up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def channel(p, n_in, n_out):
    hi = p.rolling(n_in).max().shift(1); lo = p.rolling(n_out).min().shift(1)
    st = pd.Series(np.nan, index=p.index); st[p >= hi] = 1.0; st[p <= lo] = 0.0
    return st.ffill().fillna(0.0).astype(bool)


def base_rules(p):
    R = {}
    ma = {n: p.rolling(n).mean() for n in (2, 5, 10, 20, 50, 100, 150, 200, 250, 300)}
    for n in (10, 20, 50, 100, 150, 200, 250, 300):
        R[f"P>MA{n}"] = p > ma[n]
    for s in (2, 5, 10, 20, 50):
        for l in (20, 50, 100, 150, 200, 250, 300):
            if s < l:
                R[f"MA{s}>MA{l}"] = ma[s] > ma[l]
    for L in (5, 10, 21, 42, 63, 126, 189, 252):
        R[f"MOM{L}>0"] = p > p.shift(L)
    for a in (20, 50, 100, 200):
        for b in (20, 50, 100, 200):
            R[f"CH{a}/{b}"] = channel(p, a, b)
    for n in (2, 5, 14):
        r = rsi(p, n)
        for th in (30, 40, 50, 60):
            R[f"RSI{n}>{th}"] = r > th
    for m in range(1, 13):
        R[f"not_month{m}"] = pd.Series(p.index.month != m, index=p.index)
    return pd.DataFrame(R)


def all_rules(p, total=1000, seed=42):
    B = base_rules(p); names = list(B.columns); rng = np.random.default_rng(seed)
    out = {k: B[k] for k in names}
    while len(out) < total:
        i, j = rng.choice(len(names), 2, replace=False); op = "AND" if rng.random() < 0.5 else "OR"
        k = f"{names[i]} {op} {names[j]}"
        if k in out:
            continue
        out[k] = (B[names[i]] & B[names[j]]) if op == "AND" else (B[names[i]] | B[names[j]])
    return pd.DataFrame(out), len(names)
