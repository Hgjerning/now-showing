# -*- coding: utf-8 -*-
"""A09, added 7 Oct 2026 after external review. REPORTED, NOT GATED (no trial spent).
1. Bootstrap 95% intervals for the publication decay, 1 - excess(after) / excess(before): events resampled with
   replacement within each period, 10,000 draws, seed 42; the placebo mean (drift of a random window of the same
   length) held at its run_calendar value.
2. Where the anomaly died: excess over placebo per window before publication, in each half after, and in the last ten years.
3. What Santa is worth: excess per window = extra return per year of an overlay that adds 100% equity exposure for the
   seven days only (before costs), by period.
Writes ../results/decay_ci.json."""
import json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from run_calendar import load, santa_windows, tom_windows, win_ret, D, OUT  # noqa: E402
from eventstudies import core  # noqa: E402

SEED, B = 42, 10000


def main():
    spx = load("GSPC_daily_close.csv"); P = spx.to_numpy(float)
    S = json.load(open(os.path.join(OUT, "summary.json")))
    sw, tw = santa_windows(spx), tom_windows(spx)
    fomc = pd.to_datetime(pd.read_csv(os.path.join(D, "fed_days_long.csv"))["Date"], format="%d-%m-%Y")
    pos = core.align_dates(fomc, spx.index)
    fw = {str(d.date()): (int(p), int(p)) for d, p in zip(fomc, pos) if p > 0 and spx.index[p] == d}
    def rets(w, keys):
        return pd.Series({k: win_ret(P, *w[k]) for k in keys if w[k][0] >= 1})
    E = {
        "Santa Claus rally": (rets(sw, [y for y in sw if y <= 1971]), rets(sw, [y for y in sw if 1972 <= y <= 2025]),
                              S["reported"]["santa_pre"]["placebo_mean"], S["A09-1"]["placebo_mean"], lambda k: int(k) >= 2016),
        "Turn of the month": (rets(tw, [k for k in tw if k <= "1987-11"]), rets(tw, [k for k in tw if "1987-12" <= k <= "2026-07"]),
                              S["reported"]["tom_pre"]["placebo_mean"], S["A09-2"]["placebo_mean"], lambda k: k >= "2016-08"),
        "Pre-FOMC day": (rets(fw, [k for k in fw if "1994-01-01" <= k <= "2011-12-31"]), rets(fw, [k for k in fw if "2012-01-01" <= k <= "2023-12-31"]),
                         S["reported"]["fomc_insample"]["placebo_mean"], S["A09-3"]["placebo_mean"], lambda k: k >= "2018-01-01"),
    }
    rng = np.random.default_rng(SEED); out = {"note": "Added 7 Oct 2026 after external review. Reported, not gated."}
    decs = []
    for name, (pre, post, mpre, mpost, recent) in E.items():
        a, b = pre.to_numpy(), post.to_numpy()
        ex_pre, ex_post = a.mean() - mpre, b.mean() - mpost
        d = 1 - ex_post / ex_pre
        bp = rng.choice(a, (B, len(a))).mean(1) - mpre; bq = rng.choice(b, (B, len(b))).mean(1) - mpost
        bd = 1 - bq / bp
        h = len(post) // 2; rec = post[[recent(k) for k in post.index]]
        out[name] = dict(excess_pre=ex_pre, excess_post=ex_post, decay=d, decay_ci=list(np.quantile(bd, [0.025, 0.975])),
                         p_decay_gt0=float((bd > 0).mean()), n_pre=len(a), n_post=len(b),
                         excess_post_h1=post.iloc[:h].mean() - mpost, excess_post_h2=post.iloc[h:].mean() - mpost,
                         excess_recent=rec.mean() - mpost, n_recent=int(len(rec)), recent_from=str(rec.index[0]))
        decs.append(bd)
    avg = np.mean(decs, axis=0)
    out["average_decay"] = float(np.mean([out[k]["decay"] for k in E])); out["average_decay_ci"] = list(np.quantile(avg, [0.025, 0.975]))
    # Santa worth: excess per year of a +100% overlay in the window (one window a year)
    s = E["Santa Claus rally"][1]; m = S["A09-1"]["placebo_mean"]
    dec = {f"{(int(k) // 10) * 10}s": float(g.mean() - m) for k, g in s.groupby(lambda k: (int(k) // 10) * 10)}
    out["santa_worth"] = dict(per_year_post=float(s.mean() - m), per_year_since_2000=float(s[[int(k) >= 2000 for k in s.index]].mean() - m),
                              per_year_last10=float(s[[int(k) >= 2016 for k in s.index]].mean() - m), sum_post=float((s - m).sum()),
                              by_decade=dec, window_sd=float(s.std()), sharpe_overlay_ann=float((s.mean() - m) / s.std()))
    json.dump(out, open(os.path.join(OUT, "decay_ci.json"), "w"), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
