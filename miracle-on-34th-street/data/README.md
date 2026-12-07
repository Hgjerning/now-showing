# Input data

Licensed and third-party price data are not in this repo. Put the files below in this folder
(or point `P10_DATA` at your Sharadar copy for the stock-level articles) and the code runs unchanged.

| file | source |
|---|---|
| `990100_USD_STRD_daily_close.csv` | MSCI World index (MSCI end-of-day data). Licensed, not redistributed. |
| `FTSE_daily_close.csv` | Optional since 2 Dec 2026: the FTSE 100 index (obtain it yourself). The article's FTSE row now uses the iShares Core FTSE 100 ETF, fetched by `code/santa_ftse_etf.py` from EODHD (own key). |
| `GSPC_daily_close.csv` | S&P 500 index daily close, EODHD (`GSPC.INDX`; needs your own key). Not redistributed. The published results were computed on the same series downloaded from Yahoo; the two are identical on every day since 1927 (checked 2 Dec 2026). |
| `fed_days_long.csv` | Included. FOMC meeting dates (Federal Reserve). |
