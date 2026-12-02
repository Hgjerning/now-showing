# -*- coding: utf-8 -*-
"""Fetch the price data used in Case 31 (not redistributed in this repository) and compare with data/SHA256SUMS.

    python code/download_data.py          (needs your own EODHD key in the environment variable EODHD_API_KEY)

Changed 2 December 2026. The published results were computed on Yahoo closes (hashes in data/SHA256SUMS).
Yahoo's terms do not allow automated downloads, so this script now uses EODHD (eodhd.com; the long histories need
a paid plan). A rerun of every script on EODHD closes gave the same S&P 500 results to five significant figures;
the placebo markets moved slightly (Nikkei +0.1 pts, p 0.49; DAX -2.1 pts, p 0.62, from 1987) with no verdict changed.
The hashes therefore will NOT match for these files: that is expected. Check the numbers in results/ instead.
FTSE 100: no licensed source with this history was found, so it is not downloaded here; obtain it yourself as
data/FTSE_daily_close.csv (columns date, close) if you want the FTSE placebo.
Shiller's ie_data.xls must be saved by hand from shillerdata.com into data/; code/v2_download.py then derives
data/shiller_dividends.csv from it.
"""
import hashlib
import os

import pandas as pd
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "data")
KEY = os.environ.get("EODHD_API_KEY")
SERIES = [("GSPC.INDX", "GSPC_daily_close.csv", "1927-01-01", "2026-09-12"),
          ("GDAXI.INDX", "GDAXI_daily_close.csv", "1987-01-01", "2026-10-06"),
          ("N225.INDX", "N225_daily_close.csv", "1964-01-01", "2026-10-06")]
if not KEY:
    raise SystemExit("Set EODHD_API_KEY to your own EODHD key first.")
for sym, fn, start, end in SERIES:
    r = requests.get(f"https://eodhd.com/api/eod/{sym}", params=dict(api_token=KEY, fmt="json", **{"from": start}), timeout=120)
    r.raise_for_status()
    d = pd.DataFrame(r.json()); d["date"] = pd.to_datetime(d["date"])
    s = d.set_index("date")["close"].astype(float); s = s[s.index < pd.Timestamp(end)]
    s.rename("close").rename_axis("date").to_csv(os.path.join(D, fn))
    print(sym, s.index[0].date(), s.index[-1].date(), len(s))
ref = dict(l.split()[::-1] for l in open(os.path.join(D, "SHA256SUMS")) if l.strip())
for fn, h in ref.items():
    p = os.path.join(D, fn)
    if not os.path.exists(p): print("missing:", fn); continue
    ok = hashlib.sha256(open(p, "rb").read()).hexdigest() == h
    print(("match   " if ok else "differs (expected for the EODHD price files) ") + fn)
