# -*- coding: utf-8 -*-
"""Santa on the FTSE 100, from a licensed series (added 2 December 2026). Reported, not a trial.

The first published version reported Santa on Yahoo's ^FTSE (1984-2025: +1.50 pts, p 0.0002). Yahoo's terms do not
allow automated downloads and EODHD has no FTSE 100 index, so the row now uses the iShares Core FTSE 100 ETF (ISF.LSE,
EODHD adjusted close, from May 2000), with the article's own test (run_calendar.test: same windows, seed 42, 10,000
random windows). Check on 2 December 2026, same years 2000-2025: ETF +1.63 pts (p 0.0016), index +1.64 pts (p 0.0012).
If data/FTSE_daily_close.csv (the index, which you obtain yourself) is present, the index is run on the same years too.
    python code/santa_ftse_etf.py       (needs your own EODHD key in EODHD_API_KEY)
Writes results/santa_ftse_etf.json.
"""
import json, os, sys
import pandas as pd
import requests
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import run_calendar as rc  # noqa: E402

KEY = os.environ.get("EODHD_API_KEY")
if not KEY:
    raise SystemExit("Set EODHD_API_KEY to your own EODHD key first.")
r = requests.get("https://eodhd.com/api/eod/ISF.LSE", params={"api_token": KEY, "fmt": "json", "from": "1999-01-01", "to": "2026-01-31"}, timeout=120)
r.raise_for_status(); d = pd.DataFrame(r.json()); d["date"] = pd.to_datetime(d["date"])
etf = d.set_index("date")["adjusted_close"].astype(float).sort_index(); etf = etf[~etf.index.duplicated()]
out = {}
w = rc.santa_windows(etf)
out["santa_FTSE 100 ETF"], _ = rc.test(etf, w, [y for y in w if 2000 <= y <= 2025 and w[y][0] >= 1], 7, "Santa, FTSE 100 (iShares ETF, ISF)")
f = os.path.join(ROOT, "data", "FTSE_daily_close.csv")
if os.path.exists(f):
    ix = rc.load("FTSE_daily_close.csv"); wi = rc.santa_windows(ix)
    out["santa_FTSE 100 index, 2000-2025"], _ = rc.test(ix, wi, [y for y in wi if 2000 <= y <= 2025], 7, "Santa, FTSE 100 index, 2000-2025")
for k, v in out.items():
    print(f"{v['label']:42} n {v['n']}  excess {v['excess'] * 100:+.2f} pts  p {v['p']:.4f}  hit {v['hit']:.0%}")
json.dump(out, open(os.path.join(ROOT, "results", "santa_ftse_etf.json"), "w"), indent=1)
