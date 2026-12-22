"""Builds the site. Edit the text in content.py, then run: python3 _src/build.py"""
import html
import re
from pathlib import Path

from content import (ARCH, CERTS, CONTACT, EARLIER_PAPERS, EDUCATION, HIGHLIGHTS, JOBS, NUMBERS,
                     PAPERS, REPOS, SKILLS, TALKS, TEACHING, TEMPLATES, THEMES)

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


def page(name, title, desc, body, head=""):
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == name else ""}>{n}</a>' for f, n in PAGES)
    links = "".join(f'<a href="{u}">{n}</a>' for n, u in CONTACT)
    canon = SITE + ("" if name == "index.html" else name)
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="Personal website of Jahidul Arafat, technology leader and AI safety researcher: experience, research papers, architecture designs, projects and credentials. Plain, professional layout in white and dark blue.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<link rel="canonical" href="{canon}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="style.css">
{head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="top"><div class="wrap"><a class="brand" href="index.html">Jahidul Arafat</a><nav aria-label="Main">{nav}</nav></div></div>
<main id="main">
{body}
</main>
<footer><div class="wrap"><p><strong>Jahidul Arafat</strong><br><a href="mailto:jahidapon@gmail.com">jahidapon@gmail.com</a></p><p class="links">{links}</p></div></footer>
</body>
</html>
"""
    (ROOT / name).write_text(out)


def intro(title, text):
    return f'<div class="lead"><div class="wrap"><h1>{title}</h1><p>{t(text)}</p></div></div>'


def timeline():
    def pct(y):
        return round(100 * (y - START) / (END - START), 2)
    rows = ""
    for j in JOBS:
        end = j["to"] or NOW
        rows += (f'<li><span class="who"><strong>{t(j["short"])}</strong> {t(j["short_role"])}</span>'
                 f'<span class="track"><i style="left:{pct(j["from"])}%;width:{pct(end) - pct(j["from"]):.2f}%"'
                 f'{" class=now" if not j["to"] else ""}></i></span><span class="when">{j["years"]}</span></li>')
    return f'<ol class="time" aria-label="Career timeline">{rows}</ol>'


def job(j):
    groups = "".join((f"<h4>{t(h)}</h4>" if h else "") + ul(b) for h, b in j["work"])
    roles = "".join(f"<p class=role>{t(r)}</p>" for r in j["roles"])
    return (f'<article class="job" id="{j["id"]}"><header><h2>{t(j["org"])}</h2>{roles}'
            f'<p class="meta">{j["dates"]}<br>{t(j["place"])}</p></header><div>'
            f'<p class="scope">{t(j["scope"])}</p>{groups}</div></article>')


def layers(rows):
    out = ""
    for i, r in enumerate(rows):
        if i:
            out += f'<div class="flow"><span>{t(r[2]) if len(r) > 2 else ""}</span></div>'
        boxes = "".join(f"<div><b>{t(a)}</b><small>{t(b)}</small></div>" for a, b in r[1])
        out += f'<div class="layer"><h4>{t(r[0])}</h4><div class="boxes">{boxes}</div></div>'
    return f'<div class="diagram">{out}</div>'


def arch(a):
    return (f'<article class="design" id="{a["id"]}"><div class="wrap"><h2>{t(a["title"])}</h2>'
            f'<p class="sum">{t(a["sum"])}</p>{layers(a["layers"])}'
            f'<div class="cols"><div><h3>Problem</h3><p>{t(a["problem"])}</p></div>'
            f'<div><h3>Design decisions</h3>{ul(a["decisions"])}</div>'
            f'<div><h3>Role and result</h3><p>{t(a["result"])}</p></div></div></div></article>')


def paper(p):
    link = f'<a href="{p["url"]}">{t(p["title"])}</a>' if p.get("url") else t(p["title"])
    note = f"<p>{t(p['note'])}</p>" if p.get("note") else ""
    who = t(p["authors"]).replace("Jahidul Arafat", "<strong>Jahidul Arafat</strong>")
    return f'<li><h3>{link}</h3><p class="meta">{who}. {t(p["venue"])}</p>{note}</li>'


def rows(items):
    return '<dl class="rows">' + "".join(f"<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>" for a, b in items) + "</dl>"


# Home
LD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Jahidul Arafat","url":"%s","jobTitle":"Chief Technology Advisor","worksFor":{"@type":"Organization","name":"Orange Business Development Ltd."},"affiliation":{"@type":"CollegeOrUniversity","name":"Auburn University"},"sameAs":[%s]}</script>
""" % (SITE, ",".join(f'"{u}"' for _, u in CONTACT))
nums = "".join(f"<div><dt>{t(b)}</dt><dd>{t(a)}</dd></div>" for a, b in NUMBERS)
cards = "".join(f'<li><h3><a href="{u}">{t(h)}</a></h3><p>{t(b)}</p></li>' for h, b, u in HIGHLIGHTS)
top_papers = "".join(paper(p) for g in PAPERS for p in g[1] if p.get("top"))
page("index.html", "Jahidul Arafat", "Technology leader in AI, security, cloud, fintech, and avatar and voice technology. Chief Technology Advisor and Presidential Graduate Research Fellow at Auburn University, USA.",
     f"""<div class="hero"><div class="wrap"><div><h1>Jahidul Arafat</h1>
<p class="tag">Technology leader across AI, security, cloud, fintech, and avatar and voice technology</p>
<p>I take new technology from research to secure systems in production. I advise a software company's CEO, CTO and team leads, lead a team of about 20 people across three countries, and study AI safety at Auburn University, USA, as a Presidential Graduate Research Fellow.</p>
<p class="links">{"".join(f'<a href="{u}">{n}</a>' for n, u in CONTACT)}<a href="mailto:jahidapon@gmail.com">Email</a></p></div>
{timeline()}</div></div>
<div class="wrap"><dl class="nums">{nums}</dl></div>"""
     + section("Selected work", f'<ul class="cards">{cards}</ul>', intro="Systems I designed or led, from national platforms to AI products.")
     + section("Selected research", f'<ol class="papers">{top_papers}</ol><p><a href="research.html">All papers and research themes</a></p>',
               intro="20+ papers and 150+ citations on [Google Scholar](https://scholar.google.com/citations?user=jwpzeJ8AAAAJ)."), LD)

# Experience
page("experience.html", "Experience | Jahidul Arafat", "Work history of Jahidul Arafat: Orange Business Development, Auburn University, Oracle, bKash, Harris Web Works and university teaching.",
     intro("Experience", "Technology leadership, architecture, engineering and teaching since 2011, with teams in the USA, Bangladesh and other countries.")
     + f'<div class="wrap">{"".join(job(j) for j in JOBS)}</div>')

# Research
body = intro("Research", "I study how to keep AI applications and AI agents within safe limits, and how large software systems fail. The papers below are grouped by theme.")
body += section("Themes", rows(THEMES))
for g, ps in PAPERS:
    body += section(g, f'<ol class="papers">{"".join(paper(p) for p in ps)}</ol>')
body += section("Earlier journal and conference papers", f'<ol class="papers small">{"".join(paper(p) for p in EARLIER_PAPERS)}</ol>')
body += section("Talks and service", rows(TALKS))
page("research.html", "Research | Jahidul Arafat", "Research papers by Jahidul Arafat on AI, software supply chains, distributed systems and federated learning.", body)

# Architecture
index = "".join(f'<a href="#{a["id"]}">{t(a["title"])}</a>' for a in ARCH)
tpl = "".join(f"<li><strong>{t(a)}</strong><br>{t(b)}</li>" for a, b in TEMPLATES)
page("architecture.html", "Architecture | Jahidul Arafat", "Architecture designs by Jahidul Arafat: live streaming, grounded AI, multi-agent systems, payments, and multi-region Kubernetes.",
     intro("Architecture", "Five designs, each with the problem, the main decisions and the result. Employer work is shown as a general pattern, without client names, products or internal details.")
     + f'<div class="wrap"><nav class="jump" aria-label="Designs">{index}</nav></div>'
     + "".join(arch(a) for a in ARCH)
     + section("LLM training and serving templates", f'<ul class="tpl">{tpl}</ul>', intro="Eight reference designs for training and serving large language models. [Open the interactive version](https://jahidul-arafat.github.io/genai_model_training_architecture/)."))

# Projects
body = intro("Projects", "Public code and live tools. More repositories are on [GitHub](https://github.com/jahidul-arafat).")
for g, items in REPOS:
    body += section(g, '<ul class="repos">' + "".join(
        f'<li><h3><a href="{l[0][1]}">{t(n)}</a></h3><p>{t(d)}</p><p class="meta">{" ".join(f"<a href={chr(34)}{u}{chr(34)}>{a}</a>" for a, u in l)}</p></li>' for n, d, l in items) + "</ul>")
page("projects.html", "Projects | Jahidul Arafat", "Open-source projects and live tools by Jahidul Arafat.", body)

# About
page("about.html", "About | Jahidul Arafat", "Education, fellowships, skills, teaching and certifications of Jahidul Arafat.",
     intro("About", "I am an engineer, architect and teacher. I have built payment, streaming, e-commerce and public service platforms, led a university department, and now work on making AI systems safe enough to use. I still design and write code myself.")
     + section("Education and fellowships", rows(EDUCATION), "education")
     + section("Skills", rows(SKILLS), "skills")
     + section("Teaching and mentoring", rows(TEACHING), "teaching")
     + section("Certifications", rows(CERTS), "certifications", "Years are shown for each. A range means the certificate had an end date. More are listed on [Credly](https://www.credly.com/users/jahidularafat)."))
print("built", len(PAGES), "pages")
