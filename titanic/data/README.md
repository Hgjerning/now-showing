# Input data

Licensed and third-party price data are not in this repo. Put the files below in this folder
(or point `P10_DATA` at your Sharadar copy for the stock-level articles) and the code runs unchanged.

| file | source |
|---|---|
| `GSPC_daily_close.csv` | S&P 500 index daily close: EODHD `GSPC.INDX` (own key; identical to the Yahoo series the article used). Not redistributed. |
| `N225_daily_close.csv` | Nikkei 225 daily close: EODHD `N225.INDX` (own key). The article used Yahoo; the verdicts are the same on EODHD (data note in section 6). Not redistributed. |
| `ixic.csv` | Nasdaq Composite daily: EODHD `IXIC.INDX` (own key; column `Adj Close`). The article used Yahoo. Not redistributed. |
| `us_monthly_adjclose_panel.csv` | Monthly adjusted closes per stock (today's US listings). The article used Yahoo; for a licensed copy use Sharadar (`P10_DATA`) or EODHD, and check reverse splits (data note in section 6). Not redistributed. |
