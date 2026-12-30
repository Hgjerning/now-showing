# -*- coding: utf-8 -*-
"""Top of the front page (30 Dec 2026: nine designs, 0 = the top used until then, 1 to 8 = new ones). Idempotent.
Reads the number in _shared/front/design.txt and puts _shared/front/<number>.js into now-showing/index.html right after
<body>, between the markers. To change it: double-click choose_front_page.bat in Project10_Articles. Runs before each push.
This week's and next week's film are filled in by the page itself from CARDS. Earlier version (four doors only):
_backups_2026-12-30w_front_designs/add_banner.py."""
import json, os, re, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONT = os.path.join(ROOT, "_shared", "front")
A, Z = "<!--front-top-->", "<!--/front-top-->"
# The private button: opening the page once with ?designs turns it on for that device, ?designs=off turns it off.
LOADER = ("<script>try{(function(){var q=location.search,L=localStorage;if(/[?&]designs=off/.test(q)){L.removeItem('nsd');L.removeItem('nsdn')}"
          "else if(/[?&]designs/.test(q))L.setItem('nsd','1');if(L.getItem('nsd'))addEventListener('DOMContentLoaded',function(){"
          "var s=document.createElement('script');s.src='_shared/front/switch.js';document.head.appendChild(s)})})()}catch(e){}</script>")

def rd(p): return open(p, encoding="utf-8").read()

def main():
    try: k = int(rd(os.path.join(FRONT, "design.txt")).strip())
    except (OSError, ValueError): k = 0
    if not os.path.isfile(os.path.join(FRONT, f"{k}.js")): k = 0
    js = rd(os.path.join(FRONT, f"{k}.js")); html = json.loads(js[js.index(",") + 1:js.rindex(")")])
    block = f'{A}<div id="front" data-live="{k}">{html}</div>{rd(os.path.join(FRONT, "fill.txt")).strip()}{LOADER}{Z}'
    p = os.path.join(ROOT, "index.html"); s = rd(p)
    if A in s: s = s[:s.index(A)] + s[s.index(Z) + len(Z):].lstrip("\n")
    s = re.sub(r"<header>.*?</header>\n?", "", s, flags=re.S)
    s = re.sub(r"<!--map-banner-->.*?<!--/map-banner-->\n?", "", s, flags=re.S)
    s = re.sub(r'document\.getElementById\("count"\)\.textContent = .*?;\n', "", s)
    i = s.find("<body>")
    if i < 0: print("no <body> in index.html, nothing done"); return 1
    i += len("<body>"); s = s[:i] + "\n" + block + "\n" + s[i:].lstrip("\n")
    open(p, "w", encoding="utf-8").write(s)
    print(time.strftime("%H:%M:%S"), f"front page: design {k} in place")
    return 0

if __name__ == "__main__":
    sys.exit(main())
