# -*- coding: utf-8 -*-
"""Reported only (declared in TRIAL_LEDGER.md 2026-10-29 before running): do more factors from the signal battery explain
the five surviving guru alphas? FF5+Mom plus each extra factor singly, then all together. Same recipes, sample, NW(6) and
pass rule as A05-1. Writes results/more_suspects.csv and more_suspects.json."""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_suspects as rs  # noqa: E402

D, OUT = rs.D, rs.OUT
EXTRA = {"STRev": "ret_1_0", "LTRev": "ret_60_12", "BAB": "betabab_1260d", "LowIvol": "ivol_capm_252d",
         "Issuance": "chcsho_12m", "Payout": "eqnpo_12m", "Seas": "seas_1_1an"}
fus = pd.read_csv(os.path.join(D, "jkp_usa_factors_monthly.csv"), index_col=0, parse_dates=True)
fus.index = pd.to_datetime(fus.index).to_period("M").to_timestamp("M")
fac = rs.french_monthly("french_us_5f_daily.csv", "french_us_mom_daily.csv")
q = pd.read_csv(os.path.join(D, "aqr_qmj_qmj_factors.csv"), index_col=0, parse_dates=True)["USA"].rename("QMJ_AQR")
q.index = q.index.to_period("M").to_timestamp("M")
fac = fac.join(fus[list(EXTRA.values())].rename(columns={v: k for k, v in EXTRA.items()}), how="inner").join(q, how="inner")
BASE = ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "Mom"]
MODELS = {"FF6": BASE, **{f"FF6+{k}": BASE + [k] for k in list(EXTRA) + ["QMJ_AQR"]}, "FF6+all": BASE + list(EXTRA) + ["QMJ_AQR"]}
rows, summ = [], {}
for m, cols in MODELS.items():
    rs.FAC = cols
    full = rs.run(fac, fus, end="2025-12-31"); h1 = rs.run(fac, fus, end="1994-12-31"); h2 = rs.run(fac, fus, start="1995-01-01", end="2025-12-31")
    full["pass"] = (full.alpha_t.astype(float).abs() > rs.GATE_T) & (np.sign(h1.alpha_ann.astype(float)) == np.sign(h2.alpha_ann.astype(float)))
    for name, r in full.iterrows():
        rows.append(dict(model=m, recipe=name, alpha_ann=float(r.alpha_ann), alpha_t=float(r.alpha_t), r2=float(r.r2), passed=bool(r["pass"]),
                         **{f"t_{k}": float(r[f"t_{k}"]) for k in cols if k not in BASE}))
    summ[m] = dict(n_pass=int(full["pass"].sum()), passed=sorted(full.index[full["pass"]]), first=str(full["first"].min()),
                   median_r2=float(full.r2.astype(float).median()))
R = pd.DataFrame(rows); R.to_csv(os.path.join(OUT, "more_suspects.csv"), index=False)
json.dump(summ, open(os.path.join(OUT, "more_suspects.json"), "w"), indent=1)
P = R.pivot(index="recipe", columns="model", values="alpha_t").round(2)
print(P[[c for c in MODELS]].to_string()); print(json.dumps({k: (v["n_pass"], v["first"]) for k, v in summ.items()}, indent=0))
