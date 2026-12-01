# -*- coding: utf-8 -*-
"""Build now-showing/404.html: a "not on the programme" page instead of GitHub's bare 404 (1 Dec 2026).

GitHub Pages serves 404.html from the site root for any missing path under /now-showing/. The page reads the path:
  * a premiere that has not opened yet (a slug on the cinema wall or in the tree): "<title> premieres <date>", its
    question, days to go, and the ways in (cinema, tree, the games);
  * anything else: "not on the programme" with the same ways in and the three latest premieres.
Schedule data comes from index.html (cinema wall) and map/tree/index.html (tree): number, slug, title, date, question.
Verdicts are NOT copied (no spoilers). Rebuilt by push_site.ps1 before every push.
    python _shared/build_404.py
"""
import html
import json
import os
import re
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "/now-showing/"


def entries():
    out = {}
    s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    for m in re.finditer(r'\{"no": (\d+), "iso": "([\d-]+)", "lab": "([^"]*)", "slug": "([^"]+)", "kind": "([^"]*)", "title": "([^"]*)", "q": "([^"]*)"', s):
        no, iso, lab, slug, kind, title, q = m.groups()
        out[slug] = dict(no=int(no), iso=iso, lab=lab, title=title, q=q, kind=kind)
    t = open(os.path.join(ROOT, "map", "tree", "index.html"), encoding="utf-8").read()
    for m in re.finditer(r'\{[^{}]*"slug":\s*"([^"]+)"[^{}]*\}', t):
        try:
            d = json.loads(m.group(0))
        except Exception:
            continue
        slug = d.get("slug")
        if slug and slug not in out and d.get("iso"):
            title = re.sub(r"^No\. \d+ ", "", d.get("title", ""))
            out[slug] = dict(no=None, iso=d["iso"], lab=d.get("when", "").replace("Premieres ", ""), title=title, q=d.get("q", ""), kind="Film")
    return out


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Not on the programme · Now Showing</title>
<meta name="robots" content="noindex">
<style>
:root{--bg:#0f0e0c;--card:#1a1815;--ink:#f3eee4;--dim:#a39c8e;--gold:#d8b25a;--line:#2c2924}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Georgia,"Times New Roman",serif}
.curtain{height:14px;background:repeating-linear-gradient(90deg,#7a1c1c 0 22px,#8f2323 22px 44px);border-bottom:3px solid var(--gold)}
main{max-width:720px;margin:0 auto;padding:48px 16px 64px;text-align:center}
.kicker{font:600 12px/1 system-ui,sans-serif;letter-spacing:.28em;color:var(--gold);text-transform:uppercase}
h1{font-size:clamp(34px,7vw,60px);line-height:1.1;margin:14px 0 10px}
.lead{color:var(--dim);max-width:560px;margin:0 auto}
.ticket{margin:30px auto 0;max-width:520px;background:var(--card);border:1px dashed var(--gold);border-radius:8px;padding:22px 20px}
.ticket .d{font:600 12px system-ui,sans-serif;letter-spacing:.18em;color:var(--gold);text-transform:uppercase}
.ticket .t{font-size:28px;line-height:1.15;margin:8px 0}
.ticket .q{color:var(--dim);font-style:italic}
.ticket .n{font:700 44px/1 system-ui,sans-serif;color:var(--gold);margin-top:14px}
.ticket .nl{font:12px system-ui,sans-serif;color:var(--dim);letter-spacing:.12em;text-transform:uppercase}
.ways{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:34px 0 0;text-align:left}
.ways a{display:block;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:14px 16px;color:inherit;text-decoration:none;font:14px/1.4 system-ui,sans-serif}
.ways a:hover{border-color:var(--gold)}
.ways b{display:block;color:var(--gold);font-size:15px;margin-bottom:2px}
h2{font:600 12px system-ui,sans-serif;letter-spacing:.22em;color:var(--dim);text-transform:uppercase;margin:40px 0 10px}
.latest a{color:var(--ink)}
.latest li{list-style:none;margin:6px 0}
.latest ul{padding:0;margin:0}
footer{color:var(--dim);font:12px system-ui,sans-serif;margin-top:40px}
</style></head>
<body><div class="curtain"></div>
<main>
  <div class="kicker">Now Showing · a Henrik Gjerning data picture</div>
  <h1 id="h">Not on the programme</h1>
  <p class="lead" id="lead">This page isn't showing. The link may be mistyped, or the film has moved to another hall.</p>
  <div class="ticket" id="ticket" hidden></div>
  <div class="ways">
    <a href="__BASE__"><b>The cinema</b>Every premiere so far, with its verdict</a>
    <a href="__BASE__map/tree/?utm_campaign=404"><b>Pick your question</b>The tree: start from what you want to know</a>
    <a href="__BASE__map/period/?utm_campaign=404"><b>Guess the period</b>One year of numbers: which decade is it?</a>
    <a href="__BASE__map/game/?utm_campaign=404"><b>Where does it land?</b>19 famous rules, 6 markets: place your bets</a>
  </div>
  <div class="latest"><h2>Latest premieres</h2><ul id="latest"></ul></div>
  <footer>Pre-registered tests of investment ideas, published whatever the verdict. Not investment advice.</footer>
</main>
<script>
const S = __DATA__;
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const today = new Date().toISOString().slice(0, 10);
const seg = location.pathname.replace(/^\\/now-showing\\//, "").split("/").filter(Boolean)[0] || "";
const e = S[seg.toLowerCase()];
if (e && e.iso > today) {
  const days = Math.ceil((new Date(e.iso + "T00:00:00Z") - new Date(today + "T00:00:00Z")) / 864e5);
  document.title = e.title + " · coming soon · Now Showing";
  document.getElementById("h").textContent = "Not open yet";
  document.getElementById("lead").textContent = "You found a film before its premiere. The test is signed; the verdict is under lock until opening night.";
  const t = document.getElementById("ticket"); t.hidden = false;
  t.innerHTML = `<div class="d">${e.no ? (e.kind === "Song" ? "Track" : "Feature") + " No. " + e.no + " · " : ""}Premieres ${esc(e.lab)}</div>
    <div class="t">${esc(e.title)}</div><div class="q">${esc(e.q)}</div>
    <div class="n">${days}</div><div class="nl">${days === 1 ? "day" : "days"} to go</div>`;
}
const latest = Object.entries(S).filter(([, v]) => v.no && v.iso <= today).sort((a, b) => b[1].iso.localeCompare(a[1].iso)).slice(0, 3);
document.getElementById("latest").innerHTML = latest.map(([k, v]) =>
  `<li><a href="__BASE__${k}/?utm_campaign=404">No. ${v.no} ${esc(v.title)}</a> <span style="color:var(--dim)">· ${esc(v.lab)} · ${esc(v.q)}</span></li>`).join("");
</script>
</body></html>
"""


def main():
    t0 = time.time()
    E = entries()
    data = json.dumps(E, ensure_ascii=False, sort_keys=True)
    page = PAGE.replace("__DATA__", data).replace("__BASE__", BASE)
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(page)
    print(f"{time.strftime('%H:%M:%S')} 404.html written: {len(E)} titles in the schedule ({time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
