# -*- coding: utf-8 -*-
"""The Interval (added 14 Oct 2026; click mode 21 Oct 2026: an entry with "click" = {questions, answers} replaces guess/joke): per-article reader interaction from Articles/THE_INTERVAL.json.
Post: 'Guess before you scroll' after the title line; answer, joke 1 and the closing question before the link paragraph.
Article: a guess box after the byline and an interval box (joke 2) before the Verdict section, between HTML-comment markers.
Idempotent: old interval blocks are removed before new ones are added. Missing entry -> text returned unchanged."""
import json, os, re

ART = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))      # .../Articles
SRC = os.path.join(ART, "THE_INTERVAL.json")
RSRC = os.path.join(ART, "FUTURE_RESEARCH.json")
RM = re.compile(r"\n?<!-- research -->.*?<!-- /research -->\n?", re.S)
HEADS = ("Not researched here", "With more or better data", "With better analysis")
M = re.compile(r"\n?<!-- interval:(guess|joke) -->.*?<!-- /interval -->\n?", re.S)


SPSRC = os.path.join(ART, "STORM_P.json")   # one Storm P. drawing per article (14 Oct 2026)


class _M:  # 9 Nov 2026: codes moved on 8 Nov; the withdrawn ML article keeps its own entries under "A06-ML"
    def __init__(self, c): self.c = c
    def group(self, i=1): return self.c
STOP = {"the", "a", "an", "and", "of", "on", "in", "part"}


def _words(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower().replace("'", "")
    return [w for w in re.findall(r"[a-z0-9]+", s) if w not in STOP]


def _code(root):
    """Registry key for an article folder. 2 Dec 2026: matched by TITLE, because the folders were renumbered on 9 Oct 2026
    while THE_INTERVAL.json / FUTURE_RESEARCH.json keep the old codes (A10_Miracle... is key A09; key A10 is Inception).
    Score = share of the title's words found in the folder name (accents and small words ignored); best score >= 0.6
    wins. No match -> None (no interval is better than another article's)."""
    b = os.path.basename(os.path.normpath(root))
    if b.startswith("A08_Minority"): return _M("A06-ML")
    m = re.search(r"(?:^|xx_)(A\d\d)_(.*)$", b)
    if not m: return None
    fw = set(_words(m.group(2).replace("_", " "))); best = None
    for f in (SRC, RSRC):
        if not os.path.exists(f): continue
        try:
            reg = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        for k, v in reg.items():
            tw = _words(v.get("title", "")) if isinstance(v, dict) else []
            if not tw: continue
            if {w for w in tw if w.isdigit()} != {w for w in fw if w.isdigit()}:
                continue                                    # "Part 2" folder never takes the "Part 1" entry
            sc = sum(w in fw for w in tw) / len(tw)
            if sc >= 0.6 and (best is None or (sc, len(tw)) > best[1]):
                best = (k, (sc, len(tw)))
    return _M(best[0]) if best else None

def entry(root):
    m = _code(root)
    if not m or not os.path.exists(SRC): return None
    e = json.load(open(SRC, encoding="utf-8")).get(m.group(1))
    # 14 Oct 2026 13:13 (Henrik): Storm P. appears on the teaser only, never in the article -> lib10/stormp.py
    return e


def strip(text): return RM.sub("\n", M.sub("\n", text))


def research(root):
    m = _code(root)
    if not m or not os.path.exists(RSRC): return None
    return json.load(open(RSRC, encoding="utf-8")).get(m.group(1))


def research_md(r):
    out = ["<!-- research -->", "## What I would research next", ""]
    for h, k in zip(HEADS, ("not", "data", "analysis")):
        out += [f"**{h}**", ""] + [f"- {x}" for x in r.get(k, [])] + [""]
    tu = r.get("taken_up")
    if tu: out += [f"*Already taken up: {tu['by'] if isinstance(tu, dict) else tu}.*", ""]
    return "\n".join(out) + "<!-- /research -->"


def _anchor(text, html=False):
    pats = ([r"<h2[^>]*>[^<]*Reproduce", r"<h2[^>]*>[^<]*References", r"<h2[^>]*>[^<]*Code"] if html else
            [r"^## Reproduce[^\n]*$", r"^## References[^\n]*$", r"^## Code[^\n]*$"])
    for p in pats:
        m = re.search(p, text, re.M)
        if m: return m.start()
    return None


def _opts(e, sep): return sep.join(f"{'ABC'[i]}) {o}" for i, o in enumerate(e["options"]))


def blocks_md(e):
    c = e.get("click")
    if c:  # 21 Oct 2026 (Henrik): click teaser -- the post asks 2-3 questions, the article answers them; no guess, no joke, no Storm P.
        qs = " ".join(f"{i + 1}) {q}" for i, q in enumerate(c["questions"]))
        g = f"<!-- interval:guess -->\n> **The teaser asked.** {qs} *Answers at the end, before the verdict.*\n<!-- /interval -->"
        a = "\n".join(f"> {i + 1}. **{q}** {x}" for i, (q, x) in enumerate(zip(c["questions"], c["answers"])))
        j = f"<!-- interval:joke -->\n> **The teaser's questions, answered.**\n>\n{a}\n<!-- /interval -->"
        return g, j
    g = (f"<!-- interval:guess -->\n> **The Interval · guess before you read on.** {e['guess']} "
         f"{_opts(e, ' · ')}. *The answer is in the next paragraph.*\n<!-- /interval -->")
    j = f"<!-- interval:joke -->\n> **Interval.** {e['joke2']}{_stormp_md(e)}\n<!-- /interval -->"
    return g, j


def _stormp_md(e):  # optional real Storm P. drawing in the joke box (rules: 00_Planning/STORM_P_SHORTLIST.md)
    s = e.get("stormp")
    if not s: return ""
    return (f"\n>\n> ![Storm P.: {s['da']}](../figures/{s['file']})\n>\n"
            f"> *{s['da']}* ({s['en']}). Robert Storm Petersen (Storm P.), {s['year']}. {s['credit']}. {s['line']}")


def _stormp_html(root, e, html):  # embed the drawing (self-contained page) and keep it small: never dominant
    s = e.get("stormp")
    if not s: return html
    import base64
    f = os.path.join(root, "figures", s["file"])
    src = "data:image/png;base64," + base64.b64encode(open(f, "rb").read()).decode() if os.path.exists(f) else f"../figures/{s['file']}"
    html = html.replace("<blockquote>", '<blockquote style="break-inside:avoid;page-break-inside:avoid">', 1)  # never split the box across PDF pages
    return re.sub(r'<img alt="Storm P\.:([^"]*)" src="[^"]*"\s*/?>',
                  lambda m: f'<img class="stormp" alt="Storm P.:{m.group(1)}" src="{src}" style="max-height:460px;width:auto;margin:14px auto 8px">', html)


def _parts():  # INTERVAL_PARTS=research -> only the research section (for pages already live before the proofread)
    return os.environ.get("INTERVAL_PARTS", "all")


def add_to_md(root, md):
    e = entry(root) if _parts() != "research" else None
    if not e and not research(root): return md
    if not e:
        md = re.sub(r"\n{3,}", "\n\n", strip(md)); r = research(root); a = _anchor(md); blk = research_md(r)
        md = (md[:a] + blk + "\n\n" + md[a:]) if a is not None else (md.rstrip() + "\n\n" + blk + "\n")
        return re.sub(r"\n{3,}", "\n\n", md)
    md = re.sub(r"\n{3,}", "\n\n", strip(md)); g, j = blocks_md(e); lines = md.split("\n")
    at = next((i for i, l in enumerate(lines) if l.startswith("*Henrik Gjerning")), None)
    if at is None: at = next((i for i, l in enumerate(lines) if l.startswith("![")), 0)
    lines.insert(at + 1, "\n" + g + "\n")
    md = "\n".join(lines)
    v = re.search(r"^## [^\n]*Verdict[^\n]*$", md, re.M) or re.search(r"^## Reproduce[^\n]*$", md, re.M) or re.search(r"^## References[^\n]*$", md, re.M)
    md = (md[:v.start()] + j + "\n\n" + md[v.start():]) if v else (md.rstrip() + "\n\n" + j + "\n")
    r = research(root)
    if r:
        a = _anchor(md); blk = research_md(r)
        md = (md[:a] + blk + "\n\n" + md[a:]) if a is not None else (md.rstrip() + "\n\n" + blk + "\n")
    return re.sub(r"\n{3,}", "\n\n", md)


def add_to_html(root, html):
    e = entry(root) if _parts() != "research" else None
    if not e and not research(root): return html
    import markdown
    html = strip(html)
    if not e:
        r = research(root); body = research_md(r).replace("<!-- research -->", "").replace("<!-- /research -->", "")
        rh = "<!-- research -->" + markdown.markdown(body) + "<!-- /research -->"
        a = _anchor(html, html=True)
        if a is None: a = html.find("<!--contact-box-->") if "<!--contact-box-->" in html else html.rfind("</body>")
        return html[:a] + rh + html[a:]
    g, j = blocks_md(e)
    render = lambda b: re.sub(r"(<!-- interval:\w+ -->)\s*(.*?)\s*(<!-- /interval -->)", lambda m: m.group(1) + markdown.markdown(m.group(2)) + m.group(3), b, flags=re.S)
    m = re.search(r"<p><em>Henrik Gjerning.*?</p>", html, re.S) or re.search(r"<img [^>]*>(</p>)?", html)
    if m: html = html[:m.end()] + render(g) + html[m.end():]
    v = re.search(r"<h2[^>]*>[^<]*Verdict", html) or re.search(r"<h2[^>]*>[^<]*Reproduce", html) or re.search(r"<h2[^>]*>[^<]*References", html)
    if v: html = html[:v.start()] + _stormp_html(root, e, render(j)) + html[v.start():]
    r = research(root)
    if r:
        blk = research_md(r); body = blk.replace("<!-- research -->", "").replace("<!-- /research -->", "")
        rh = "<!-- research -->" + markdown.markdown(body) + "<!-- /research -->"
        a = _anchor(html, html=True)
        if a is None: a = html.find("<!--contact-box-->") if "<!--contact-box-->" in html else html.rfind("</body>")
        html = html[:a] + rh + html[a:]
    return html


def add_to_post(root, post):
    e = entry(root)
    if not e: return post
    if e.get("click"): return post   # click teaser: the post is written in full by the article's build script
    paras = post.strip("\n").split("\n\n")
    paras = [p for p in paras if not p.startswith("Guess before you scroll:") and not p.startswith("Answer: ")
             and p.strip() not in (e["joke1"], e["close"])]
    guess = f"Guess before you scroll: {e['guess']}\n" + "\n".join(f"{'ABC'[i]}) {o}" for i, o in enumerate(e["options"])) + "\nComment A, B or C. The answer is below."
    paras.insert(1, guess)
    link = next((i for i, p in enumerate(paras) if "hgjerning.github.io" in p or p.startswith("Tables, code")), len(paras) - 1)
    for p in reversed([f"Answer: {e['answer_line']}", e["joke1"], e["close"]]): paras.insert(link, p)
    return "\n\n".join(paras) + "\n"
