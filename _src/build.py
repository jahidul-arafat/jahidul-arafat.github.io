"""Builds the site. Edit the text in content.py, then run: python3 _src/build.py"""
import hashlib
import html
import re
from pathlib import Path

from content import (ABOUT_LEAD, CASES, CITY, CITY_DECISIONS, CITY_TEXT, CODECITE, CONTACT, FELLOWSHIP, OUTSIDE, OUTSIDE_LEAD, EARLIER_PAPERS, ECO, EDUCATION, GUARD, IMPACT, IMPACT_TEXT, INSIDE, INTRO, MODELS, OTHER,
                     PAPERS, PRIVACY, PRIVACY_REST, QUANT, RACE, REPOS, RESEARCH, RULES, SEARCH, SELECTED, SKILLS, SKIN, STORY, TAGLINE, TALKS, USEFUL, USEFUL_LEAD, VALUE, WORK_LEAD, WORK_TEXT)

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jahidul-arafat.github.io/"
PAGES = [("projects.html", "Work"), ("advising.html", "Advising"), ("research.html", "Research"), ("about.html", "About")]
# Earlier addresses that may stand in a resume: old page, new page
MOVED = [("architecture.html", "projects.html"), ("experience.html", "about.html")]


def t(s):
    """Escape text, then apply **bold** and [label](url)."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\b(e-\w+)", r'<span class="nb">\1</span>', s)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)


def prose(items):
    return '<div class="prose">' + "".join(f"<p>{t(i)}</p>" for i in items) + "</div>"


def ul(items):
    return "<ul>" + "".join(f"<li>{t(i)}</li>" for i in items) + "</ul>"


# Runs before the first paint, so a visitor who chose the dark look never sees the light one flash.
EARLY = 'document.documentElement.classList.add("js");try{if(localStorage.getItem("look")==="dark")document.documentElement.dataset.look="dark"}catch{}'



def version(name):
    """Short content hash, so browsers fetch the style and script again when they change."""
    return hashlib.sha1((ROOT / name).read_bytes()).hexdigest()[:8]


def topic(tid, menu, title, plain, body, more="", label="Method and data", source=""):
    """One entry in the list on the left. With JavaScript, only the chosen topic is shown; without it, all topics follow each other."""
    more = f"<details><summary>{label}</summary><div>{more}</div></details>" if more else ""
    source = f'<p class="src">{t(source)}</p>' if source else ""
    lead = f"<p>{t(plain)}</p>" if plain else ""
    return dict(id=tid, menu=menu, html=f'<section class="topic" id="{tid}"><header><h1>{t(title)}</h1>{lead}</header>{body}{source}{more}</section>')


BUILT = []


def page(name, title, desc, topics, head=""):
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == name else ""}>{n}</a>' for f, n in PAGES)
    canon = SITE + ("" if name == "index.html" else name)
    if name == "index.html":
        body = f'<main id="main" class="wrap home">{topics}</main>'
    else:
        area = next(n for f, n in PAGES if f == name)
        items = "".join(f'<a href="#{x["id"]}">{html.escape(x["menu"])}</a>' for x in topics)
        body = f'<div class="wrap cols"><nav class="list" aria-label="{area}">{items}</nav>\n<main id="main">\n' + "\n".join(x["html"] for x in topics) + "\n</main></div>"
        BUILT.append(len(topics))
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<link rel="canonical" href="{canon}">
<script>{EARLY}</script>
<link rel="stylesheet" href="style.css?v={version("style.css")}">
<script src="site.js?v={version("site.js")}" defer></script>
{head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="index.html">Jahidul Arafat</a><nav aria-label="Main">{nav}</nav></div></header>
{body}
<footer><div class="wrap"><p class="links">{LINKS}</p><button class="look" type="button" hidden>Dark theme</button></div></footer>
</body>
</html>
"""
    (ROOT / name).write_text(out)


# ---- Figures and tables: plain HTML that reads without JavaScript ----
def tip(value, label):
    return f'tabindex="0" data-v="{html.escape(value)}" data-l="{html.escape(label)}"'


def table(cols, body, cls=""):
    head = "".join(f"<th scope=col>{t(c)}</th>" for c in cols)
    trs = "".join("<tr>" + "".join((f"<th scope=row>{t(str(c))}</th>" if i == 0 else f'<td data-c="{html.escape(cols[i])}">{t(str(c))}</td>') for i, c in enumerate(r)) + "</tr>" for r in body)
    return f'<div class="scroll"><table{f' class="{cls}"' if cls else ""}><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>'


def tabs(label, panels):
    return f'<div class="tabs" data-tabs="{html.escape(label)}">' + "".join(f'<div class="panel" data-name="{html.escape(n)}"><p class="pname">{t(n)}</p>{b}</div>' for n, b in panels) + "</div>"


def bars(items, top, note="", unit=""):
    """items: (label, small label, value, text, strong?)"""
    out = ""
    for a, b, v, txt, strong in items:
        small = f"<small>{t(b)}</small>" if b else ""
        out += (f'<li {tip(txt, a + (", " + b if b else ""))}{" class=hi" if strong else ""}><span class="bl">{t(a)}{small}</span>'
                f'<span class="bt"><i style="width:{100 * v / top:.2f}%"></i></span><span class="bv">{t(txt)}</span></li>')
    return (f'<p class="unit">{t(note)}</p>' if note else "") + f'<ul class="bars">{out}</ul>'


def flow(lanes, steps, label="Illustration, not live data", side=""):
    """Boxes in lanes with numbered steps below. site.js draws the lines and marks the path of the chosen step."""
    cols = ""
    for name, kind, nodes in lanes:
        boxes = "".join(f'<div class="node" data-n="{i}"><b>{t(a)}</b>{f"<small>{t(b)}</small>" if b else ""}</div>' for i, a, b in nodes)
        cols += f'<div class="lane k-{kind}"><h3>{t(name)}</h3><div class="nodes{" many" if len(nodes) > 4 and len(lanes) < 5 else ""}">{boxes}</div></div>'
    says = "".join(f'<li data-go="{html.escape(p)}"{f" data-tone={tone}" if tone else ""}>{t(text)}</li>' for p, text, tone in steps)
    return (f'<div class="flowbox" data-flow><figure><div class="lanes" style="--cols:{len(lanes)}">{cols}</div><figcaption>{label}</figcaption></figure>'
            f'<div class="under{" two" if side else ""}"><div class="steps"><h2>How it works</h2><ol>{says}</ol></div>{side}</div></div>')


def flow_tabs(label, items):
    return tabs(label, [(n, flow(lanes, steps)) for n, lanes, steps in items])


def impact():
    body = [(f"**{name}**" if not k else "", *row) for name, _, items in IMPACT for k, row in enumerate(items)]
    what = [(name, text) for name, text, _ in IMPACT]
    return tabs("Choose a view", [("Before and after", table(["Area", "Measure", "Before", "After", "Change", "Basis"], body, "text figures")), ("What was built", rows(what))])


def inside():
    return table(["Stage", "What happens", "The question it raises", "What I do about it"], [(f"{n}", what, q, do) for n, what, q, do in INSIDE], "text stages")


def shrink():
    rows = ""
    for name, bits, note in (("16-bit", 16, "the original"), ("FP8", 8, "half the memory"), ("4-bit AWQ", 4, "a quarter of the memory")):
        cells = "".join("<i></i>" for _ in range(bits))
        rows += f'<li><span class="bl">{name}<small>{note}</small></span><span class="bits">{cells}</span><span class="bt"><i style="width:{bits * 100 // 16}%"></i></span></li>'
    return f'<p class="unit">One number inside the model, and the GPU memory its weights need</p><ul class="shrink">{rows}</ul><p>Smaller numbers leave room for longer texts and more users on the same GPU. The price can be quality, so every model has to be tested again after shrinking.</p>'


def eco():
    def view(ix, note, fmt):
        items = sorted(ECO, key=lambda e: -e[ix])
        top = items[0][ix]
        return bars([(e[0], "", e[ix], fmt(e[ix]), e[0].startswith("Maven")) for e in items], top, note)
    x = lambda v: f"{v:g}"
    return tabs("Choose a measure", [
        ("Average", view(2, "Hidden packages for each package you choose, average project", x)),
        ("Typical project", view(1, "Hidden packages for each package you choose, middle project (median)", x)),
        ("Highest", view(3, "Hidden packages for each package you choose, highest ratio", x)),
        ("Total packages", view(6, "All packages in a project, average", x)),
    ])


def search():
    def v(ix, note):
        return bars([(m[0], "", m[ix], f"{m[ix]}%", m[0].startswith("Both")) for m in SEARCH], 100, note)
    return tabs("Choose a measure", [("Correct citations", v(1, "Answers whose citations match the real code")), ("Precision", v(2, "Found code that was relevant")), ("Recall", v(3, "Relevant code that was found"))])


def frame(xt, yt, xlab, ylab, inner):
    """Plot area. Ticks are (percent, text)."""
    xs = "".join(f'<span style="left:{p:.2f}%">{x}</span>' for p, x in xt)
    ys = "".join(f'<span style="bottom:{p:.2f}%">{y}</span>' for p, y in yt)
    grid = "".join(f'<i class="g" style="bottom:{p:.2f}%"></i>' for p, _ in yt)
    return f'<p class="unit">{ylab}</p><div class="xy"><div class="ya">{ys}</div><div class="plotarea">{grid}{inner}</div><div class="xa">{xs}</div></div><p class="unit xl">{xlab}</p>'


def models():
    X = lambda v: 100 * (v - 55) / 40
    Y = lambda v: 100 * v / 22
    dots = "".join(f'<span class="dot {side}" {tip(f"{h}% invented, {c}% self-cited", n)} style="left:{X(c):.2f}%;bottom:{Y(h):.2f}%"><em>{n}</em></span>' for n, c, h, side in MODELS)
    return frame([(X(v), f"{v}%") for v in (60, 70, 80, 90)], [(Y(v), f"{v}%") for v in (0, 5, 10, 15, 20)], "Answers where the model cited its source by itself", "Answers with invented content", dots)


def privacy():
    X = [4, 34.67, 65.33, 96]
    Y = lambda v: 100 * v / 50
    lines = dots = ""
    for k, (n, vs) in enumerate(PRIVACY):
        cls = "s" if k else "o"
        lines += f'<polyline class="{cls}" points="{" ".join(f"{x},{100 - Y(v):.2f}" for x, v in zip(X, vs))}"/>'
        for x, v, e in zip(X, vs, ("very light", "light", "strong", "very strong")):
            dots += f'<span class="dot {cls}" {tip(f"{v}% lost", f"{n}, {e} privacy")} style="left:{x}%;bottom:{Y(v):.2f}%"></span>'
    lab = '<em class="lab" style="right:37%;bottom:57%">Standard method</em><em class="lab b" style="right:3%;bottom:4%">With domain rules</em>'
    svg = f'<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>'
    return frame(list(zip(X, ("Very light", "Light", "Strong", "Very strong"))), [(Y(v), f"{v}%") for v in (0, 10, 20, 30, 40, 50)], "Privacy protection", "Accuracy lost to privacy protection", svg + lab + dots)


def skin():
    X = lambda v: 100 * v / 0.7
    rows = "".join(f'<li {tip(f"{a:.2f} to {b:.2f}", n)}{" class=hi" if not k else ""}><span class="bl">{n}</span><span class="db"><i style="left:{X(b):.2f}%;width:{X(a - b):.2f}%"></i>'
                   f'<b class="new" style="left:{X(b):.2f}%"></b><b style="left:{X(a):.2f}%"></b></span><span class="bv">{a:.2f} <span class="to">to</span> <b>{b:.2f}</b></span></li>' for k, (n, a, b, _) in enumerate(SKIN))
    return f'<p class="unit">Balanced accuracy, 0 to 0.7. <span class="ring"></span>known diseases <span class="ring f"></span>new diseases</p><ul class="bars wide">{rows}</ul>'


ALL = [(g, p) for g, ps in PAPERS for p in ps] + [("Earlier papers", p) for p in EARLIER_PAPERS]
SHORT = {"AI and language models": "Language models", "Software supply chains and distributed systems": "Software systems", "Federated learning, medical AI and genomics": "Health and learning", "Earlier papers": "2008 to 2019"}


def paper(p):
    link = f'<a href="{p["url"]}">{t(p["title"])}</a>' if p.get("url") else t(p["title"])
    note = f"<p>{t(p['note'])}</p>" if p.get("note") else ""
    who = t(p["authors"]).replace("Jahidul Arafat", "<strong>Jahidul Arafat</strong>")
    return f'<li><h2>{link}</h2>{note}<p class="meta">{who}. {t(p["venue"])}</p></li>'


def papers():
    groups = [(SHORT[g], f'<ol class="papers">' + "".join(paper(p) for h, p in ALL if h == g) + "</ol>") for g in SHORT]
    top = '<ol class="papers">' + "".join(paper(p) for _, p in ALL if p.get("top")) + "</ol>"
    return tabs("Choose a field", [("Selected", top)] + groups)


def rows(items):
    return f'<dl class="rows">' + "".join(f"<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>" for a, b in items) + "</dl>"


# ---- Pages ----
LD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Jahidul Arafat","url":"%s","jobTitle":"Fractional CTO and AI safety researcher","affiliation":{"@type":"CollegeOrUniversity","name":"Auburn University"},"sameAs":[%s]}</script>
""" % (SITE, ",".join(f'"{u}"' for _, u in CONTACT))
LINKS = '<a href="mailto:jahidapon@gmail.com">jahidapon@gmail.com</a>' + "".join(f'<a href="{u}">{n}</a>' for n, u in CONTACT)
intro = "".join(f"<p>{t(p)}</p>" for p in INTRO)
chosen = "".join(f'<li><h3><a href="{u}">{t(n)}</a></h3><p class="meta">{t(w)}</p><p>{t(d)}</p></li>' for n, w, d, u in SELECTED)
page("index.html", "Jahidul Arafat, fractional CTO and AI safety researcher", TAGLINE,
     f'<div class="intro"><div class="side"><img src="portrait.jpg" width="800" height="800" alt="Portrait of Jahidul Arafat"><a href="presidential-fellowship.jpg"><img src="presidential-fellowship-small.jpg" width="680" height="527" alt="Certificate, opens full screen:"> <span>Presidential Graduate Research Fellowship</span></a><p>{t(FELLOWSHIP)}</p></div><div><h1>Jahidul Arafat</h1><p class="tag">{t(TAGLINE)}</p>{intro}<p class="more"><a href="advising.html">When to call me</a><a href="about.html">The longer story</a><a href="advising.html#contact">Contact</a></p></div></div><section class="selected"><h2>Selected work</h2><ul>{chosen}</ul></section>', LD)


def decisions(items, title="Decisions and trade-offs"):
    return f"<div><h2>{title}</h2>{ul(items)}</div>"


def case(c):
    if c["id"] == "impact":
        return topic("impact", c["menu"], "AI in office work", IMPACT_TEXT[0], prose(IMPACT_TEXT[1:]) + impact(), source="Estimated means calculated from working hours. A cost without before and after values is given only as a change.")
    if c["id"] == "city":
        return topic("city", c["menu"], "AI for city services", "A city can hear about the same broken pipe forty times. Reading every report in time is more than most offices can do.", prose(CITY_TEXT) + flow(*CITY, label="A general pattern. The proposal itself is not public.", side=decisions(CITY_DECISIONS)))
    if c["id"] == "other":
        return topic("other", c["menu"], "Other work", "Work that I cannot show in detail, or that is still going on.", '<dl class="rows">' + "".join(f"<div><dt>{t(n)}<span class=meta>{y}</span></dt><dd>{t(d)}</dd></div>" for n, y, d in OTHER) + "</dl>")
    return topic(c["id"], c["menu"], c["title"], c["sum"], (f'<p class="fact">{t(c["fact"])}</p>' if c.get("fact") else "") + prose(c["story"]) + flow(c["lanes"], c["steps"], c.get("label", "A general pattern of the design"), side=decisions(c["decisions"])), source=c["result"])


page("projects.html", "Work | Jahidul Arafat", "Systems designed and led by Jahidul Arafat, told as a problem, a decision and what it cost.", [case(c) for c in CASES])


def study(key, menu, body, more="", label="Method and data", source=""):
    title, lead, text = RESEARCH[key]
    return topic(key, menu, title, lead, prose(text) + body, more, label, source)


page("research.html", "Research | Jahidul Arafat", "Research questions of Jahidul Arafat: AI safety, checked citations, software supply chains, privacy and medical AI.", [
    study("limits", "Keeping AI on its task", tabs("Choose an attack", [(n, flow(l, st)) for n, l, st in GUARD])),
    study("race", "AI on both sides", flow(*RACE)),
    study("inside", "Cost and delay inside AI", tabs("Choose a view", [("Five stages", inside()), ("12 models on one server", flow(*QUANT)), ("Smaller numbers", shrink())]),
          "<p>12 models from the Qwen, Llama, Gemma, Mistral, Phi and gpt-oss families. Most were converted to FP8 and one to 4-bit AWQ, and all were served with vLLM. Memory shares are for the weights only and follow from the number of bits. Fine-tuning covers supervised training and PPO on existing models. Measured results are not shown, because the papers are in preparation.</p>", label="Models and tools"),
    study("codecite", "Answers with sources", tabs("Choose a view", [("How it works", flow(CODECITE["lanes"], CODECITE["steps"], "The design", side=decisions(CODECITE["decisions"]))), ("Why two searches", search()),
          ("Which models invent less", "<p>Six models answered the same questions. The ones that cited sources by themselves more often also invented less. Six models show a pattern, not a cause.</p>" + models())]),
          "<p>180 questions on 30 Python repositories. Hybrid retrieval weights: 0.45 BM25, 0.55 BGE embeddings. Adding a code graph raised complete cross-file answers from 58% to 82% (p &lt; 0.001).</p>"
          + table(["Search", "Citation accuracy", "Precision", "Recall"], [(a, f"{b}%", f"{c}%", f"{d}%") for a, b, c, d in SEARCH]) + table(["Model", "Self-cited", "Invented content"], [(n, f"{c}%", f"{h}%") for n, c, h, _ in MODELS]),
          source="Sole author. [Paper](https://arxiv.org/abs/2512.12117) and [code](https://github.com/jahidul-arafat/codecite)."),
    study("hidden", "Software you did not choose", eco(),
          "<p>500 open-source projects, 50 in each of 10 ecosystems. Amplification is transitive dependencies divided by direct ones. The Maven average is 24.7 and its median 4.0. 28% of Maven projects reach 10 times or more, against 12% for npm and none for Cargo or PyPI. Maven against npm: p = 1.85 × 10<sup>-6</sup>, Cliff's delta 0.494.</p>"
          + table(["Ecosystem", "Median", "Mean", "Max", "Projects at 10x or more", "Direct packages", "All packages"], [(e[0], f"{e[1]:g}", f"{e[2]:g}", f"{e[3]:g}", f"{e[4]}%", f"{e[5]:g}", f"{e[6]:g}") for e in ECO]),
          source="Sole author. [Paper](https://arxiv.org/abs/2512.14739)."),
    study("privacy", "The cost of privacy", privacy(),
          "<p>A public production line dataset: 1.18 million samples, 968 sensor features, five simulated sites. Privacy levels are ε = 100, 10, 1 and 0.1. Values are utility loss in percent.</p>"
          + table(["Method", "ε = 100", "ε = 10", "ε = 1", "ε = 0.1"], [(n, *[f"{v}%" for v in vs]) for n, vs in PRIVACY[::-1] + PRIVACY_REST]), source="Sole author. [Paper](https://arxiv.org/abs/2512.15759)."),
    study("skin", "Medical AI", skin(),
          "<p>Known diseases: HAM10000 and ISIC 2019, eight classes. New diseases: SCIN, seven clinical groups. The gap between skin tones on DDI was 0.10 to 0.18, with 55 to 77 test images in each group.</p>"
          + table(["Model", "Known diseases", "New diseases", "Skin tone gap"], [(n, f"{a:.2f}", f"{b:.2f}", f"{g:.2f}") for n, a, b, g in SKIN]), source="Co-author. [Paper](https://arxiv.org/abs/2609.02111)."),
    topic("papers", "Papers", "Papers", f"Start with the first four. Recent papers are arXiv preprints. The full list, with more than 20 papers and 150 citations, is on [Google Scholar]({CONTACT[2][1]}).", papers()),
    topic("code", "Code", "Code", "A selection. The rest is on [GitHub](https://github.com/jahidul-arafat).", '<ul class="repos">' + "".join(
        f'<li><h2><a href="{l[0][1]}">{t(n)}</a></h2><p>{t(d)}</p><p class="meta">{" ".join(f"<a href={chr(34)}{u}{chr(34)}>{a}</a>" for a, u in l)}</p></li>' for n, d, l in REPOS) + "</ul>"),
])

page("advising.html", "Advising | Jahidul Arafat", "When to call Jahidul Arafat: AI that must be safe to release, peak load, audits, AI agents and cloud cost.", [
    topic("useful", "When to call me", "When to call me", USEFUL_LEAD, '<dl class="rows wide">' + "".join(f"<div><dt>{t(a)}</dt><dd>{t(b)} <span class=meta>{t(c)}</span></dd></div>" for a, b, c in USEFUL) + "</dl>"),
    topic("approach", "How I work with AI", "How I work with AI", WORK_LEAD, prose(WORK_TEXT) + tabs("Choose a way of working", [(n, flow(l, st, "Illustration", side=decisions(RULES, "Rules I keep"))) for n, l, st in VALUE])),
    topic("outside", "Testing an AI assistant", "Does your AI assistant stay within its job?", OUTSIDE_LEAD, prose(OUTSIDE)),
    topic("contact", "Contact", "Contact", "Tell me what you are working on and what makes it hard. One paragraph is enough.", f'<p class="mail"><a href="mailto:jahidapon@gmail.com">jahidapon@gmail.com</a></p><p class="src">Or write on <a href="{CONTACT[0][1]}">LinkedIn</a>.</p>'),
])

page("about.html", "About | Jahidul Arafat", "The background of Jahidul Arafat: roles, education, talks and skills.", [
    topic("story", "The longer story", "The longer story", ABOUT_LEAD, '<dl class="rows story">' + "".join(f"<div><dt>{y}</dt><dd><strong>{t(h)}</strong><p>{t(x)}</p></dd></div>" for y, h, x in STORY) + "</dl>", source=f"The full history is on [LinkedIn]({CONTACT[0][1]})."),
    topic("education", "Education", "Education", "", rows(EDUCATION)),
    topic("talks", "Talks and service", "Talks and service", "", rows(TALKS)),
    topic("skills", "Skills", "Skills", "", rows(SKILLS)),
])

for old, new in MOVED:
    (ROOT / old).write_text(f"""<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<title>Jahidul Arafat</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}{new}">
<script>location.replace("{new}" + location.hash)</script>
<meta http-equiv="refresh" content="1;url={new}">
<p>This page has moved to <a href="{new}">{new}</a>.</p>
</html>
""")
print("built", len(PAGES) + 1, "pages,", sum(BUILT), "topics")
