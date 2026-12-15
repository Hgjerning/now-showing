# -*- coding: utf-8 -*-
"""A10 revisited (PREREGISTRATION_A10_R_2026-10-08.md + Clarification 1).
A10-3: year-by-year AR(1) null, 500 paths. A10-4: Reality Check with costs, T-bill cash, excess-return Sharpe."""
import json
import os
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "_shared", "lib10"))
from rules import all_rules  # noqa: E402
from stats import stationary_idx  # noqa: E402

D = os.path.join(ROOT, "data"); OUT = os.path.join(ROOT, "results_a10r"); os.makedirs(OUT, exist_ok=True)
IS = ("1929-01", "1986-12")
OBS_MAX = 0.9417137293527047          # A10-1 best IS Sharpe difference (summary.json)


def load_px():
    px = pd.read_csv(os.path.join(D, "GSPC_daily_close.csv"), index_col=0, parse_dates=True)["close"].sort_index()
    px = px[~px.index.duplicated()]
    return px.loc[:"1986-12-31"]


def is_sharpe_diffs(px, rf_d=None, cost=0.0):
    """Monthly Sharpe (annualised) of every rule minus buy-and-hold, IS window. Optionally T-bill cash, costs, excess returns."""
    r = px.pct_change()
    Rl, _ = all_rules(px)
    pos = Rl.astype(float).shift(1)
    daily = pos.mul(r, axis=0)
    if rf_d is not None:
        daily = daily.add((1 - pos).mul(rf_d, axis=0))
    if cost:
        daily = daily - cost * pos.diff().abs()
    daily["BUY&HOLD"] = r
    per = daily.index.to_period("M")
    M = (1 + daily.fillna(0)).groupby(per).prod() - 1
    M = M.loc[IS[0]:IS[1]]
    if rf_d is not None:
        rfm = (1 + rf_d.fillna(0)).groupby(rf_d.index.to_period("M")).prod() - 1
        M = M.sub(rfm.reindex(M.index), axis=0)
    sr = M.mean() / M.std() * np.sqrt(12)
    rules = [c for c in M.columns if c != "BUY&HOLD"]
    return M, sr[rules] - sr["BUY&HOLD"], rules


def sim_path(px, rng, const_phi=False):
    r = px.pct_change().dropna()
    yrs = r.index.year
    out = np.empty(len(r)); prev = 0.0
    if const_phi:
        x, y = r.values[:-1], r.values[1:]
        b, a = np.polyfit(x, y, 1); res = y - (a + b * x)
        params = {yy: (a, b, res) for yy in np.unique(yrs)}
    else:
        params = {}
        for yy in np.unique(yrs):
            v = r.values[yrs == yy]; x, y = v[:-1], v[1:]
            b, a = np.polyfit(x, y, 1); params[yy] = (a, b, y - (a + b * x))
    i = 0
    for yy in np.unique(yrs):
        a, b, res = params[yy]; n = int((yrs == yy).sum()); e = rng.choice(res, n, replace=True)
        for k in range(n):
            prev = a + b * prev + e[k]; out[i] = prev; i += 1
    p = np.concatenate([[px.iloc[0]], px.iloc[0] * np.cumprod(1 + out)])
    return pd.Series(p, index=px.index), {int(k): float(v[1]) for k, v in params.items()}


def a10_3(npaths=500, const_phi=False, tag="main"):
    px = load_px(); rng = np.random.default_rng(42)
    mx, best_names, rsi_best, rsi60 = [], [], [], []
    phis = None; t0 = time.time()
    for k in range(npaths):
        sp, ph = sim_path(px, rng, const_phi)
        phis = phis or ph
        _, d, _ = is_sharpe_diffs(sp)
        mx.append(float(d.max())); bn = d.idxmax(); best_names.append(bn)
        rsi_best.append("RSI2" in bn); rsi60.append(float(d.get("RSI2>60", np.nan)))
        if k % 25 == 0:
            print(tag, k, round(mx[-1], 3), bn, round(time.time() - t0), flush=True)
    mx = np.array(mx)
    res = {"paths": npaths, "obs_max": OBS_MAX, "p": float((1 + np.sum(mx >= OBS_MAX)) / (npaths + 1)),
           "sim_max_mean": float(mx.mean()), "sim_max_p50": float(np.median(mx)), "sim_max_p95": float(np.quantile(mx, 0.95)),
           "sim_max_p975": float(np.quantile(mx, 0.975)), "share_best_is_rsi2": float(np.mean(rsi_best)),
           "rsi2_60_diff_mean": float(np.nanmean(rsi60)), "rsi2_60_diff_p95": float(np.nanquantile(rsi60, 0.95)),
           "phi_by_year": phis}
    pd.DataFrame({"max_diff": mx, "best_rule": best_names, "rsi2_60_diff": rsi60}).to_csv(os.path.join(OUT, f"a10_3_paths_{tag}.csv"), index=False)
    return res


def load_rf(px):
    f = os.path.join(D, "F-F_Research_Data_Factors.CSV")
    if not os.path.exists(f):   # 23 Oct 2026: the local Ken French copy named in Clarification 1 (sha256 966aa3fd...)
        f = os.path.join(ROOT, "..", "..", "T02_Cycles_Bubbles_Crashes", "Case1_Manias_steadystate_Crashes", "data", "F-F_Research_Data_Factors.CSV")
    lines = open(f).read().splitlines()
    rows = [l.split(",") for l in lines if len(l.split(",")) == 5 and l.split(",")[0].strip().isdigit() and len(l.split(",")[0].strip()) == 6]
    rf = pd.Series({pd.Period(f"{x[0].strip()[:4]}-{x[0].strip()[4:]}", "M"): float(x[4]) / 100 for x in rows})
    idx = px.index; per = idx.to_period("M")
    nd = pd.Series(1, index=idx).groupby(per).transform("sum")
    return pd.Series(rf.reindex(per).values / nd.values, index=idx)


def reality_check(M, rules):
    d = None
    Mi = M
    sr = Mi.mean() / Mi.std() * np.sqrt(12); dd = sr[rules] - sr["BUY&HOLD"]
    X = Mi[rules + ["BUY&HOLD"]].to_numpy(); n = len(X); rng = np.random.default_rng(42)
    obs = np.sqrt(n) * dd.to_numpy(); V = obs.max(); Vb = np.empty(2000)
    for b in range(2000):
        i = stationary_idx(n, 6, rng); Y = X[i]; srb = Y.mean(0) / Y.std(0, ddof=1) * np.sqrt(12)
        Vb[b] = np.max(np.sqrt(n) * (srb[:-1] - srb[-1]) - obs)
    return {"p": float((1 + np.sum(Vb >= V)) / 2001), "best_rule": dd.idxmax(), "best_diff": float(dd.max()),
            "best_sharpe": float(sr[dd.idxmax()]), "bh_sharpe": float(sr["BUY&HOLD"]), "share_beat_bh": float((dd > 0).mean())}


def a10_4():
    px = load_px(); rf = load_rf(px); out = {}
    Rl, _ = all_rules(px); pos = Rl.astype(float).shift(1)
    turn = pos.loc["1929":"1986"].diff().abs().groupby(pos.loc["1929":"1986"].index.year).sum().mean()
    for c in [0.0, 0.0010, 0.0025, 0.0050]:
        M, d, rules = is_sharpe_diffs(px, rf_d=rf, cost=c)
        out[f"{int(round(c * 1e4))}bp"] = reality_check(M, rules)
        print("A10-4", c, out[f"{int(round(c * 1e4))}bp"], flush=True)
    top10 = pd.read_csv(os.path.join(ROOT, "results", "rules_is_oos.csv"), index_col=0).diff_is.sort_values(ascending=False).index[:10] \
        if os.path.exists(os.path.join(ROOT, "results", "rules_is_oos.csv")) else []
    out["turnover_per_year_top10"] = {k: float(turn[k]) for k in top10 if k in turn}
    # break-even cost for the A10-1 best rule (IS Sharpe difference = 0)
    best = "MA50>MA200 AND RSI2>60"; lo, hi = 0.0, 0.01
    for _ in range(20):
        mid = (lo + hi) / 2; _, d, _ = is_sharpe_diffs(px, rf_d=rf, cost=mid)
        lo, hi = (mid, hi) if d[best] > 0 else (lo, mid)
    out["breakeven_cost_best_rule_bp"] = float(lo * 1e4)
    out["primary"] = {**out["10bp"], "gate": 0.025, "passed": bool(out["10bp"]["p"] < 0.025)}
    return out


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "a10_4":
        R = a10_4()
    elif which == "a10_3":
        R = a10_3(int(sys.argv[2]) if len(sys.argv) > 2 else 500)
    elif which == "a10_3_const":
        R = a10_3(int(sys.argv[2]) if len(sys.argv) > 2 else 500, const_phi=True, tag="constphi")
    json.dump(R, open(os.path.join(OUT, f"summary_{which}.json"), "w"), indent=2, default=float)
    print(json.dumps({k: v for k, v in R.items() if k != "phi_by_year"}, indent=1, default=float))
