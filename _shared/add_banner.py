# -*- coding: utf-8 -*-
"""Front-page banner into the cinema, the games and the tree (28 Nov 2026). Idempotent: the block between the markers
is replaced each run, so the landing-page builders can rewrite index.html freely. Run before each push (push_site.ps1 does).
Inserted right after </header> of now-showing/index.html."""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, Z = "<!--map-banner-->", "<!--/map-banner-->"
BLOCK = (A + '''<section style="max-width:1100px;margin:4px auto 22px;padding:0 16px"><a href="map/?utm_campaign=frontpage" onclick="try{goatcounter.count({path:'front-banner',event:true})}catch(e){}" style="display:flex;flex-wrap:wrap;align-items:center;gap:10px 22px;text-decoration:none;color:inherit;background:linear-gradient(90deg,#3b0f14,#1a1815 30%,#1a1815 70%,#3b0f14);border:2px solid var(--gold);border-radius:8px;padding:16px 22px">
<span style="font:700 clamp(24px,4vw,34px)/1.05 Impact,'Arial Narrow',sans-serif;color:var(--gold);letter-spacing:.03em">DO YOU KNOW THE MARKET?</span>
<span style="flex:1 1 300px;font:15px/1.45 system-ui,sans-serif;color:var(--ink)">Two 60-second games, every test on one tree, and the calendar of what premieres next. <span style="color:var(--dim)">No sign-up.</span></span>
<span style="font:700 14px system-ui,sans-serif;background:var(--gold);color:#111;border-radius:6px;padding:9px 14px">Enter the cinema &rarr;</span></a></section>''' + Z)

def main():
    p = os.path.join(ROOT, "index.html"); s = open(p, encoding="utf-8").read()
    if A in s: s = s[:s.index(A)] + s[s.index(Z) + len(Z):]
    i = s.find("</header>")
    if i < 0: print("no </header> in index.html, nothing done"); return 1
    i += len("</header>"); s = s[:i] + "\n" + BLOCK + "\n" + s[i:].lstrip("\n")   # 1 Dec 2026: no blank line added per run
    open(p, "w", encoding="utf-8").write(s)
    print(time.strftime("%H:%M:%S"), "front-page banner in place")

if __name__ == "__main__":
    sys.exit(main())
