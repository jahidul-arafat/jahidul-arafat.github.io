"""Builds the site. Edit the text in content.py, then run: python3 _src/build.py"""
import hashlib
import html
import re
from pathlib import Path

from content import (ARCH, AREAS, CERTS, CITY, CITY_DATES, CONTACT, CUTS, EARLIER_PAPERS, ECO, EDUCATION, GUARD, IMPACT, INSIDE, INTRO, JOBS, MODELS,
                     OTHER_CUTS, PAPERS, PRIVACY, PRIVACY_REST, PROJECTS, QUANT, QUESTIONS, RACE, REPOS, SEARCH, SELECTED, SKILLS, SKIN, TALKS, TEACHING, TEMPLATES, VALUE)

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jahidul-arafat.github.io/"
PAGES = [("projects.html", "Work"), ("architecture.html", "Architecture"), ("research.html", "Research"), ("experience.html", "Experience"), ("about.html", "About")]


def t(s):
    """Escape text, then apply **bold** and [label](url)."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\b(e-\w+)", r'<span class="nb">\1</span>', s)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)


def ul(items):
    return "<ul>" + "".join(f"<li>{t(i)}</li>" for i in items) + "</ul>"


# Runs before the first paint, so a visitor who chose the dark look never sees the light one flash.
EARLY = 'document.documentElement.classList.add("js");try{if(localStorage.getItem("look")==="dark")document.documentElement.dataset.look="dark"}catch{}'



def version(name):
    """Short content hash, so browsers fetch the style and script again when they change."""
    return hashlib.sha1((ROOT / name).read_bytes()).hexdigest()[:8]


def topic(tid, menu, title, plain, body, more="", label="Method and data", source="", years=""):
    """One entry in the list on the left. With JavaScript, only the chosen topic is shown; without it, all topics follow each other."""
    more = f"<details><summary>{label}</summary><div>{more}</div></details>" if more else ""
    source = f'<p class="src">{t(source)}</p>' if source else ""
    lead = f"<p>{t(plain)}</p>" if plain else ""
    return dict(id=tid, menu=menu, years=years, html=f'<section class="topic" id="{tid}"><header><h1>{t(title)}</h1>{lead}</header>{body}{source}{more}</section>')


BUILT = []


def page(name, title, desc, topics, head=""):
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == name else ""}>{n}</a>' for f, n in PAGES)
    canon = SITE + ("" if name == "index.html" else name)
    if name == "index.html":
        body = f'<main id="main" class="wrap home">{topics}</main>'
    else:
        area = next(n for f, n in PAGES if f == name)
        items = "".join(f'<a href="#{x["id"]}">{html.escape(x["menu"])}{f"<small>{x['years']}</small>" if x["years"] else ""}</a>' for x in topics)
        body = f'<div class="wrap cols"><nav class="list" aria-label="{area}">{items}</nav>\n<main id="main">\n' + "\n".join(x["html"] for x in topics) + "\n</main></div>"
        BUILT.append(len(topics))
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="Personal website of Jahidul Arafat, Chief Technology Advisor (Fractional CTO) and AI safety researcher: selected work, architecture designs, research papers, experience and credentials.">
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


def cuts():
    a = [(n, w, b, c, f"{p}% less") for n, w, b, c, p in CUTS] + [(n, w, "", "", f"{v}% less") for n, w, v in OTHER_CUTS]
    return table(["Work", "Where", "Before", "After", "Change"], a, "text figures")


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.split(",")[0].lower()).strip("-")


def projects():
    rows = "".join(f'<details name="project" id="{slug(n)}" data-areas="{areas}"><summary><b>{t(n)}</b><span>{t(role)}</span><span>{yrs}</span><span>{status}</span></summary><p>{t(text)}</p></details>' for n, role, yrs, status, areas, text in PROJECTS)
    return f'<div class="projects" data-filter="{"|".join(AREAS)}">{rows}</div>'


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


def timeline():
    rows = "".join(f'<li><a href="#{j["id"]}"><span>{j["years"]}</span><strong>{t(j["org"])}</strong><span>{t(j["short_role"])}</span></a></li>' for j in JOBS)
    return f'<ol class="career">{rows}</ol>'


def impact():
    body = []
    for name, _, _, _, items in IMPACT:
        for k, (m, a, b, ta, tb, change, basis) in enumerate(items):
            body.append((f"**{name}**" if not k else "", m, "" if ta == "before" else ta, "" if tb == "after" else tb, change, basis))
    what = "".join(f"<div><dt>{t(n)}</dt><dd>{t(w)} <span class=meta>{t(where)}. {t(tools)}.</span></dd></div>" for n, where, w, tools, _ in IMPACT)
    return tabs("Choose a view", [("Before and after", table(["Area", "Measure", "Before", "After", "Change", "Basis"], body, "text figures")), ("What was built", f'<dl class="rows">{what}</dl>')])


def city():
    dates = "".join(f'<li{" class=done" if d else ""}><b>{a}</b><span>{b}</span></li>' for a, b, d in CITY_DATES)
    return tabs("Choose a view", [("How it works", flow(*CITY, label="A general pattern; the proposal itself is not public")), ("Where the proposal stands", f'<ol class="dates">{dates}</ol>')])


def inside():
    return table(["Stage", "What happens", "The question it raises", "What I do about it"], [(f"{n}", what, q, do) for n, what, q, do in INSIDE], "text prose")


def shrink():
    rows = ""
    for name, bits, note in (("16-bit", 16, "the original"), ("FP8", 8, "half the memory"), ("4-bit AWQ", 4, "a quarter of the memory")):
        cells = "".join("<i></i>" for _ in range(bits))
        rows += f'<li><span class="bl">{name}<small>{note}</small></span><span class="bits">{cells}</span><span class="bt"><i style="width:{bits * 100 // 16}%"></i></span></li>'
    return f'<p class="unit">One number inside the model, and the GPU memory its weights need</p><ul class="shrink">{rows}</ul><p>Smaller numbers leave room for longer texts and more users on the same GPU. The price can be quality, so every model has to be tested again after shrinking.</p>'


def questions():
    return '<dl class="rows">' + "".join(f"<div><dt>{t(q)}</dt><dd>{t(a)} <span class=meta>{t('; '.join(f'{o}, {x}' for o, x in where))}.</span></dd></div>" for q, a, where in QUESTIONS) + "</dl>"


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


def job(j):
    st = "".join(f"<div><dt>{t(b)}</dt><dd>{t(a)}</dd></div>" for a, b in j["stats"])
    st = f'<dl class="stats">{st}</dl>' if st else ""
    work = tabs("Choose a part", [(h, ul(b)) for h, b in j["work"]]) if len(j["work"]) > 1 else ul(j["work"][0][1])
    roles = "".join(f"<li>{t(r)}</li>" for r in j["roles"])
    head = f'<ul class="roles">{roles}</ul><p class="meta">{j["dates"]}. {t(j["place"])}.</p>'
    return topic(j["id"], j["short"], j["org"], "", f'{head}<p class="scope">{t(j["scope"])}</p>{st}{work}', years=j["years"])


def rows(items):
    return f'<dl class="rows">' + "".join(f"<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>" for a, b in items) + "</dl>"


# ---- Pages ----
LD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Jahidul Arafat","url":"%s","jobTitle":"Chief Technology Advisor (Fractional CTO)","worksFor":{"@type":"Organization","name":"Orange Business Development Ltd."},"affiliation":{"@type":"CollegeOrUniversity","name":"Auburn University"},"sameAs":[%s]}</script>
""" % (SITE, ",".join(f'"{u}"' for _, u in CONTACT))
LINKS = '<a href="mailto:jahidapon@gmail.com">jahidapon@gmail.com</a>' + "".join(f'<a href="{u}">{n}</a>' for n, u in CONTACT)
intro = "".join(f"<p>{t(p)}</p>" for p in INTRO)
chosen = "".join(f'<li><h3><a href="{u}">{t(n)}</a></h3><p class="meta">{t(w)}</p><p>{t(d)}</p></li>' for n, w, d, u in SELECTED)
page("index.html", "Jahidul Arafat, technology leader and AI safety researcher", "Chief Technology Advisor (Fractional CTO) at Orange Business Development Ltd. and Presidential Graduate Research Fellow at Auburn University, USA. Architecture, AI and secure systems in production.",
     f'<div class="intro"><img src="portrait.jpg" width="800" height="800" alt="Portrait of Jahidul Arafat"><div><h1>Jahidul Arafat</h1>{intro}<p class="more"><a href="about.html#questions">Questions leaders ask about AI and cloud</a><a href="about.html#contact">Contact</a></p></div></div><section class="selected"><h2>Selected work</h2><ul>{chosen}</ul></section>', LD)

OSS = [(g.replace("AI and knowledge systems", "AI").replace("Security and software supply chain", "Security").replace("Learning tools and engineering", "Learning tools"), '<ul class="repos">' + "".join(
    f'<li><h2><a href="{l[0][1]}">{t(n)}</a></h2><p>{t(d)}</p><p class="meta">{" ".join(f"<a href={chr(34)}{u}{chr(34)}>{a}</a>" for a, u in l)}</p></li>' for n, d, l in items) + "</ul>") for g, items in REPOS]
page("projects.html", "Work | Jahidul Arafat", "Major systems, results of AI adoption, delivery improvements and open source by Jahidul Arafat.", [
    topic("map", "Major projects", "Major projects", "Systems I designed, led or contributed to. Open a row for details.", projects()),
    topic("impact", "Results of AI adoption", "Results of AI adoption", "Five uses of AI in daily business, before and after. These are my own comparisons, from system logs, CRM reports, invoices and work times.", impact(),
          source="Estimated means calculated from working hours. Where only a relative cost is given, the before and after columns are empty."),
    topic("results", "Delivery improvements", "Delivery improvements", "The same work, before and after I changed how it was done.", cuts()),
    topic("cities", "Cities Deliver proposal", "Cities Deliver: AI for public services", "I was lead AI solution architect for a proposal to this program, funded by The Rockefeller Foundation and OpenAI Foundation. Orange is the technical partner.", flow(*CITY, label="A general pattern. The proposal itself is not public.", side='<div><h2>Where it stands</h2>' + rows([(a, b) for a, b, _ in CITY_DATES]) + "</div>"),
          source="The proposal has been submitted and is not an award. Dates are from the [program page](https://www.rockefellerfoundation.org/cities-deliver-ai-solutions-for-public-services/)."),
    topic("code", "Open source", "Open source", "Code that you can read, run and reuse.", tabs("Choose a field", OSS)),
])

page("research.html", "Research | Jahidul Arafat", "Research by Jahidul Arafat on AI safety, language models, software supply chains and federated learning.", [
    topic("limits", "AI safety", "Keeping AI applications within their limits", "My PhD work studies how to keep an AI application on its task while someone tries to push it off. Here are two common attacks, and the attacker who learns from each refusal.", tabs("Choose an attack", [(n, flow(l, st)) for n, l, st in GUARD]),
          "<p>Attacks are studied in fixed and adaptive form, on open-weight models that I quantize and serve on a university GPU server. The figure explains the problem and shows no results, because the papers are still in preparation.</p>", label="Status of this research"),
    topic("papers", "Publications", "Publications", f"Recent papers are arXiv preprints. The full list, with more than 20 papers and 150 citations, is on [Google Scholar]({CONTACT[2][1]}).", papers()),
    topic("race", "Attack and defense", "AI on both sides of security", "Attackers and defenders both use AI now, and each move brings an answer.", flow(*RACE),
          source="I did research on this subject for a proposal that a consortium of universities and AI organizations submitted to the U.S. National Science Foundation. It is not an award. Consortium sites: [Alabama AI](https://alabama-ai.org/) and [Alabama SI](https://alabama-si.org/)."),
    topic("inside", "Model internals", "From model internals to production questions", "Most production questions about a language model trace back to one of five stages inside it.", inside(),
          "<p>Tensor-level work in PyTorch covers logits, gradients and KV-cache memory. Fine-tuning covers supervised training and PPO on existing models.</p>", label="Tools"),
    topic("quantization", "Quantizing 12 models", "Quantizing and serving 12 language models", "I quantized, served and tested 12 open-weight language models on one shared GPU server.", tabs("Choose a view", [("Pipeline", flow(*QUANT)), ("Memory", shrink())]),
          "<p>12 models from the Qwen, Llama, Gemma, Mistral, Phi and gpt-oss families. Most were converted to FP8, one to 4-bit AWQ, and all were served with vLLM. Memory shares on this page are for the weights only and follow from the number of bits. Measured results are not shown, because the papers are still in preparation.</p>" + "<p>I have also written reference designs for training and serving on: " + ", ".join(f"{t(a[0].lower() + a[1:])} ({t(b)})" for a, b in TEMPLATES) + ".</p>", label="Models and tools"),
    topic("codecite", "Verified code answers", "Hybrid search gives more reliable citations", "CodeCite answers questions about code and shows the exact lines. Searching by keyword and by meaning together gave correct citations 92% of the time.", search(),
          "<p>180 questions on 30 Python repositories. Hybrid retrieval weights: 0.45 BM25, 0.55 BGE embeddings. Adding a code graph raised complete cross-file answers from 58% to 82% (p &lt; 0.001).</p>"
          + table(["Search", "Citation accuracy", "Precision", "Recall"], [(a, f"{b}%", f"{c}%", f"{d}%") for a, b, c, d in SEARCH]), source="Sole author. [arXiv:2512.12117](https://arxiv.org/abs/2512.12117), [code](https://github.com/jahidul-arafat/codecite), [design](architecture.html#codecite)"),
    topic("honest", "Citation and invention", "Models that cited their source more often invented less", "Six language models answered the same questions. Those that cited sources more often also made up less.", models(),
          "<p>Each point is one open-weight model, tested on the same 180 questions. Six models show a pattern, not proof of cause.</p>" + table(["Model", "Self-cited", "Invented content"], [(n, f"{c}%", f"{h}%") for n, c, h, _ in MODELS]), source="Same study. [arXiv:2512.12117](https://arxiv.org/abs/2512.12117)"),
    topic("hidden", "Software dependencies", "Hidden dependencies in software", "Each package brings others with it. Across 500 projects in 10 ecosystems, a package chosen in Java's Maven brings in the most others on average. npm projects are slightly larger in total.", eco(),
          "<p>500 open-source projects, 50 in each of 10 ecosystems. Amplification is transitive dependencies divided by direct ones. A few very large projects pull the Maven average (24.7) far above its median (4.0), so read both. 28% of Maven projects reach 10 times or more, against 12% for npm and none for Cargo or PyPI. Maven against npm: p = 1.85 × 10<sup>-6</sup>, Cliff's delta 0.494.</p>"
          + table(["Ecosystem", "Median", "Mean", "Max", "Projects at 10x or more", "Direct packages", "All packages"], [(e[0], f"{e[1]:g}", f"{e[2]:g}", f"{e[3]:g}", f"{e[4]}%", f"{e[5]:g}", f"{e[6]:g}") for e in ECO]),
          source="Sole author. [arXiv:2512.14739](https://arxiv.org/abs/2512.14739)."),
    topic("privacy", "Federated learning", "Domain rules reduce the cost of privacy", "Hospitals or factories can train one model without sharing data, but stronger privacy costs accuracy. Adding expert rules cut that loss by about half or more.", privacy(),
          "<p>Bosch production line data: 1.18 million samples, 968 sensor features. The five sites are simulated by splitting one public dataset, so a test on truly separate sites is still needed. Privacy levels are ε = 100, 10, 1 and 0.1. Values are utility loss in percent.</p>"
          + table(["Method", "ε = 100", "ε = 10", "ε = 1", "ε = 0.1"], [(n, *[f"{v}%" for v in vs]) for n, vs in PRIVACY[::-1] + PRIVACY_REST]), source="Sole author. [arXiv:2512.15759](https://arxiv.org/abs/2512.15759)"),
    topic("skin", "Medical AI", "Medical AI and diseases it has not seen", "A model trained only on skin cancer lost most of its accuracy on other skin diseases. Models trained on wider data lost less.", skin(),
          "<p>Known diseases: HAM10000 and ISIC 2019, eight classes. New diseases: SCIN, seven clinical groups. The class counts differ, so compare the pattern and not the exact drop. The gap between skin tones on DDI was 0.10 to 0.18, with 55 to 77 test images in each group.</p>"
          + table(["Model", "Known diseases", "New diseases", "Skin tone gap"], [(n, f"{a:.2f}", f"{b:.2f}", f"{g:.2f}") for n, a, b, g in SKIN]), source="Co-author. [arXiv:2609.02111](https://arxiv.org/abs/2609.02111)"),
])

page("architecture.html", "Architecture | Jahidul Arafat", "Architecture designs by Jahidul Arafat, with the decisions behind them: digital government, AI agents, live streaming, PCI-DSS payments, fraud detection and e-commerce.",
     [topic(a["id"], a["menu"], a["title"], a["sum"], flow(a["lanes"], a["steps"], a.get("label", "A general pattern of the design"), side="<div><h2>Key decisions</h2>" + ul(a["decisions"]) + "</div>"), source=a["result"]) for a in ARCH])

page("experience.html", "Experience | Jahidul Arafat", "Work history of Jahidul Arafat: Orange Business Development, Auburn University, Oracle, bKash, Harris Web Works and university leadership.",
     [topic("career", "Overview", "Experience", "Leading people and building systems since 2011.", timeline())] + [job(j) for j in JOBS])

page("about.html", "About | Jahidul Arafat", "How Jahidul Arafat works, with education, fellowships, skills, talks and certifications.", [
    topic("approach", "How I work with AI", "How I work with AI", "AI is fast and confident, whether it is right or wrong. The value of a leader is in what surrounds it: a clear problem, a sound design, firm rules and an honest check.", tabs("Choose a way of working", [(n, flow(l, st, "Illustration")) for n, l, st in VALUE]),
          source="Today I set the rules for more than 50 AI agents across Orange and my research: tools, model choice, token cost and the points where a person must review."),
    topic("questions", "Questions leaders ask", "Questions leaders ask about AI and cloud", "Short answers, and where I have done the work.", questions()),
    topic("education", "Education", "Education and fellowships", "", rows(EDUCATION)),
    topic("skills", "Skills", "Skills", "", rows(SKILLS)),
    topic("talks", "Talks and service", "Talks and service", "", rows(TALKS)),
    topic("teaching", "Teaching", "Teaching", "", rows(TEACHING)),
    topic("certifications", "Certifications", "Certifications", "A range of years means the certificate had an end date. More are on [Credly](https://www.credly.com/users/jahidularafat).", rows(CERTS)),
    topic("contact", "Contact", "Contact", "Write to me about technology leadership, architecture review or the safe use of AI in your organization.", f'<p class="mail"><a href="mailto:jahidapon@gmail.com">jahidapon@gmail.com</a></p>'),
])
print("built", len(PAGES) + 1, "pages,", sum(BUILT), "topics")
