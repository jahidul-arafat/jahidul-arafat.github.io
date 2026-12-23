"""Builds the site. Edit the text in content.py, then run: python3 _src/build.py"""
import hashlib
import html
import re
from pathlib import Path

from content import (ARCH, AREAS, CERTS, CITY, CITY_DATES, CONTACT, CUTS, EARLIER_PAPERS, ECO, EDUCATION, GUARD, IMPACT, INSIDE, JOBS, MODELS, NUMBERS,
                     OTHER_CUTS, PAPERS, PRIVACY, PRIVACY_REST, PROJECTS, QUANT, QUESTIONS, RACE, REPOS, SEARCH, SKILLS, SKIN, TALKS, TEACHING, TEMPLATES, VALUE)

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jahidul-arafat.github.io/"
PAGES = [("index.html", "Start", "Who I am, and what I add to AI"), ("projects.html", "Projects", "What I built, and what changed"), ("research.html", "Research", "How AI fails, and how to keep it safe"),
         ("architecture.html", "Architecture", "Nine designs, in motion"), ("experience.html", "Experience", "Jobs since 2011"), ("about.html", "About", "Degrees, skills, talks and contact")]
NOW = 2026.97
START, END = 2011, 2027


def t(s):
    """Escape text, then apply **bold** and [label](url)."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)


def ul(items):
    return "<ul>" + "".join(f"<li>{t(i)}</li>" for i in items) + "</ul>"


# Runs before the first paint, so a visitor who chose the white look never sees the green one flash.
EARLY = 'document.documentElement.classList.add("js");try{if(localStorage.getItem("look")==="white")document.documentElement.dataset.look="white"}catch{}'


def version(name):
    """Short content hash, so browsers fetch the style and script again when they change."""
    return hashlib.sha1((ROOT / name).read_bytes()).hexdigest()[:8]


def topic(tid, menu, title, plain, body, more="", label="For researchers: method and data", source="", side=False, extra=""):
    """One screen. With JavaScript, only the chosen topic is shown; without it, all topics follow each other."""
    more = f"<details><summary>{label}</summary><div>{more}</div></details>" if more else ""
    source = f'<p class="src">{t(source)}</p>' if source else ""
    note = f'<div class="foot">{extra}{source}{more}</div>' if extra or source or more else ""
    return dict(id=tid, menu=menu, html=f'<section class="topic{" side" if side else ""}" id="{tid}" data-menu="{html.escape(menu)}"><div class="wrap"><header><h2>{t(title)}</h2><p>{t(plain)}</p></header><div class="stage">{body}</div>{note}</div></section>')


BUILT = []


def page(name, title, desc, topics, head=""):
    BUILT.append((name, title, desc, topics, head))


def write_pages():
    for k, (name, title, desc, topics, head) in enumerate(BUILT):
        nav = "".join(f'<a href="{f}"{" aria-current=page" if f == name else ""}><b>{n}</b> <small>{d}</small></a>' for f, n, d in PAGES)
        before, after = BUILT[k - 1] if k else None, BUILT[k + 1] if k + 1 < len(BUILT) else None
        ends = ""
        if before:
            ends += f' data-before="{before[0]}#{before[3][-1]["id"]}|{html.escape(before[3][-1]["menu"])}"'
        if after:
            ends += f' data-after="{after[0]}|{html.escape(after[3][0]["menu"])}"'
        canon = SITE + ("" if name == "index.html" else name)
        area = next(n for f, n, _ in PAGES if f == name)
        body = "\n".join(x["html"].replace('class="topic', 'class="topic on', 1) if not i else x["html"] for i, x in enumerate(topics))
        out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="Personal website of Jahidul Arafat, technology leader and AI safety researcher: experience, research papers, architecture designs, projects and credentials. One topic on each screen, with animated figures.">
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
<body data-area="{area.lower()}"{ends}>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="index.html">Jahidul Arafat</a><div class="areas"><button class="area" type="button" aria-expanded="false" aria-controls="nav"><span class="vh">Area: </span>{area}</button><nav id="nav" aria-label="Areas">{nav}</nav></div><a class="mailme" href="mailto:jahidapon@gmail.com">Email me</a><button class="look" type="button">White</button></div></header>
<main id="main">
{body}
</main>
</body>
</html>
"""
        (ROOT / name).write_text(out)
    print("built", len(BUILT), "pages,", sum(len(x[3]) for x in BUILT), "topics")


# ---- Figures: plain HTML that reads without JavaScript; site.js adds motion, switching and tooltips ----
def tip(value, label):
    return f'tabindex="0" data-v="{html.escape(value)}" data-l="{html.escape(label)}"'


def table(cols, body):
    head = "".join(f"<th scope=col>{t(c)}</th>" for c in cols)
    trs = "".join("<tr>" + "".join((f"<th scope=row>{t(str(c))}</th>" if i == 0 else f"<td>{t(str(c))}</td>") for i, c in enumerate(r)) + "</tr>" for r in body)
    return f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>'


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
    return f'<div class="matrix" data-first="1" data-filter="{"|".join(AREAS)}"><div class="mh" aria-hidden="true"><span></span>{head}</div>{rows}</div>'


def flow(lanes, steps, label="An illustration, not live data"):
    """Boxes in lanes. site.js draws the lines and sends the data along them, one step at a time."""
    cols = ""
    for name, kind, nodes in lanes:
        boxes = "".join(f'<div class="node" data-n="{i}"><b>{t(a)}</b>{f"<small>{t(b)}</small>" if b else ""}</div>' for i, a, b in nodes)
        cols += f'<div class="lane k-{kind}"><h3>{t(name)}</h3><div class="nodes{" many" if len(nodes) > 4 and len(lanes) < 5 else ""}">{boxes}</div></div>'
    says = "".join(f'<li data-go="{html.escape(p)}"{f" data-tone={tone}" if tone else ""}>{t(text)}</li>' for p, text, tone in steps)
    return f'<div class="flowbox" data-flow><ol class="says">{says}</ol><div class="lanes" style="--cols:{len(lanes)}">{cols}</div><p class="unit fine">{label}</p></div>'


def flow_tabs(label, items):
    return tabs(label, [(n, flow(lanes, steps)) for n, lanes, steps in items])


def timeline():
    def pct(y):
        return round(100 * (y - START) / (END - START), 2)
    rows = ""
    for j in JOBS:
        end = j["to"] or NOW
        rows += (f'<li><a href="#{j["id"]}"><span class="who"><strong>{t(j["short"])}</strong> {t(j["short_role"])}</span>'
                 f'<span class="track"><i style="left:{pct(j["from"])}%;width:{pct(end) - pct(j["from"]):.2f}%"'
                 f'{" class=now" if not j["to"] else ""}></i></span><span class="when">{j["years"]}</span></a></li>')
    return f'<ol class="time">{rows}</ol>'


def impact():
    out = []
    for name, where, what, tools, items in IMPACT:
        rows = ""
        for m, a, b, ta, tb, change, basis in items:
            top = max(a, b)
            rows += (f'<div class="ba"><h3>{m}</h3><p class="chg">{change} <small>{basis}</small></p>'
                     f'<div class="b0"><span class="bt"><i style="width:{100 * a / top:.1f}%"></i></span><span>{ta}</span></div>'
                     f'<div class="b1"><span class="bt"><i style="width:{max(100 * b / top, 1):.1f}%"></i></span><span>{tb}</span></div></div>')
        out.append((name, f'<p class="what">{t(what)}</p>{rows}<p class="unit">{t(where)}. Built with {t(tools)}.</p>'))
    return tabs("Choose a use of AI", out)


def city():
    dates = "".join(f'<li{" class=done" if d else ""}><b>{a}</b><span>{b}</span></li>' for a, b, d in CITY_DATES)
    return tabs("Choose a view", [("How it works", flow(*CITY, label="A general pattern; the proposal itself is not public")), ("Where the proposal stands", f'<ol class="dates">{dates}</ol>')])


def inside():
    words = ["My", "card", "was", "declined", "because", "it"]
    toks = "".join(f'<span class="tok">{w}</span>' for w in words) + '<span class="tok new">expired</span>'
    nums = "".join("<span>" + " ".join(f"{(i * 37 + k * 53) % 90 / 100 - .4:.2f}" for k in range(3)) + "</span>" for i in range(6))
    stack = "".join(f'<i style="--d:{k}"></i>' for k in range(8))
    cand = "".join(f'<li{" class=win" if not k else ""}><span>{w}</span><span class="bt"><i style="width:{v}%"></i></span></li>' for k, (w, v) in enumerate([("expired", 88), ("broke", 34), ("melted", 12), ("sang", 3)]))
    parts = [f'<div class="nums3">{nums}</div>', '<svg class="arcs" aria-hidden="true"></svg><p>"it" looks back, and finds "card" and "declined".</p>', f'<div class="stack">{stack}</div>', f'<ul class="cand">{cand}</ul>', '<p class="q">My card was declined because it <b>expired</b>.</p>']
    views = "".join(f'<div class="view">{x}</div>' for x in parts)
    steps = "".join(f'<li><p><strong>{n}.</strong> {t(what)}</p><p class="ask1"><em>{t(q)}</em> {t(do)}</p></li>' for n, what, q, do in INSIDE)
    names = "|".join(x[0] for x in INSIDE)
    return f'<div class="llm" data-play="{names}"><ol class="says">{steps}</ol><div class="toks">{toks}</div><div class="views">{views}</div><p class="unit fine">An illustration with invented numbers</p></div>'


def shrink():
    rows = ""
    for name, bits, note in (("16-bit", 16, "the original"), ("FP8", 8, "half the memory"), ("4-bit AWQ", 4, "a quarter of the memory")):
        cells = "".join("<i></i>" for _ in range(bits))
        rows += f'<li><span class="bl">{name}<small>{note}</small></span><span class="bits">{cells}</span><span class="bt"><i style="width:{bits * 100 // 16}%"></i></span></li>'
    return f'<p class="unit">One number inside the model, and the GPU memory its weights need</p><ul class="shrink">{rows}</ul><p>Smaller numbers leave room for longer texts and more users on the same GPU. The price can be quality, so every model has to be tested again after shrinking.</p>'


def questions():
    out = ""
    for k, (q, a, where) in enumerate(QUESTIONS):
        w = "".join(f"<li><b>{t(o)}</b> {t(x)}</li>" for o, x in where)
        out += f'<details name="q"{" open" if not k else ""}><summary>{t(q)}</summary><div><p>{t(a)}</p><ul class="where">{w}</ul></div></details>'
    return f'<div class="ask">{out}</div>'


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


def paper(p):
    link = f'<a href="{p["url"]}">{t(p["title"])}</a>' if p.get("url") else t(p["title"])
    note = f"<p>{t(p['note'])}</p>" if p.get("note") else ""
    who = t(p["authors"]).replace("Jahidul Arafat", "<strong>Jahidul Arafat</strong>")
    return f'<li><h3>{link}</h3>{note}<p class="meta">{who}. {t(p["venue"])}</p></li>'


def papers():
    groups = [(SHORT[g], f'<ol class="papers{" two" if g.startswith("Earlier") else ""}">' + "".join(paper(p) for h, p in ALL if h == g) + "</ol>") for g in SHORT]
    return tabs("Choose a field", groups + [("By year", per_year())])


def job(j):
    st = "".join(f"<div><dt>{t(b)}</dt><dd>{t(a)}</dd></div>" for a, b in j["stats"])
    st = f'<dl class="stats">{st}</dl>' if st else ""
    work = tabs("Choose a part", [(h, ul(b)) for h, b in j["work"]]) if len(j["work"]) > 1 else ul(j["work"][0][1])
    who = "\n".join(f"**{r}**" for r in j["roles"]) + f'\n{j["dates"]}\n{j["place"]}'
    return topic(j["id"], j["short"], j["org"], who, work, side=True, extra=f'<p>{t(j["scope"])}</p>{st}')


def rows(items, two=False):
    return f'<dl class="rows{" two" if two else ""}">' + "".join(f"<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>" for a, b in items) + "</dl>"


# ---- Start ----
LD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Jahidul Arafat","url":"%s","jobTitle":"Chief Technology Advisor (Fractional CTO)","worksFor":{"@type":"Organization","name":"Orange Business Development Ltd."},"affiliation":{"@type":"CollegeOrUniversity","name":"Auburn University"},"sameAs":[%s]}</script>
""" % (SITE, ",".join(f'"{u}"' for _, u in CONTACT))
LINKS = "".join(f'<a href="{u}">{n}</a>' for n, u in CONTACT) + '<a href="mailto:jahidapon@gmail.com">Email</a>'
HERO = dict(id="hello", menu="Hello", html=f"""<section class="topic hero" id="hello" data-menu="Hello"><canvas aria-hidden="true"></canvas><div class="wrap"><h1>Jahidul Arafat</h1>
<p class="tag">AI can do much of the work by itself. I think, design and direct it, so that the work comes out right.</p>
<div class="start"></div>
<ul class="roles"><li><b>Chief Technology Advisor (Fractional CTO)</b>Orange Business Development Ltd.</li><li><b>PhD in AI safety, in progress</b>Auburn University, USA</li><li><b>Presidential Graduate Research Fellow and Woltosz Fellow</b>Auburn University, USA</li></ul>
<p class="links">{LINKS}</p></div></section>""")
nums = "".join(f"<div><dt>{t(b)}</dt><dd>{t(a)}</dd></div>" for a, b in NUMBERS)
page("index.html", "Jahidul Arafat", "Technology leader in AI, security, cloud, fintech, and avatar and voice technology. Chief Technology Advisor (Fractional CTO), and Presidential Graduate Research Fellow at Auburn University, USA.", [
    HERO,
    topic("value", "What I add to AI", "What I add when AI does the work", "Critical thinking, design with AI, and directing AI agents. Compare the same work with and without it.", flow_tabs("Choose a way of working", VALUE),
          source="Today I set the rules for 50+ AI agents, across Orange BD and my research: tools, model choice, token cost and the points where a person must review."),
    topic("questions", "Six questions leaders ask", "Six questions leaders ask about AI and cloud", "My answers, and where I have done the work.", questions()),
    topic("numbers", "The short version, in numbers", "The short version, in numbers", "I take new technology from research to secure systems in production.", f'<dl class="nums">{nums}</dl>'),
], LD)

# ---- Projects ----
OSS = [(g.replace("AI and knowledge systems", "AI").replace("Security and software supply chain", "Security").replace("Learning tools and engineering", "Learning tools"), '<ul class="repos">' + "".join(
    f'<li><h3><a href="{l[0][1]}">{t(n)}</a></h3><p>{t(d)}</p><p class="meta">{" ".join(f"<a href={chr(34)}{u}{chr(34)}>{a}</a>" for a, u in l)}</p></li>' for n, d, l in items) + "</ul>") for g, items in REPOS]
page("projects.html", "Projects | Jahidul Arafat", "AI projects with before-and-after results, major systems, open-source code and live tools by Jahidul Arafat.", [
    topic("impact", "AI at work, before and after", "AI at work, before and after", "Five uses of AI, and what each one changed.", impact(), side=True,
          source="My own comparison of the time before and after, from system logs, CRM reports, invoices and work times. Estimated means calculated from working hours. Costs are shown as a share of the cost before."),
    topic("map", "All major projects", "What each project needed", "Choose an area to filter. Tap a project to see my part in it.", matrix()),
    topic("cities", "Cities Deliver: AI for public services", "Cities Deliver: AI for public services", "I was lead AI solution architect for a proposal to this program, funded by The Rockefeller Foundation and OpenAI Foundation. Orange BD is the technical partner.", city(),
          source="The proposal has been submitted and is not an award. Dates are from the [program page](https://www.rockefellerfoundation.org/cities-deliver-ai-solutions-for-public-services/)."),
    topic("results", "Work that got faster", "Work that got faster", "The same work, before and after I changed how it was done.", cuts(), side=True),
    topic("code", "Code I share", "Code I share", "Open projects that you can read, run and reuse.", tabs("Choose a field", OSS)),
])

# ---- Research ----
page("research.html", "Research | Jahidul Arafat", "Research by Jahidul Arafat on AI safety, language models, software supply chains and federated learning, with animated figures.", [
    topic("limits", "Where an AI application gets attacked", "Where an AI application gets attacked", "My PhD work asks how to keep an AI application on its job while someone tries to push it off.", flow_tabs("Choose an attack", GUARD),
          "<p>Attacks are studied in fixed and adaptive form, on open-weight models that I quantize and serve on a university GPU server. The figure explains the problem and shows no results, because the papers are still in preparation.</p>", label="For researchers: status"),
    topic("race", "The AI arms race", "The AI arms race", "Attackers and defenders both use AI, and each move brings an answer.", flow(*RACE),
          source="I did research on this race for a proposal that a consortium of universities and AI organizations submitted to the U.S. National Science Foundation. It is not an award. Consortium sites: [Alabama AI](https://alabama-ai.org/) and [Alabama SI](https://alabama-si.org/)."),
    topic("inside", "Inside a language model", "Inside a language model", "Five steps from question to answer. Each one raises a question that matters in production.", inside(),
          "<p>Tensor-level work in PyTorch covers logits, gradients and KV-cache memory. Fine-tuning covers supervised training and PPO on existing models.</p>", label="For researchers: models and tools"),
    topic("quantization", "Twelve models on one GPU", "Twelve models on one GPU", "I quantized, served and tested 12 open-weight language models on a single shared GPU.", tabs("Choose a view", [("The pipeline", flow(*QUANT)), ("What shrinking means", shrink())]),
          "<p>12 models from the Qwen, Llama, Gemma, Mistral, Phi and gpt-oss families. Most were converted to FP8, one to 4-bit AWQ, and all were served with vLLM. Memory shares on this page are for the weights only and follow from the number of bits. Measured results are not shown, because the papers are still in preparation.</p>", label="For researchers: models and tools"),
    topic("codecite", "Two ways of searching beat one", "Two ways of searching beat one", "CodeCite answers questions about code and shows the exact lines. Searching by keyword and by meaning together gave correct citations 92% of the time.", search(),
          "<p>180 questions on 30 Python repositories. Hybrid retrieval weights: 0.45 BM25, 0.55 BGE embeddings. Adding a code graph raised complete cross-file answers from 58% to 82% (p &lt; 0.001).</p>"
          + table(["Search", "Citation accuracy", "Precision", "Recall"], [(a, f"{b}%", f"{c}%", f"{d}%") for a, b, c, d in SEARCH]), source="Sole author. [arXiv:2512.12117](https://arxiv.org/abs/2512.12117), [code](https://github.com/jahidul-arafat/codecite), [design](architecture.html#codecite)", side=True),
    topic("honest", "Models that cite invent less", "Models that cite their source invent less", "Six language models answered the same questions. The more often a model cited its source, the less it made up.", models(),
          "<p>Correlation between self-citation and hallucination: r = -0.72 (p &lt; 0.01), over six open-weight models.</p>" + table(["Model", "Self-cited", "Invented content"], [(n, f"{c}%", f"{h}%") for n, c, h, _ in MODELS]), source="Same study. [arXiv:2512.12117](https://arxiv.org/abs/2512.12117)", side=True),
    topic("hidden", "Hidden risk in software", "One package can bring in 25 more", "Software is built from packages, and each one quietly brings others. I measured 500 projects. Java's Maven brings in the most, not npm.", eco(),
          "<p>500 open-source projects, 50 in each of 10 ecosystems. Amplification is transitive dependencies divided by direct ones. A few very large projects pull the Maven average (24.7) far above its median (4.0), so read both. 28% of Maven projects reach 10 times or more, against 12% for npm and none for Cargo or PyPI. Maven against npm: p = 1.85 × 10<sup>-6</sup>, Cliff's delta 0.494.</p>"
          + table(["Ecosystem", "Median", "Mean", "Max", "Projects at 10x or more", "Direct packages", "All packages"], [(e[0], f"{e[1]:g}", f"{e[2]:g}", f"{e[3]:g}", f"{e[4]}%", f"{e[5]:g}", f"{e[6]:g}") for e in ECO]),
          source="Sole author. [arXiv:2512.14739](https://arxiv.org/abs/2512.14739)", side=True),
    topic("real", "Which risks are real", "Most reported risks cannot be used by an attacker", "Teams drown in security alerts. Tracing which code really runs shows what to fix first.", waffle(),
          "<p>Call-graph reachability analysis of transitive vulnerabilities, part of my work on software dependencies.</p>", label="For researchers: scope", side=True),
    topic("privacy", "Learning without sharing private data", "Domain rules cut the price of privacy", "Hospitals or factories can train one model without sharing data, but stronger privacy costs accuracy. Adding expert rules cut that loss by about half or more.", privacy(),
          "<p>Bosch production line data: 1.18 million samples, 968 sensor features. The five sites are simulated by splitting one public dataset, so a test on truly separate sites is still needed. Privacy levels are ε = 100, 10, 1 and 0.1. Values are utility loss in percent.</p>"
          + table(["Method", "ε = 100", "ε = 10", "ε = 1", "ε = 0.1"], [(n, *[f"{v}%" for v in vs]) for n, vs in PRIVACY[::-1] + PRIVACY_REST]), source="Sole author. [arXiv:2512.15759](https://arxiv.org/abs/2512.15759)", side=True),
    topic("skin", "Medical AI and new diseases", "Medical AI struggles with diseases it has not seen", "A model trained only on skin cancer lost most of its accuracy on other skin diseases. Models trained on wider data lost less.", skin(),
          "<p>Known diseases: HAM10000 and ISIC 2019, eight classes. New diseases: SCIN, seven clinical groups. The class counts differ, so compare the pattern and not the exact drop. The gap between skin tones on DDI was 0.10 to 0.18, with 55 to 77 test images in each group.</p>"
          + table(["Model", "Known diseases", "New diseases", "Skin tone gap"], [(n, f"{a:.2f}", f"{b:.2f}", f"{g:.2f}") for n, a, b, g in SKIN]), source="Co-author. [arXiv:2609.02111](https://arxiv.org/abs/2609.02111)", side=True),
    topic("papers", "All papers", "All papers", f"20+ papers and 150+ citations on [Google Scholar]({CONTACT[2][1]}).", papers()),
])

# ---- Architecture ----
tpl = "".join(f"<li><strong>{t(a)}</strong><br>{t(b)}</li>" for a, b in TEMPLATES)
page("architecture.html", "Architecture | Jahidul Arafat", "Animated architecture designs by Jahidul Arafat: digital government, AI agents, grounded AI, avatars, live streaming, payments, fraud detection and online stores.",
     [topic(a["id"], a["menu"], a["title"], a["sum"], flow(a["lanes"], a["steps"], "A general pattern of the design"), ul(a["decisions"]), "Design decisions", a["result"]) for a in ARCH]
     + [topic("templates", "Training and serving language models", "Training and serving language models", "Eight reference designs, from a managed service to training at the edge.", f'<ul class="tpl">{tpl}</ul>')])

# ---- Experience ----
page("experience.html", "Experience | Jahidul Arafat", "Work history of Jahidul Arafat: Orange Business Development, Auburn University, Oracle, bKash, Harris Web Works and university teaching.",
     [topic("career", "Career on one line", "Career", "Leading people and building systems since 2011. Tap a row to read more.", timeline())] + [job(j) for j in JOBS])

# ---- About ----
page("about.html", "About | Jahidul Arafat", "Education, fellowships, skills, teaching, talks and certifications of Jahidul Arafat.", [
    topic("education", "Education and fellowships", "Education and fellowships", "Engineer, architect and teacher. I lead teams, and I still design and write code myself.", rows(EDUCATION), side=True),
    topic("skills", "Skills", "Skills", "From AI agents to public services, with people in the middle.", rows(SKILLS, True)),
    topic("talks", "Talks and service", "Talks and service", "On stage, in review committees and in workshops.", rows(TALKS), side=True),
    topic("teaching", "Teaching and mentoring", "Teaching and mentoring", "Students in the USA and Bangladesh.", rows(TEACHING), side=True),
    topic("certifications", "Certifications", "Certifications", "A range of years means the certificate had an end date. More are on [Credly](https://www.credly.com/users/jahidularafat).", rows(CERTS, True)),
    topic("contact", "Contact", "Let us talk", "The fastest way is email.", f'<p class="mail"><a href="mailto:jahidapon@gmail.com">jahidapon@gmail.com</a></p><p class="links">{LINKS}</p>'),
])
write_pages()
