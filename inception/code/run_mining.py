# -*- coding: utf-8 -*-
"""A10 Inception: mine 1,000 rules in-sample, correct for the search, then look out of sample."""
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats as st

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "_shared", "lib10")); sys.path.insert(0, "/home/claude/lib10")
from rules import all_rules  # noqa: E402
from stats import paired_sharpe_diff, sharpe, stationary_idx  # noqa: E402

D, OUT = os.path.join(ROOT, "data"), os.path.join(ROOT, "results"); os.makedirs(OUT, exist_ok=True)
IS, OOS = ("1929-01", "1986-12"), ("1987-01", "2026-08")


def main():
    px = pd.read_csv(os.path.join(D, "GSPC_daily_close.csv"), index_col=0, parse_dates=True)["close"].sort_index()
    px = px[~px.index.duplicated()]; r = px.pct_change()
    Rl, n_base = all_rules(px)
    pos = Rl.astype(float).shift(1)                         # signal at close t -> held on t+1
    daily = pos.mul(r, axis=0)
    daily["BUY&HOLD"] = r
    per = daily.index.to_period("M")
    M = (1 + daily.fillna(0)).groupby(per).prod() - 1
    M = M.loc["1929-01":"2026-08"]
    Mi, Mo = M.loc[IS[0]:IS[1]], M.loc[OOS[0]:OOS[1]]
    sr_is = Mi.mean() / Mi.std() * np.sqrt(12); sr_oos = Mo.mean() / Mo.std() * np.sqrt(12)
    rules = [c for c in M.columns if c != "BUY&HOLD"]
    d_is = sr_is[rules] - sr_is["BUY&HOLD"]; d_oos = sr_oos[rules] - sr_oos["BUY&HOLD"]
    best = d_is.idxmax()
    # --- A10-1: White's Reality Check on in-sample Sharpe differences
    X = Mi[rules + ["BUY&HOLD"]].to_numpy(); n = len(X); rng = np.random.default_rng(42)
    obs = np.sqrt(n) * d_is.to_numpy(); V = obs.max(); Vb = np.empty(2000)
    for b in range(2000):
        i = stationary_idx(n, 6, rng); Y = X[i]; srb = Y.mean(0) / Y.std(0, ddof=1) * np.sqrt(12)
        Vb[b] = np.max(np.sqrt(n) * (srb[:-1] - srb[-1]) - obs)
    p_rc = float((1 + np.sum(Vb >= V)) / 2001)
    # naive p for the best rule alone (as if it were the only rule tried)
    naive = paired_sharpe_diff(Mi[best].to_numpy(), Mi["BUY&HOLD"].to_numpy(), 10000, 6, 42)
    # --- A10-2: IS winner out of sample
    oos = paired_sharpe_diff(Mo[best].to_numpy(), Mo["BUY&HOLD"].to_numpy(), 10000, 6, 42)
    rho = st.spearmanr(d_is, d_oos)
    rank_oos = int((d_oos > d_oos[best]).sum() + 1)
    top10 = d_is.sort_values(ascending=False).index[:10]
    S = {"n_rules": len(rules), "n_base": n_base, "best_rule": best,
         "A10-1": {"best_is_sharpe": float(sr_is[best]), "bh_is_sharpe": float(sr_is["BUY&HOLD"]), "best_is_diff": float(d_is[best]),
                   "rc_p": p_rc, "naive_p": naive["p"], "passed": bool(p_rc < 0.025)},
         "A10-2": {"oos_sharpe_best": float(sr_oos[best]), "oos_sharpe_bh": float(sr_oos["BUY&HOLD"]), **oos, "passed": bool(oos["p"] < 0.025),
                   "oos_rank_of_is_winner": rank_oos},
         "reported": {"spearman_is_oos": float(rho.correlation), "spearman_p": float(rho.pvalue),
                      "share_beat_bh_is": float((d_is > 0).mean()), "share_beat_bh_oos": float((d_oos > 0).mean()),
                      "top10_is_mean_diff_is": float(d_is[top10].mean()), "top10_is_mean_diff_oos": float(d_oos[top10].mean()),
                      "top10": [dict(rule=k, is_diff=float(d_is[k]), oos_diff=float(d_oos[k])) for k in top10],
                      "best_oos_rule": d_oos.idxmax(), "best_oos_diff": float(d_oos.max()),
                      "months_is": len(Mi), "months_oos": len(Mo)}}
    pd.DataFrame({"sharpe_is": sr_is[rules], "sharpe_oos": sr_oos[rules], "diff_is": d_is, "diff_oos": d_oos}).to_csv(os.path.join(OUT, "rules_is_oos.csv"))
    np.save(os.path.join(OUT, "rc_null.npy"), Vb / np.sqrt(n))
    cum = pd.DataFrame({"best": (1 + M[best]).cumprod(), "bh": (1 + M["BUY&HOLD"]).cumprod()}); cum.index = cum.index.astype(str)
    cum.to_csv(os.path.join(OUT, "best_vs_bh_growth.csv"))
    json.dump(S, open(os.path.join(OUT, "summary.json"), "w"), indent=2)
    print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main()
