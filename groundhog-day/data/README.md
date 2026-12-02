# Input data

Licensed and third-party price data are not in this repo. `code/download_data.py` fetches the S&P 500, DAX and Nikkei from EODHD (own key needed; the published results used Yahoo closes, see the data note in the article); save Shiller's `ie_data.xls` by hand from shillerdata.com and run `code/v2_download.py`. `SHA256SUMS` holds the hashes of the files used.

| file | source |
|---|---|
| `us_presidential_elections.csv` | Included. US presidential election years and winning party. |
