# -*- coding: utf-8 -*-
"""Front-page banner into the cinema, the games and the tree (28 Nov 2026). Idempotent: the block between the markers
is replaced each run, so the landing-page builders can rewrite index.html freely. Run before each push (push_site.ps1 does).
Inserted right after </header> of now-showing/index.html."""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, Z = "<!--map-banner-->", "<!--/map-banner-->"
# 23 Dec 2026: the single game banner is replaced by the four doors (game, chart, film, Director's Cut).
# Earlier banner: _add_banner_2026-12-23_before_four_doors.py.bak
BLOCK = (A + r'''<section aria-label="Choose your poison" style="max-width:1100px;margin:4px auto 26px;padding:0 16px">
<div style="text-align:center;margin:0 0 14px"><div class="kicker">Choose your poison</div>
<p style="margin:8px auto 0;max-width:680px;color:var(--dim)">Four ways in, one logic: <span style="color:var(--ink)">test</span>, <span style="color:var(--ink)">score</span>, <span style="color:var(--ink)">meaning</span>. Or just play.</p></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px">
<a href="map/index.html?utm_campaign=frontpage" onclick="try{goatcounter.count({path:'door-game',event:true})}catch(e){}" style="display:flex;flex-direction:column;gap:8px;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--line);border-top:3px solid var(--gold);border-radius:6px;padding:20px 20px">
<span class="kicker">60 seconds &middot; the game</span>
<span style="font-size:28px;line-height:1.1">Do You Know the Market?</span>
<span style="font:15px/1.45 system-ui,sans-serif;color:var(--ink)">Two quick games, every test on one tree, and the calendar of what premieres next.</span>
<span style="font:14px/1.45 system-ui,sans-serif;color:var(--dim)">No sign-up.</span>
<span style="margin-top:auto;padding-top:8px;font:600 13px system-ui,sans-serif;color:var(--gold)">Any time &middot; enter the cinema &rarr;</span></a>
<a href="box-office/index.html" onclick="try{goatcounter.count({path:'door-chart',event:true})}catch(e){}" style="display:flex;flex-direction:column;gap:8px;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--line);border-top:3px solid var(--gold);border-radius:6px;padding:20px 20px">
<span class="kicker">2 minutes &middot; the chart</span>
<span style="font-size:28px;line-height:1.1">The Box Office</span>
<span style="font:15px/1.45 system-ui,sans-serif;color:var(--ink)">Which signals are ahead this season, and whether the leader has beaten luck.</span>
<span style="font:14px/1.45 system-ui,sans-serif;color:var(--dim)">19 signals, six markets, one league table.</span>
<span style="margin-top:auto;padding-top:8px;font:600 13px system-ui,sans-serif;color:var(--gold)">Every Friday &middot; see the chart &rarr;</span></a>
<a id="door-film" href="money-for-nothing/index.html" onclick="try{goatcounter.count({path:'door-film',event:true})}catch(e){}" style="display:flex;flex-direction:column;gap:8px;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--line);border-top:3px solid var(--gold);border-radius:6px;padding:20px 20px">
<span class="kicker">10 minutes &middot; the film</span>
<span style="font-size:28px;line-height:1.1">Now Showing</span>
<span style="font:15px/1.45 system-ui,sans-serif;color:var(--ink)">One investment idea on trial. The rules are written down first, then the data are opened.</span>
<span style="font:14px/1.45 system-ui,sans-serif;color:var(--dim)">Latest: <span id="door-film-latest" style="color:var(--ink)">No. 12 Money for Nothing</span></span>
<span style="margin-top:auto;padding-top:8px;font:600 13px system-ui,sans-serif;color:var(--gold)">Every Tuesday &middot; watch the latest &rarr;</span></a>
<div style="display:flex;flex-direction:column;gap:8px;background:repeating-linear-gradient(135deg,#161411 0 12px,#1b1915 12px 24px);border:1px dashed var(--line);border-top:3px solid var(--line);border-radius:6px;padding:20px 20px">
<span class="kicker">An evening &middot; the retrospective</span>
<span style="font-size:28px;line-height:1.1">Director&rsquo;s Cut</span>
<span style="font:15px/1.45 system-ui,sans-serif;color:var(--ink)">What a whole run of films and charts adds up to, failures included.</span>
<span style="font:14px/1.45 system-ui,sans-serif;color:var(--dim)">Once a quarter.</span>
<span style="margin-top:auto;padding-top:8px;font:600 13px system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)">Coming to a theater near you</span></div>
</div></section>
<script>addEventListener('DOMContentLoaded',function(){try{var t=new Date().toISOString().slice(0,10),c=CARDS.filter(function(x){return x.iso<=t&&x.slug}).sort(function(a,b){return a.iso<b.iso?1:-1})[0];if(c){document.getElementById('door-film').href=c.slug+'/index.html';document.getElementById('door-film-latest').textContent='No. '+c.no+' '+c.title+': '+c.q}}catch(e){}});</script>''' + Z)

def main():
    p = os.path.join(ROOT, "index.html"); s = open(p, encoding="utf-8").read()
    if A in s: s = s[:s.index(A)] + s[s.index(Z) + len(Z):]
    i = s.find("</header>")
    if i < 0: print("no </header> in index.html, nothing done"); return 1
    i += len("</header>"); s = s[:i] + "\n" + BLOCK + "\n" + s[i:].lstrip("\n")   # 1 Dec 2026: no blank line added per run
    open(p, "w", encoding="utf-8").write(s)
    print(time.strftime("%H:%M:%S"), "front page: four doors in place")

if __name__ == "__main__":
    sys.exit(main())
