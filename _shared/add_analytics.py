# -*- coding: utf-8 -*-
"""Add the GoatCounter page counter to every published HTML page in now-showing.

Run before each push:  python _shared/add_analytics.py
Idempotent: pages that already carry the counter are left alone, so rebuilt pages
(whose builders do not add it) simply get it back. LinkedIn teaser/card pages are
skipped because they are rendered to images/PDFs, not published as pages.
Counter: https://hgjerning.goatcounter.com (no cookies, no personal data).
31 Dec 2026: pages that link to a .pdf file also get one line that counts clicks on those links as the event
pdf-<folder>. Files are read and written with their own line ends, so nothing else on a page changes.
"""
import os
import re
import sys
import time

CODE = "hgjerning"
MARK = "<!-- goatcounter -->"
TAG = (MARK + f'<script data-goatcounter="https://{CODE}.goatcounter.com/count" '
       'async src="https://gc.zgo.at/count.js"></script>')
PDF_MARK = "<!-- pdfcount -->"
PDF_TAG = (PDF_MARK + "<script>" + r"""(function(){function f(e){try{if(e.type=='auxclick'&&e.button!=1)return;var a=e.target.closest&&e.target.closest('a[href]');if(!a||!/\.pdf$/i.test(a.pathname))return;var p=a.pathname.split('/').filter(Boolean),n=p.pop(),d=p.pop();if(d=='article'||d=='linkedin')d=p.pop();if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'pdf-'+(d||n),title:'PDF: '+n,event:true})}catch(x){}}document.addEventListener('click',f);document.addEventListener('auxclick',f)})()""" + "</script><!-- /pdfcount -->")
PDF_LINK = re.compile(r"""<a\s[^>]*href\s*=\s*["']?[^"'\s>]+\.pdf(?=["'\s>?#])""", re.I)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "linkedin", "__pycache__"}


def add_pdf_count(s):
    """The PDF click counter, once, just before the last </body> (at the end if there is none)."""
    if PDF_MARK in s or not PDF_LINK.search(s):
        return s
    nl = "\r\n" if "\r\n" in s else "\n"
    i = s.lower().rfind("</body>")
    if i < 0:
        return s + ("" if s.endswith("\n") else nl) + PDF_TAG + nl
    return s[:i] + ("" if s[:i].endswith("\n") else nl) + PDF_TAG + nl + s[i:]


def main():
    t0 = time.time(); added = kept = nohead = pdf = 0
    print(f"{time.strftime('%H:%M:%S')} scanning {ROOT}")
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if not f.endswith(".html") or ".bak" in f:
                continue
            p = os.path.join(d, f)
            with open(p, encoding="utf-8", newline="") as fh:
                old = s = fh.read()
            if MARK in s:
                kept += 1
            else:
                i = s.lower().find("</head>")
                if i < 0:
                    nohead += 1; print("  no </head>, skipped:", os.path.relpath(p, ROOT))
                else:
                    s = s[:i] + TAG + s[i:]; added += 1
            t = add_pdf_count(s)
            if t != s:
                pdf += 1; s = t
            if s != old:
                with open(p, "w", encoding="utf-8", newline="") as fh:
                    fh.write(s)
    print(f"{time.strftime('%H:%M:%S')} done in {time.time() - t0:.1f}s: added {added}, already had it {kept}, "
          f"skipped {nohead}, PDF counter added {pdf}")


if __name__ == "__main__":
    sys.exit(main())
