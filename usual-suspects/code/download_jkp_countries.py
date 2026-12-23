# -*- coding: utf-8 -*-
"""Download JKP Global Factor Data (jkpfactors.com, Jensen, Kelly and Pedersen 2023) for single countries (23 Dec 2026).

Same product as the existing jkp_usa_factors_monthly.csv: all 153 factors, monthly, capped value weights (vw_cap).
For each country writes into ../data/ (not in the public repository):
  jkp_<iso>_[all_factors]_[monthly]_[vw_cap].zip   the provider's file, unchanged
  jkp_<iso>_factors_monthly.csv                    date x factor returns (same layout as the US file)
  jkp_<iso>_nmin_monthly.csv                       date x factor, the smaller leg's number of stocks (for thin-market rules)

Run:  python download_jkp_countries.py [iso ...]     default: the 15 European countries below
"""
import io, os, sys, time, urllib.request, zipfile
import pandas as pd

BASE = "https://jkpfactors-data.s3.amazonaws.com/public/%5B{iso}%5D_%5Ball_factors%5D_%5Bmonthly%5D_%5Bvw_cap%5D.zip"
EUROPE = ["aut", "bel", "che", "deu", "dnk", "esp", "fin", "fra", "gbr", "irl", "ita", "nld", "nor", "prt", "swe"]
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def say(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def main():
    isos = [a.lower() for a in sys.argv[1:]] or EUROPE
    t0 = time.time()
    for i, iso in enumerate(isos, 1):
        raw = urllib.request.urlopen(BASE.format(iso=iso), timeout=120).read()
        with open(os.path.join(D, f"jkp_{iso}_[all_factors]_[monthly]_[vw_cap].zip"), "wb") as f:
            f.write(raw)
        z = zipfile.ZipFile(io.BytesIO(raw)); L = pd.read_csv(z.open(z.namelist()[0]))
        W = L.pivot_table(index="date", columns="name", values="ret")
        N = L.pivot_table(index="date", columns="name", values="n_stocks_min")
        W.to_csv(os.path.join(D, f"jkp_{iso}_factors_monthly.csv")); N.to_csv(os.path.join(D, f"jkp_{iso}_nmin_monthly.csv"))
        el = time.time() - t0
        say(f"{i}/{len(isos)} {iso}: {len(raw) / 1e6:.1f} MB, {W.shape[1]} factors, {W.index[0]} to {W.index[-1]}, "
            f"median smaller leg {int(N.loc['2013':].median().median())} stocks since 2013; "
            f"elapsed {el:.0f}s, about {el / i * (len(isos) - i):.0f}s left")
    say("done")


if __name__ == "__main__":
    main()
