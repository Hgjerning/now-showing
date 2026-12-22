# -*- coding: utf-8 -*-
"""A11 Money for Nothing: rebalancing rules and trading costs (pre-registered, see PREREGISTRATION_A11)."""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_shared", "lib10")); sys.path.insert(0, "/home/claude/lib10")
from features import price_features  # noqa: E402
from panel import load_all  # noqa: E402
from stats import nw_t, paired_sharpe_diff, sharpe  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, os.environ.get("P10_RESULTS", "results"))
os.makedirs(OUT, exist_ok=True)
GATE = 0.05 / 2
COSTS = [0.0010, 0.0025, 0.0050]


def simulate(rule, mom, uni, ret, months):
    """Returns monthly gross return and turnover (sum |w_target - w_drifted|) for months[1:]."""
    w = pd.Series(dtype=float); out = []
    for i, t in enumerate(months[:-1]):
        nxt = months[i + 1]
        s = mom.loc[t].where(uni.loc[t]).dropna()
        pct = s.rank(pct=True)
        if rule == "M" or (rule == "Q" and (t.month in (3, 6, 9, 12) or w.empty)):
            hold = pct[pct > 0.9].index
            tgt = pd.Series(1 / len(hold), index=hold)
        elif rule == "B":
            keep = [k for k in w.index if k in pct.index and pct[k] > 0.7]
            new = [k for k in pct[pct > 0.9].index if k not in keep]
            hold = keep + new; tgt = pd.Series(1 / len(hold), index=hold)
        else:  # Q between rebalances: hold drifted weights (names that stopped trading are sold at last price)
            tgt = w[ret.loc[t, w.index].notna().to_numpy()]
            tgt = tgt / tgt.sum()
        idx = tgt.index.union(w.index)
        to = float((tgt.reindex(idx, fill_value=0) - w.reindex(idx, fill_value=0)).abs().sum())
        r = ret.loc[nxt, tgt.index].fillna(0.0)
        gross = float((tgt * r).sum())
        w = tgt * (1 + r); w = w / w.sum()
        out.append(dict(month=nxt, gross=gross, turnover=to, n=len(tgt)))
    return pd.DataFrame(out).set_index("month")


def main():
    px, fd, pm, mc, uni, ret = load_all()
    mom = price_features(px, pm)["mom"]
    months = mc.index[(mc.index >= "2013-01-31") & (mc.index <= "2026-08-31")]
    R = {k: simulate(k, mom, uni, ret, months) for k in ("M", "B", "Q")}
    ew = pd.Series({months[i + 1]: ret.loc[months[i + 1], uni.loc[months[i]][uni.loc[months[i]]].index].mean() for i in range(len(months) - 1)})
    tab = []
    for k, d in R.items():
        for c in COSTS:
            d[f"net_{int(c * 1e4)}"] = d.gross - c * d.turnover
        d.to_csv(os.path.join(OUT, f"strategy_{k}.csv"))
        tab.append(dict(rule=k, gross_ann=d.gross.mean() * 12, sharpe_gross=sharpe(d.gross), turnover_ann=d.turnover.iloc[1:].mean() * 12,
                        avg_names=d.n.mean(), **{f"sharpe_net_{int(c * 1e4)}": sharpe(d[f'net_{int(c * 1e4)}']) for c in COSTS},
                        **{f"ret_net_{int(c * 1e4)}": d[f'net_{int(c * 1e4)}'].mean() * 12 for c in COSTS}))
    T = pd.DataFrame(tab).set_index("rule"); T.to_csv(os.path.join(OUT, "rules_table.csv"))
    S = {}
    for tid, k in (("A11-1", "B"), ("A11-2", "Q")):
        r = paired_sharpe_diff(R[k].net_25.to_numpy(), R["M"].net_25.to_numpy(), 10000, 6, 42)
        S[tid] = {**r, "rule": k, "passed": bool(r["p"] < GATE)}
    rep = {}
    for c in (10, 50):
        rep[f"B_vs_M_{c}bp"] = paired_sharpe_diff(R["B"][f"net_{c}"].to_numpy(), R["M"][f"net_{c}"].to_numpy(), 2000, 6, 42)
    rep["B_vs_M_gross"] = paired_sharpe_diff(R["B"].gross.to_numpy(), R["M"].gross.to_numpy(), 2000, 6, 42)
    # break-even cost: cost per unit traded at which M's net mean return equals B's
    dm = R["M"].gross.mean() - R["B"].gross.mean(); dt = R["M"].turnover.iloc[1:].mean() - R["B"].turnover.iloc[1:].mean()
    rep["breakeven_cost_bp"] = float(dm / dt * 1e4) if dt > 0 else None
    rep["ew500_sharpe"] = sharpe(ew); rep["ew500_ann"] = float(ew.mean() * 12)
    rep["turnover_cut_B"] = float(1 - T.loc["B", "turnover_ann"] / T.loc["M", "turnover_ann"])
    rep["turnover_cut_Q"] = float(1 - T.loc["Q", "turnover_ann"] / T.loc["M", "turnover_ann"])
    rep["months"] = [str(R["M"].index[0].date()), str(R["M"].index[-1].date())]
    rep["mom_minus_ew_nw"] = nw_t((R["M"].net_25 - ew.reindex(R["M"].index)).dropna(), 3)
    S["reported"] = rep
    ew.to_csv(os.path.join(OUT, "ew500.csv"), header=["ret"])
    json.dump(S, open(os.path.join(OUT, "summary.json"), "w"), indent=2)
    print(T.round(3).T); print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main()
