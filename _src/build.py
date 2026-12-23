"""Builds the site. Edit the text in content.py, then run: python3 _src/build.py"""
import hashlib
import html
import re
from pathlib import Path

from content import (ARCH, AREAS, ATTACKS, CERTS, CITY_DATES, CITY_LANES, CITY_STEPS, CONTACT, CUTS, EARLIER_PAPERS, ECO, EDUCATION,
                     GUARD_NODES, INSIDE, JOBS, MODELS, NUMBERS, OTHER_CUTS, PAPERS, PRIVACY, PRIVACY_REST, PROJECTS, QUESTIONS, RACE_LANES, RACE_STEPS, REPOS, SEARCH, SKILLS, SKIN,
                     TALKS, TEACHING, TEMPLATES)

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jahidul-arafat.github.io/"
PAGES = [("index.html", "Home"), ("experience.html", "Experience"), ("research.html", "Research"),
         ("architecture.html", "Architecture"), ("projects.html", "Projects"), ("about.html", "About")]
NOW = 2026.97
START, END = 2011, 2027


def t(s):
    """Escape text, then apply **bold** and [label](url)."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)


def ul(items):
    return "<ul>" + "".join(f"<li>{t(i)}</li>" for i in items) + "</ul>"


def section(title, body, sid="", intro=""):
    sid = f' id="{sid}"' if sid else ""
    intro = f"<p>{t(intro)}</p>" if intro else ""
    return f'<section{sid}><div class="wrap split"><header><h2>{t(title)}</h2>{intro}</header><div>{body}</div></div></section>'


# Runs before the first paint, so a visitor who chose the white look never sees the green one flash.
EARLY = 'try{if(localStorage.getItem("look")==="white")document.documentElement.dataset.look="white"}catch{}'


def version(name):
    """Short content hash, so browsers fetch the style and script again when they change."""
    return hashlib.sha1((ROOT / name).read_bytes()).hexdigest()[:8]


def page(name, title, desc, body, head=""):
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == name else ""}>{n}</a>' for f, n in PAGES)
    links = "".join(f'<a href="{u}">{n}</a>' for n, u in CONTACT)
    canon = SITE + ("" if name == "index.html" else name)
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="Personal website of Jahidul Arafat, technology leader and AI safety researcher: experience, research papers, architecture designs, projects and credentials. Dark green layout with a white option and interactive figures.">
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
<div class="top"><div class="wrap"><a class="brand" href="index.html">Jahidul Arafat</a><button class="look" type="button">White</button><button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Main">{nav}</nav></div></div>
<main id="main">
{body}
</main>
<footer><div class="wrap"><p class="mail"><a href="mailto:jahidapon@gmail.com">jahidapon@gmail.com</a></p><p class="links">{links}</p></div></footer>
</body>
</html>
"""
    (ROOT / name).write_text(out)


def intro(title, text):
    return f'<div class="lead"><div class="wrap"><h1>{title}</h1><p>{t(text)}</p></div></div>'


# ---- Figures: plain HTML that reads without JavaScript; site.js adds switching, stepping and tooltips ----

def tip(value, label):
    return f'tabindex="0" data-v="{html.escape(value)}" data-l="{html.escape(label)}"'


def table(cols, body):
    head = "".join(f"<th scope=col>{t(c)}</th>" for c in cols)
    trs = "".join("<tr>" + "".join((f"<th scope=row>{t(str(c))}</th>" if i == 0 else f"<td>{t(str(c))}</td>") for i, c in enumerate(r)) + "</tr>" for r in body)
    return f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>'


def figure(fid, title, plain, chart, more="", label="For researchers: method and data", tag="h3", source=""):
    more = f"<details><summary>{label}</summary><div>{more}</div></details>" if more else ""
    source = f'<p class="src">{t(source)}</p>' if source else ""
    return f'<figure class="fig{" full" if tag == "h2" else ""}" id="{fid}"><figcaption><{tag}>{t(title)}</{tag}><p>{t(plain)}</p></figcaption><div class="chart">{chart}</div>{source}{more}</figure>'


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


def timeline():
    def pct(y):
        return round(100 * (y - START) / (END - START), 2)
    rows = ""
    for j in JOBS:
        end = j["to"] or NOW
        rows += (f'<li><a href="experience.html#{j["id"]}"><span class="who"><strong>{t(j["short"])}</strong> {t(j["short_role"])}</span>'
                 f'<span class="track"><i style="left:{pct(j["from"])}%;width:{pct(end) - pct(j["from"]):.2f}%"'
                 f'{" class=now" if not j["to"] else ""}></i></span><span class="when">{j["years"]}</span></a></li>')
    return f'<ol class="time">{rows}</ol>'


def cuts():
    a = "".join(f'<li {tip(f"{b} to {c}", f"{n}, {w}: {p}% less time")}><span class="bl">{n}<small>{w}</small></span><span class="bt was"><i style="width:{100 - p}%"></i></span>'
                f'<span class="bv">{b} <span class="to">to</span> <b>{c}</b></span></li>' for n, w, b, c, p in CUTS)
    first = f'<p class="unit"><span class="key was"></span>time before <span class="key"></span>time after</p><ul class="bars wide">{a}</ul>'
    return tabs("Choose a view", [("Time saved", first), ("Other reductions", bars([(n, w, v, f"{v}%", True) for n, w, v in OTHER_CUTS], 100, "Reduction, in percent"))])


def matrix():
    head = "".join(f"<span>{a}</span>" for a in AREAS)
    rows = ""
    for n, yrs, status, areas, text in PROJECTS:
        has = areas.split(", ")
        dots = "".join(f'<span class="{"on" if a in has else "off"}"><i></i><span class="vh">{a if a in has else ""}</span></span>' for a in AREAS)
        rows += (f'<details data-areas="{areas}"><summary><b>{t(n)}</b>{dots}</summary><div><p>{t(text)}</p><p class="meta">{yrs}. {status}.</p></div></details>')
    return f'<div class="matrix" data-filter="{"|".join(AREAS)}"><div class="mh" aria-hidden="true"><span></span>{head}</div>{rows}</div>'


def swim(names, steps):
    n, m = len(steps), len(names)
    pts = " ".join(f"{(i + .5) * 100 / n:.1f},{(s[0] + .5) * 100 / m:.2f}" for i, s in enumerate(steps))
    lanes = "".join(f"<span>{x}</span>" for x in names)
    dots = "".join(f'<button type="button" style="left:{(i + .5) * 100 / n:.1f}%;top:{(s[0] + .5) * 100 / m:.2f}%"><b>{i + 1}</b><span>{s[1]}</span></button>' for i, s in enumerate(steps))
    notes = "".join(f"<li><strong>{i + 1}. {s[1]}</strong> ({names[s[0]]}). {t(s[2])}</li>" for i, s in enumerate(steps))
    return (f'<div class="swim" data-steps style="--n:{m}"><div class="lanes">{lanes}</div><div class="plot"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polyline points="{pts}"/></svg>{dots}</div>'
            f'<ol class="notes">{notes}</ol></div>')


def city():
    dates = "".join(f'<li{" class=done" if d else ""}><b>{a}</b><span>{b}</span></li>' for a, b, d in CITY_DATES)
    return swim(CITY_LANES, CITY_STEPS) + f'<h4>Where the proposal stands</h4><ol class="dates">{dates}</ol>'


def inside():
    steps = "".join(f'<li><button type="button"><b>{i + 1}</b><span>{s[0]}</span></button></li>' for i, s in enumerate(INSIDE))
    notes = "".join(f'<li><p><strong>{i + 1}. {n}.</strong> {t(what)}</p><dl><dt>The question it raises</dt><dd class="q">{t(q)}</dd><dt>What I do here</dt><dd>{t(do)}</dd></dl></li>' for i, (n, what, q, do) in enumerate(INSIDE))
    return f'<div data-steps><ol class="pipe">{steps}</ol><ol class="notes tall">{notes}</ol></div>'


def questions():
    out = ""
    for k, (q, a, where) in enumerate(QUESTIONS):
        w = "".join(f"<li><b>{t(o)}</b> {t(x)}</li>" for o, x in where)
        out += f'<details name="q"{" open" if not k else ""}><summary>{t(q)}</summary><div><p>{t(a)}</p><ul class="where">{w}</ul></div></details>'
    return f'<div class="ask">{out}</div>'


def guard():
    panels = []
    for n, hit, text in ATTACKS:
        nodes = "".join(f'<li{" class=hit" if i in hit else ""}>{x}</li>' for i, x in enumerate(GUARD_NODES))
        panels.append((n, f'<ol class="chain">{nodes}</ol><p class="say">{t(text)}</p>'))
    return tabs("Choose an attack", panels) + '<p class="unit"><span class="key"></span>where this attack presses</p>'


def eco():
    def view(ix, note, fmt):
        items = sorted(ECO, key=lambda e: -e[ix])
        top = items[0][ix]
        return bars([(e[0], "", e[ix], fmt(e[ix]), e[0].startswith("Maven")) for e in items], top, note)
    x = lambda v: f"{v:g}"
    return tabs("Choose a measure", [
        ("Average", view(2, "Hidden packages for each package you choose, average project", x)),
        ("Typical project", view(1, "Hidden packages for each package you choose, middle project (median)", x)),
        ("Worst case", view(3, "Hidden packages for each package you choose, largest project", x)),
        ("Total packages", view(6, "All packages in a project, average", x)),
    ])


def waffle():
    cells = "".join(f'<i{" class=on" if k < 7 else ""}></i>' for k in range(100))
    return f'<div class="waffle"><div class="cells" role="img" aria-label="About 7 of 100 squares are black">{cells}</div><p><b class="big">7.3%</b> of reported indirect vulnerabilities can really be exploited. <span class="unit">Each square is 1 in 100.</span></p></div>'


def search():
    def v(ix, note):
        return bars([(m[0], "", m[ix], f"{m[ix]}%", m[0].startswith("Both")) for m in SEARCH], 100, note)
    return tabs("Choose a measure", [("Correct citations", v(1, "Answers whose citations match the real code")), ("Precision", v(2, "Found code that was relevant")), ("Recall", v(3, "Relevant code that was found"))])


def frame(xt, yt, xlab, ylab, inner):
    """Plot area. Ticks are (percent, text)."""
    xs = "".join(f'<span style="left:{p:.2f}%">{x}</span>' for p, x in xt)
    ys = "".join(f'<span style="bottom:{p:.2f}%">{y}</span>' for p, y in yt)
    grid = "".join(f'<i class="g" style="bottom:{p:.2f}%"></i>' for p, _ in yt)
    return f'<p class="unit">{ylab}</p><div class="xy"><div class="ya">{ys}</div><div class="area">{grid}{inner}</div><div class="xa">{xs}</div></div><p class="unit xl">{xlab}</p>'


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
    lab = '<em class="lab" style="left:34%;bottom:62%">Standard method</em><em class="lab b" style="right:0;bottom:3%">With domain rules</em>'
    svg = f'<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>'
    return frame(list(zip(X, ("Very light", "Light", "Strong", "Very strong"))), [(Y(v), f"{v}%") for v in (0, 10, 20, 30, 40, 50)], "Privacy protection", "Accuracy lost to privacy protection", svg + lab + dots)


def skin():
    X = lambda v: 100 * v / 0.7
    rows = "".join(f'<li {tip(f"{a:.2f} to {b:.2f}", n)}{" class=hi" if not k else ""}><span class="bl">{n}</span><span class="db"><i style="left:{X(b):.2f}%;width:{X(a - b):.2f}%"></i>'
                   f'<b class="new" style="left:{X(b):.2f}%"></b><b style="left:{X(a):.2f}%"></b></span><span class="bv">{a:.2f} <span class="to">to</span> <b>{b:.2f}</b></span></li>' for k, (n, a, b, _) in enumerate(SKIN))
    return f'<p class="unit">Balanced accuracy, 0 to 0.7. <span class="ring"></span>known diseases <span class="ring f"></span>new diseases</p><ul class="bars wide">{rows}</ul>'


ALL = [(g, p) for g, ps in PAPERS for p in ps] + [("Earlier papers", p) for p in EARLIER_PAPERS]
SHORT = {"AI and language models": "AI", "Software supply chains and distributed systems": "Software systems", "Federated learning, medical AI and genomics": "Health and learning", "Earlier papers": "Earlier"}


def year(p):
    return int(re.findall(r"\b20[0-2]\d\b", p["venue"])[-1])


def per_year():
    n = {}
    for _, p in ALL:
        n[year(p)] = n.get(year(p), 0) + 1
    top = max(n.values())
    cols = "".join(f'<span {tip(f"{n.get(y, 0)} papers", str(y)) if y in n else ""}><b>{n.get(y, "")}</b><i style="height:{100 * n.get(y, 0) / top:.1f}%"></i><small>{y if y in (2008, 2013, 2019, 2025) else ""}</small></span>' for y in range(2008, 2027))
    return f'<p class="unit">Papers on this page, by year</p><div class="cols19">{cols}</div>'


def job(j):
    groups = "".join((f"<h4>{t(h)}</h4>" if h else "") + ul(b) for h, b in j["work"])
    roles = "".join(f"<p class=role>{t(r)}</p>" for r in j["roles"])
    st = "".join(f"<div><dt>{t(b)}</dt><dd>{t(a)}</dd></div>" for a, b in j["stats"])
    st = f'<dl class="stats">{st}</dl>' if st else ""
    return (f'<article class="job" id="{j["id"]}"><header><h2>{t(j["org"])}</h2>{roles}'
            f'<p class="meta">{j["dates"]}<br>{t(j["place"])}</p></header><div>'
            f'<p class="scope">{t(j["scope"])}</p>{st}<details><summary>Everything I did here</summary><div>{groups}</div></details></div></article>')


def layers(rows):
    out = ""
    for i, r in enumerate(rows):
        if i:
            out += f'<div class="flow"><span>{t(r[2]) if len(r) > 2 else ""}</span></div>'
        boxes = "".join(f"<div><b>{t(a)}</b><small>{t(b)}</small></div>" for a, b in r[1])
        out += f'<div class="layer"><h4>{t(r[0])}</h4><div class="boxes">{boxes}</div></div>'
    return f'<div class="diagram" data-walk>{out}</div>'


def arch(a):
    return (f'<article class="design" id="{a["id"]}"><div class="wrap"><h2>{t(a["title"])}</h2>'
            f'<p class="sum">{t(a["sum"])}</p>{layers(a["layers"])}'
            f'<div class="cols"><div><h3>Problem</h3><p>{t(a["problem"])}</p></div>'
            f'<div><h3>Role and result</h3><p>{t(a["result"])}</p></div></div>'
            f'<details><summary>Design decisions</summary><div>{ul(a["decisions"])}</div></details></div></article>')


def paper(g, p):
    link = f'<a href="{p["url"]}">{t(p["title"])}</a>' if p.get("url") else t(p["title"])
    note = f"<p>{t(p['note'])}</p>" if p.get("note") else ""
    who = t(p["authors"]).replace("Jahidul Arafat", "<strong>Jahidul Arafat</strong>")
    return f'<li data-areas="{SHORT[g]}"><h3>{link}</h3>{note}<p class="meta">{who}. {t(p["venue"])}</p></li>'


def rows(items):
    return '<dl class="rows">' + "".join(f"<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>" for a, b in items) + "</dl>"


def band(body, sid="", cls=""):
    return f'<section{f" id={sid}" if sid else ""}{f" class={cls}" if cls else ""}><div class="wrap">{body}</div></section>'


F_CUTS = figure("results", "Work that got faster", "The same work, before and after I changed how it was done.", cuts(), tag="h2")
F_ECO = figure("hidden", "One package can bring in 25 more", "Software is built from packages, and each one quietly brings others. I measured 500 projects. Java's Maven brings in the most, not npm.", eco(),
    "<p>500 open-source projects, 50 in each of 10 ecosystems. Amplification is transitive dependencies divided by direct ones. A few very large projects pull the Maven average (24.7) far above its median (4.0), so read both. 28% of Maven projects reach 10 times or more, against 12% for npm and none for Cargo or PyPI. Maven against npm: p = 1.85 × 10<sup>-6</sup>, Cliff's delta 0.494.</p>"
    + table(["Ecosystem", "Median", "Mean", "Max", "Projects at 10x or more", "Direct packages", "All packages"], [(e[0], f"{e[1]:g}", f"{e[2]:g}", f"{e[3]:g}", f"{e[4]}%", f"{e[5]:g}", f"{e[6]:g}") for e in ECO]),
    source="Sole author. [arXiv:2512.14739](https://arxiv.org/abs/2512.14739)")
F_CITY = lambda tag="h3": figure("cities", "Cities Deliver: AI for public services", "I was lead AI solution architect for a proposal to this program, funded by The Rockefeller Foundation and OpenAI Foundation. Orange BD is the technical partner. The main idea: AI sorts, people decide.", city(),
    source="The figure is a general pattern; the proposal itself is not public. It has been submitted and is not an award. Dates are from the [program page](https://www.rockefellerfoundation.org/cities-deliver-ai-solutions-for-public-services/).", tag=tag)

F_ASK = figure("questions", "Six questions leaders ask about AI and cloud", "My answers, and where I have done the work: in research, and in production at Orange BD, Oracle and bKash.", questions(), tag="h2")
F_LIMITS = lambda tag="h3": figure("limits", "Where an AI application gets attacked", "My PhD work asks how to keep an AI application on its job while someone tries to push it off.", guard(),
    "<p>Attacks are studied in fixed and adaptive form, on open-weight models that I quantize and serve on a university GPU server. The figure explains the problem and shows no results, because the papers are still in preparation.</p>", label="For researchers: status", tag=tag)

# Home
LD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Jahidul Arafat","url":"%s","jobTitle":"Chief Technology Advisor (Fractional CTO)","worksFor":{"@type":"Organization","name":"Orange Business Development Ltd."},"affiliation":{"@type":"CollegeOrUniversity","name":"Auburn University"},"sameAs":[%s]}</script>
""" % (SITE, ",".join(f'"{u}"' for _, u in CONTACT))
nums = "".join(f"<div><dt>{t(b)}</dt><dd>{t(a)}</dd></div>" for a, b in NUMBERS)
page("index.html", "Jahidul Arafat", "Technology leader in AI, security, cloud, fintech, and avatar and voice technology. Chief Technology Advisor (Fractional CTO), and Presidential Graduate Research Fellow at Auburn University, USA.",
     f"""<div class="hero"><div class="wrap"><h1>Jahidul Arafat</h1>
<p class="tag">Technology leader across AI, security, cloud, fintech, and avatar and voice technology</p>
<ul class="roles"><li><b>Chief Technology Advisor (Fractional CTO)</b>Orange Business Development Ltd.</li><li><b>PhD in AI safety, in progress</b>Auburn University, USA</li><li><b>Presidential Graduate Research Fellow and Woltosz Fellow</b>Auburn University, USA</li></ul>
<p class="links">{"".join(f'<a href="{u}">{n}</a>' for n, u in CONTACT)}<a href="mailto:jahidapon@gmail.com">Email</a></p></div></div>
<div class="wrap"><p class="motto">I take new technology from research to secure systems in production.</p><dl class="nums">{nums}</dl></div>"""
     + band(F_ASK) + band(F_LIMITS("h2") + '<p class="next"><a href="research.html">See all research</a></p>', cls="dark") + band(F_CUTS) + band(F_CITY("h2") + '<p class="next"><a href="projects.html">See all major projects</a></p>')
     + band(f'<figure class="fig full"><figcaption><h2>Career</h2><p>Tap a row to read more.</p></figcaption><div class="chart">{timeline()}</div></figure>'), LD)

# Experience
page("experience.html", "Experience | Jahidul Arafat", "Work history of Jahidul Arafat: Orange Business Development, Auburn University, Oracle, bKash, Harris Web Works and university teaching.",
     intro("Experience", "Leading people and building systems since 2011. The main numbers come first; open a job for the rest.")
     + f'<div class="wrap">{"".join(job(j) for j in JOBS)}</div>')

# Research
body = intro("Research", "How do we keep AI inside safe limits? And where does risk hide in the software around it?")
body += band('<h2>AI safety</h2>' + F_LIMITS()
    + figure("race", "The AI arms race", "Attackers and defenders both use AI, and each move brings an answer. I did research on this race for a proposal that a consortium of universities and AI organizations submitted to the U.S. National Science Foundation.", swim(RACE_LANES, RACE_STEPS),
             source="A general view of the problem. The proposal is submitted; it is not an award. Consortium sites: [Alabama AI](https://alabama-ai.org/) and [Alabama SI](https://alabama-si.org/).")
    + figure("inside", "Inside a language model", "Five steps from question to answer. Each one raises a question that matters in production.", inside(),
             "<p>12 models from the Qwen, Llama, Gemma, Mistral, Phi and gpt-oss families, quantized to FP8 or 4-bit AWQ and served with vLLM on one GPU. Tensor-level work in PyTorch covers logits, gradients and KV-cache memory. Fine-tuning covers supervised training and PPO on existing models.</p>", label="For researchers: models and tools")
    + figure("codecite", "Two ways of searching beat one", "CodeCite answers questions about code and shows the exact lines. Searching by keyword and by meaning together gave correct citations 92% of the time.", search(),
             "<p>180 questions on 30 Python repositories. Hybrid retrieval weights: 0.45 BM25, 0.55 BGE embeddings. Adding a code graph raised complete cross-file answers from 58% to 82% (p &lt; 0.001).</p>"
             + table(["Search", "Citation accuracy", "Precision", "Recall"], [(a, f"{b}%", f"{c}%", f"{d}%") for a, b, c, d in SEARCH]), source="Sole author. [arXiv:2512.12117](https://arxiv.org/abs/2512.12117), [code](https://github.com/jahidul-arafat/codecite)")
    + figure("honest", "Models that cite their source invent less", "Six language models answered the same questions. The more often a model cited its source, the less it made up.", models(),
             "<p>Correlation between self-citation and hallucination: r = -0.72 (p &lt; 0.01), over six open-weight models.</p>" + table(["Model", "Self-cited", "Invented content"], [(n, f"{c}%", f"{h}%") for n, c, h, _ in MODELS]), source="Same study. [arXiv:2512.12117](https://arxiv.org/abs/2512.12117)"), "ai")
body += band('<h2>Hidden risk in software</h2>' + F_ECO
    + figure("real", "Most reported risks cannot be used by an attacker", "Teams drown in security alerts. Tracing which code really runs shows what to fix first.", waffle(),
             "<p>Call-graph reachability analysis of transitive vulnerabilities, part of my work on software dependencies.</p>", label="For researchers: scope"), "software")
body += band('<h2>Learning without sharing private data</h2>' + figure("privacy", "Domain rules cut the price of privacy", "Hospitals or factories can train one model without sharing data, but stronger privacy costs accuracy. Adding expert rules cut that loss by about half or more.", privacy(),
             "<p>Bosch production line data: 1.18 million samples, 968 sensor features. The five sites are simulated by splitting one public dataset, so a test on truly separate sites is still needed. Privacy levels are ε = 100, 10, 1 and 0.1. Values are utility loss in percent.</p>"
             + table(["Method", "ε = 100", "ε = 10", "ε = 1", "ε = 0.1"], [(n, *[f"{v}%" for v in vs]) for n, vs in PRIVACY[::-1] + PRIVACY_REST]), source="Sole author. [arXiv:2512.15759](https://arxiv.org/abs/2512.15759)")
    + figure("skin", "Medical AI struggles with diseases it has not seen", "A model trained only on skin cancer lost most of its accuracy on other skin diseases. Models trained on wider data lost less.", skin(),
             "<p>Known diseases: HAM10000 and ISIC 2019, eight classes. New diseases: SCIN, seven clinical groups. The class counts differ, so compare the pattern and not the exact drop. The gap between skin tones on DDI was 0.10 to 0.18, with 55 to 77 test images in each group.</p>"
             + table(["Model", "Known diseases", "New diseases", "Skin tone gap"], [(n, f"{a:.2f}", f"{b:.2f}", f"{g:.2f}") for n, a, b, g in SKIN]), source="Co-author. [arXiv:2609.02111](https://arxiv.org/abs/2609.02111)"), "health")
plist = "".join(paper(g, p) for g, p in ALL)
body += band(f'<h2>All papers</h2><figure class="fig"><figcaption><h3>Two active periods</h3><p>20+ papers and 150+ citations on <a href="{CONTACT[2][1]}">Google Scholar</a>.</p></figcaption><div class="chart">{per_year()}</div></figure>'
             f'<ol class="papers" data-filter="{"|".join(SHORT.values())}">{plist}</ol>', "papers")
body += section("Talks and service", rows(TALKS))
page("research.html", "Research | Jahidul Arafat", "Research by Jahidul Arafat on AI safety, software supply chains and federated learning, with interactive figures.", body)

# Architecture
index = "".join(f'<a href="#{a["id"]}">{t(a["title"])}</a>' for a in ARCH)
tpl = "".join(f"<li><strong>{t(a)}</strong><br>{t(b)}</li>" for a, b in TEMPLATES)
page("architecture.html", "Architecture | Jahidul Arafat", "Architecture designs by Jahidul Arafat: grounded AI, multi-agent systems, live streaming, payments, and online stores.",
     intro("Architecture", "Five designs. Follow a request through each one, step by step. Employer work is shown as a general pattern.")
     + f'<div class="wrap"><nav class="jump" aria-label="Designs">{index}</nav></div>'
     + "".join(arch(a) for a in ARCH)
     + section("LLM training and serving templates", f'<ul class="tpl">{tpl}</ul>', intro="Eight reference designs for large language models."))

# Projects
body = intro("Projects", "The systems I designed, led or helped build, and the code I share.")
body += band(figure("map", "What each project needed", "Choose an area to filter. Tap a project to see my part in it.", matrix(), tag="h2"))
body += band(F_CITY("h2"))
for g, items in REPOS:
    body += section(g, '<ul class="repos">' + "".join(
        f'<li><h3><a href="{l[0][1]}">{t(n)}</a></h3><p>{t(d)}</p><p class="meta">{" ".join(f"<a href={chr(34)}{u}{chr(34)}>{a}</a>" for a, u in l)}</p></li>' for n, d, l in items) + "</ul>")
page("projects.html", "Projects | Jahidul Arafat", "Major projects, open-source code and live tools by Jahidul Arafat.", body)

# About
page("about.html", "About | Jahidul Arafat", "Education, fellowships, skills, teaching and certifications of Jahidul Arafat.",
     intro("About", "Engineer, architect and teacher. I lead teams, and I still design and write code myself.")
     + section("Education and fellowships", rows(EDUCATION), "education")
     + section("Skills", rows(SKILLS), "skills")
     + section("Teaching and mentoring", rows(TEACHING), "teaching")
     + section("Certifications", rows(CERTS), "certifications", "A range of years means the certificate had an end date. More are on [Credly](https://www.credly.com/users/jahidularafat)."))
print("built", len(PAGES), "pages")
