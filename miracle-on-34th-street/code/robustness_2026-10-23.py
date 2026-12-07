# -*- coding: utf-8 -*-
"""A09 stress test, 23 Oct 2026: unregistered robustness checks (reported, not tested). Writes results/robustness_2026-10-23.json."""
import json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from eventstudies import core  # noqa: E402
from run_calendar import load, santa_windows, win_ret, SEED, DRAWS  # noqa: E402
spx = load("GSPC_daily_close.csv"); P = spx.to_numpy(float); idx = spx.index
sw = santa_windows(spx); post = [y for y in sw if 1972 <= y <= 2025]
r = pd.Series({y: win_ret(P, *sw[y]) for y in post}); n = len(r)
plc = core.placebo_window_means(spx, n, (1, 7), DRAWS, SEED); pm = plc.mean()
out = {"note": "23 Oct 2026 stress test. Unregistered checks, reported, not tested."}
# 1. fade: halves difference, permutation (one-sided h1 > h2), and a linear trend
h = n // 2; d_obs = r.iloc[:h].mean() - r.iloc[h:].mean(); rng = np.random.default_rng(SEED); v = r.to_numpy(); k = 0
for _ in range(DRAWS):
    s = rng.permutation(v); k += (s[:h].mean() - s[h:].mean()) >= d_obs
out["fade_halves_diff_pts"] = float(d_obs * 100); out["fade_halves_perm_p_one_sided"] = float((k + 1) / (DRAWS + 1))
x = np.array(post, float); X = np.c_[np.ones(n), x]; b = np.linalg.lstsq(X, v, rcond=None)[0]; e = v - X @ b
se = np.sqrt(e @ e / (n - 2) / ((x - x.mean()) ** 2).sum()); out["fade_trend_pts_per_decade"] = float(b[1] * 1000); out["fade_trend_t"] = float(b[1] / se)
# 2. recent periods vs the same placebo mean
for a0, a1 in ((2010, 2025), (2011, 2025), (2000, 2025)):
    rr = r.loc[a0:a1]; out[f"excess_{a0}_{a1}_pts"] = float((rr.mean() - pm) * 100); out[f"n_{a0}_{a1}"] = int(len(rr))
out["placebo_mean_pct"] = float(pm * 100)
# 3. seasonal placebo: windows that start in December (any December session)
dec_pos = np.where(idx.month == 12)[0]
plc_dec = core.placebo_window_means(spx, n, (1, 7), DRAWS, SEED, positions_pool=dec_pos)
out["dec_start_placebo_mean_pct"] = float(plc_dec.mean() * 100); out["dec_start_placebo_p"] = core.placebo_pvalue(r.mean(), plc_dec, "greater")
# 4. the first 4 of the last 5 December sessions alone (4 returns)
r4 = pd.Series({y: P[sw[y][0] + 3] / P[sw[y][0] - 1] - 1 for y in post})
plc4 = core.placebo_window_means(spx, n, (1, 4), DRAWS, SEED); out["dec_last5_first4_p"] = core.placebo_pvalue(r4.mean(), plc4, "greater")
out["dec_last5_first4_excess_pts"] = float((r4.mean() - plc4.mean()) * 100)
# 5. placebo pool restricted to the post-publication period
pool72 = np.where(idx >= pd.Timestamp("1972-12-01"))[0]
plc72 = core.placebo_window_means(spx, n, (1, 7), DRAWS, SEED, positions_pool=pool72)
out["post1972_pool_placebo_mean_pct"] = float(plc72.mean() * 100); out["post1972_pool_p"] = core.placebo_pvalue(r.mean(), plc72, "greater")
# 6. the decline before 1972: pre-publication halves and decades, vs the full-history placebo of the pre sample
pre = [y for y in sw if y <= 1971]; rp = pd.Series({y: win_ret(P, *sw[y]) for y in pre if sw[y][0] >= 1})
plcp = core.placebo_window_means(spx, len(rp), (1, 7), DRAWS, SEED); pmp = plcp.mean(); hp = len(rp) // 2
out["pre1972_h1_pts"] = float((rp.iloc[:hp].mean() - pmp) * 100); out["pre1972_h2_pts"] = float((rp.iloc[hp:].mean() - pmp) * 100)
out["pre1972_h1_years"] = f"{rp.index[0]}-{rp.index[hp - 1]}"; out["pre1972_h2_years"] = f"{rp.index[hp]}-{rp.index[-1]}"
for dd in (1950, 1960):
    rr = rp.loc[dd:dd + 9]; out[f"excess_{dd}s_pts_vs_pre_placebo"] = float((rr.mean() - pmp) * 100)
# 7. programme-wide
g = pd.read_csv(os.path.join(ROOT, "..", "PROGRAMME_GATE.csv")); row = g[g.iloc[:, 0].astype(str).str.startswith("A09-1")]
out["programme_gate_row_A09_1"] = row.iloc[0].to_dict() if len(row) else None
out["programme_trials"] = int(len(g))
json.dump(out, open(os.path.join(ROOT, "results", "robustness_2026-10-23.json"), "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
