# -*- coding: utf-8 -*-
"""A05 on corrected recipes, second pass (23 Dec 2026, afternoon): the sign correction of rerun_corrected_2026-12-23.py
PLUS the Greenblatt recipe with its missing earnings-yield leg. Found in the guru-by-guru review of 23 Dec 2026
(GURU_REVIEW_2026-12-23.md): the recipe of record is ebit_bev + op_at, two profitability legs, while the Magic Formula
is return on capital plus earnings yield. Corrected here to ebit_bev + ebitda_mev (the JKP file has no EBIT / market
enterprise value factor; EBITDA / market enterprise value is the nearest). Writes results/corrected_2026-12-23b/ only.
The text below is the first pass, unchanged.

A05 on corrected recipe signs (23 Dec 2026). Found while rebuilding the Box Office guru league: the JKP factors
sale_gr1, sale_gr3 and saleq_gr1 are signed to buy LOW sales growth (JKP direction -1), and the recipes of record add
them with a plus sign. Six recipes whose guru screens ask for sales GROWTH therefore bought slow growers:
Zweig, Neff, Lynch, Fisher (price/sales), Piotroski-type small growth, Motley Fool small-cap growth.
Same rule as the Darvas correction of 19 Oct 2026 (Henrik: "do same as 03"): the registered result stays as run; this
result goes in a box beside it. Same code, same data, same gate; only the sign of those legs differs.
Writes results/corrected_2026-12-23/ only. First step: reproduce the registered table and stop if it does not match.
Usage: python rerun_corrected_2026-12-23.py"""
import json, os, sys
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import run_suspects as X  # noqa: E402

GROWTH = {"sale_gr1", "sale_gr3", "saleq_gr1"}
OUT = os.path.join(ROOT, "results", "corrected_2026-12-23b"); os.makedirs(OUT, exist_ok=True)


def tables():
    fus = pd.read_csv(os.path.join(X.D, "jkp_usa_factors_monthly.csv"), index_col=0, parse_dates=True)
    fus.index = pd.to_datetime(fus.index).to_period("M").to_timestamp("M")
    fac = X.french_monthly("french_us_5f_daily.csv", "french_us_mom_daily.csv")
    full = X.run(fac, fus, end="2025-12-31")
    h1 = X.run(fac, fus, end="1994-12-31"); h2 = X.run(fac, fus, start="1995-01-01", end="2025-12-31")
    full["alpha_h1"] = h1["alpha_ann"]; full["alpha_h2"] = h2["alpha_ann"]
    full["pass"] = (full.alpha_t.astype(float).abs() > X.GATE_T) & (np.sign(full.alpha_h1.astype(float)) == np.sign(full.alpha_h2.astype(float)))
    fw = pd.read_csv(os.path.join(X.D, "jkp_world_factors_monthly.csv"), index_col=0, parse_dates=True)
    fw.index = pd.to_datetime(fw.index).to_period("M").to_timestamp("M")
    facw = X.french_monthly("french_developed_5f_daily.csv", "french_developed_mom_daily.csv")
    world = X.run(facw, fw, start="1990-07-01", end="2025-12-31")
    return full, world


reg, regw = tables()
old = pd.read_csv(os.path.join(ROOT, "results", "suspects_us.csv"), index_col=0)
d = (reg[["raw_ann", "alpha_ann", "alpha_t", "r2"]].astype(float) - old[["raw_ann", "alpha_ann", "alpha_t", "r2"]].astype(float)).abs().max().max()
same_pass = list(reg.index[reg["pass"]]) == list(old.index[old["pass"].astype(bool)])
print(f"step 1, registered table reproduced: max difference {d:.2e}, same passers: {same_pass}")
if d > 1e-9 or not same_pass:
    print("STOPPED: the registered table does not reproduce; nothing written."); sys.exit(1)

changed = {}
for name, legs in list(X.RECIPES.items()):
    new = [("-" + l) if l in GROWTH else l for l in legs]
    if new != legs:
        changed[name] = dict(registered=legs, corrected=new); X.RECIPES[name] = new
changed["Greenblatt"] = dict(registered=list(X.RECIPES["Greenblatt"]), corrected=["ebit_bev", "ebitda_mev"]); X.RECIPES["Greenblatt"] = ["ebit_bev", "ebitda_mev"]
cor, corw = tables()
cor.index.name = "recipe"; corw.index.name = "recipe"
cor.to_csv(os.path.join(OUT, "suspects_us.csv")); corw.to_csv(os.path.join(OUT, "suspects_developed.csv"))
S = dict(changed=changed, gate_t=X.GATE_T,
         registered=dict(n_pass=int(reg["pass"].sum()), passers=list(reg.index[reg["pass"]]), median_r2=float(reg.r2.astype(float).median()),
                         n_raw_sig=int((reg.raw_t.astype(float).abs() > X.GATE_T).sum()), world_n_sig=int((regw.alpha_t.astype(float).abs() > X.GATE_T).sum())),
         corrected=dict(n_pass=int(cor["pass"].sum()), passers=list(cor.index[cor["pass"]]), median_r2=float(cor.r2.astype(float).median()),
                        n_raw_sig=int((cor.raw_t.astype(float).abs() > X.GATE_T).sum()), world_n_sig=int((corw.alpha_t.astype(float).abs() > X.GATE_T).sum())))
json.dump(S, open(os.path.join(OUT, "summary.json"), "w"), indent=2)
print("step 2, corrected recipes:", {k: v["corrected"] for k, v in changed.items()})
cols = ["raw_ann", "raw_t", "alpha_ann", "alpha_t", "r2"]
T = pd.concat([reg.loc[list(changed), cols + ["pass"]].add_prefix("reg_"), cor.loc[list(changed), cols + ["pass"]].add_prefix("cor_")], axis=1)
pd.set_option("display.width", 260)
print(T.astype({c: float for c in T.columns if "pass" not in c}).round(3).to_string())
print("developed markets, alpha t:"); print(pd.concat([regw.loc[list(changed), "alpha_t"].rename("reg"), corw.loc[list(changed), "alpha_t"].rename("cor")], axis=1).astype(float).round(2).to_string())
print(json.dumps({k: S[k] for k in ("registered", "corrected")}, indent=1))
print("halves (alpha per year), corrected:"); print(cor.loc[list(changed), ["alpha_h1", "alpha_h2"]].astype(float).round(4).to_string())
