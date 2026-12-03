#!/usr/bin/env python3
"""Builds the industry ontology pages from the published Pakistan reference designs.

Reads each design's ontology/objects.json from the research repository and writes
ontology/<industry>/index.html. Run again whenever a design is added:  python3 build.py
"""
import datetime, html, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.environ.get("RESEARCH_DIR", os.path.expanduser("~/codeninja-research"))
SITE = "https://codeatoms.ai"

INDUSTRIES = [
    ("oil-and-gas", "Oil and Gas",
     "Safety, storage and pipelines on one model, from the incident register to the tank farm.",
     [("sovereign-hse-pakistan", "Sovereign HSE Watch"),
      ("tank-gauge-integrity-pakistan", "Tank gauging integrity for a fuel terminal"),
      ("dc-interference-gas-pipelines-pakistan", "Corridor Guard for gas pipelines")]),
    ("power-and-utilities", "Power and Utilities",
     "The network and the plant in one picture, from the grid station down to the meter.",
     [("distribution-loss-theft-pakistan", "Distribution loss and theft reduction"),
      ("steam-turbine-condition-monitoring-pakistan", "Turbine Island Watch")]),
    ("agriculture-and-water", "Agriculture and Water",
     "Canals and fields as living objects, from the barrage to the crop cycle.",
     [("canal-irrigation-pakistan", "Canal irrigation water allocation"),
      ("farm-data-dashboard-pakistan", "Field Ledger farm data dashboard")]),
    ("mining", "Mining",
     "A remote site that keeps working when the link does not.",
     [("remote-mine-satellite-pakistan", "A remote mine on a satellite link")]),
    ("steel-and-fertilizer", "Steel and Fertilizer",
     "Heavy process plants, from the historian tag to the weighbridge.",
     [("fertilizer-plant-reliability-pakistan", "Fertilizer plant reliability"),
      ("steel-production-count-pakistan", "Steel Count Ledger")]),
    ("automotive-and-manufacturing", "Automotive and Manufacturing",
     "Every body, weld and torque result traced from the station to the supplier lot.",
     [("weld-assembly-quality-vehicle-plant-pakistan", "Weld and assembly quality in a vehicle plant")]),
]

MARK = ('<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M3 17.5 12 22l9-4.5M3 12.5 12 17l9-4.5" '
        'fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 2 3 6.5 12 11l9-4.5z" fill="#2FBF71"/></svg>')


def e(s):
    return html.escape(str(s), quote=True)


def cap(s):
    s = str(s).strip()
    return s[:1].upper() + s[1:] if s else s


NAV = [("aineko", "Aineko"), ("hyper-ontology", "Hyper Ontology"), ("agents", "Agents"), None,
       ("developers", "Developers"), ("stack", "The Stack"), ("blog", "Blog"), ("about", "About")]


def nav(active=""):
    items = "".join(f'<a href="/ontology/{slug}/">{e(name)}</a>' for slug, name, _, _ in INDUSTRIES)
    links = ""
    for it in NAV:
        if it is None:
            links += f'''    <div class="drop">
      <button type="button" aria-expanded="false">Industries <i>▾</i></button>
      <div class="menu"><p class="mono">Ontology for</p>{items}</div>
    </div>\n'''
        else:
            on = ' class="on" aria-current="page"' if it[0] == active else ""
            links += f'    <a href="/{it[0]}/"{on}>{it[1]}</a>\n'
    return f'''<header class="nav" id="nav">
  <a class="logo" href="/" aria-label="Pakistan Stack">{MARK}<span>PAKISTAN <b>Stack</b></span></a>
  <nav class="links" id="links">
{links}    <a class="m-only" href="{SITE}/contact/">Talk to us</a>
  </nav>
  <a class="btn white" href="{SITE}/contact/">Talk to us</a>
  <button class="burger" type="button" aria-label="Menu" aria-controls="links"><i></i><i></i></button>
</header>'''


def footer(active=""):
    inds = "".join(f'<a href="/ontology/{slug}/">{e(name)}</a>' for slug, name, _, _ in INDUSTRIES)
    return f'''<footer class="foot">
  <div class="foot-in">
    <div class="brand">
      <a class="logo" href="/">{MARK}<span>PAKISTAN <b>Stack</b></span></a>
      <p>AI coding agents for enterprise ontologies.</p>
    </div>
    <div><p class="mono">Platform</p><a href="/aineko/">Aineko</a><a href="/hyper-ontology/">Hyper Ontology</a><a href="/agents/#pragma">Hyper Pragma</a><a href="/agents/#engram">Hyper Engram</a><a href="/developers/">Developers</a><a href="/stack/#sovereign">Sovereign by design</a></div>
    <div><p class="mono">Ontology for</p>{inds}</div>
    <div><p class="mono">The Stack</p><a href="/#idea">The idea</a><a href="/#pov">Point of view</a><a href="/stack/">The four layers</a></div>
    <div><p class="mono">Company</p><a href="/about/">About</a><a href="/blog/">Blog</a><a href="{SITE}/contact/">Contact</a><a href="{SITE}">CodeNinja Atoms</a></div>
  </div>
  <p class="mono legal">Pakistan Stack is a CodeNinja Atoms product</p>
</footer>'''


def load(slug):
    with open(os.path.join(RESEARCH, slug, "ontology", "objects.json")) as f:
        return json.load(f)


def object_card(o, labels):
    props = "".join(f"<li>{e(cap(p))}</li>" for p in o.get("properties", [])[:6])
    links = "".join(f'<li><i>{e(l.get("label", "links to"))}</i> → {e(labels.get(l["to"], l["to"]))}</li>'
                    for l in o.get("links", []))
    states = "".join(f"<span>{e(s)}</span>" for s in o.get("status_vocabulary", []))
    src = o.get("anchored_in") or ""
    out = [f'<article class="obj" data-rise><p class="mono">{e(o.get("kind", "object"))}</p><h3>{e(cap(o["label"]))}</h3>']
    if src:
        out.append(f'<p class="src">Source: {e(cap(src))}</p>')
    if props:
        out.append(f'<ul class="props">{props}</ul>')
    if states:
        out.append(f'<div class="states">{states}</div>')
    if links:
        out.append(f'<ul class="lnks">{links}</ul>')
    out.append("</article>")
    return "".join(out)


def page(slug, name, line, designs):
    data = [(s, t, load(s)) for s, t in designs]
    n_obj = sum(len(d["objects"]) for _, _, d in data)
    n_link = sum(len(o.get("links", [])) for _, _, d in data for o in d["objects"])
    systems = []
    for _, _, d in data:
        for o in d["objects"]:
            a = (o.get("anchored_in") or "").strip()
            if a and cap(a) not in systems:
                systems.append(cap(a))
    blocks = []
    for i, (s, t, d) in enumerate(data, 1):
        labels = {o["id"]: cap(o["label"]) for o in d["objects"]}
        cards = "".join(object_card(o, labels) for o in d["objects"])
        doi = d["paper"].get("doi", "")
        doi_html = f' · DOI {e(doi)}' if doi else ""
        blocks.append(f'''<section class="sec">
  <div class="lab mono"><b>§{i:02d}</b> Reference design <i></i></div>
  <div class="body">
    <h2 class="h" data-type>{e(t)}</h2>
    <p class="lead" data-after>{e(d["paper"]["title"])}.</p>
    <p class="mono meta" data-after>{len(d["objects"])} objects · Pakistan{doi_html}</p>
    <div class="cta" data-after><a class="btn dark" href="{SITE}/{s}/">Read the full design</a></div>
  </div>
</section>
<section class="wide"><div class="objs">{cards}</div></section>''')
    sys_html = "".join(f"<span>{e(x)}</span>" for x in systems)
    others = "".join(f'<a href="/ontology/{s2}/"><span class="mono">Ontology for</span><h3>{e(n2)}</h3><i>→</i></a>'
                     for s2, n2, _, _ in INDUSTRIES if s2 != slug)
    k = len(data) + 1
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ontology for {e(name)} in Pakistan | Pakistan Stack</title>
<meta name="description" content="An ontology for {e(name.lower())} in Pakistan. {e(line)} Built on Hyper Ontology from published reference designs.">
<script>document.documentElement.className='js'</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500&family=Geist+Mono:wght@400&family=Newsreader:opsz,wght@6..72,300;6..72,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body class="sub">
{nav()}
<main>
<section class="film short indhero graph">
  <div class="plate" aria-hidden="true"></div>
  <canvas class="cg" data-focus="{slug}" role="img" aria-label="A graph of the published ontology objects for {e(name)} in Pakistan"></canvas>
  <div class="inner">
    <p class="mono">Ontology for</p>
    <h1 data-type>{e(name)}</h1>
    <p class="filmlead" data-after>{e(line)}</p>
    <div class="cta" data-after>
      <a class="btn white" href="{SITE}/contact/">Request a trial</a>
      <a class="btn line" href="/aineko/">See Aineko work</a>
    </div>
  </div>
</section>

<section class="statement tight">
  <p class="mono">Built from real operations in Pakistan</p>
  <p class="big" data-type>Do not start from an empty page. <span class="soft">Start from an ontology your industry already uses.</span></p>
  <div class="nums" data-after>
    <div><b data-count="{len(data)}">{len(data)}</b><span class="mono">reference designs</span></div>
    <div><b data-count="{n_obj}">{n_obj}</b><span class="mono">objects modelled</span></div>
    <div><b data-count="{n_link}">{n_link}</b><span class="mono">typed links between them</span></div>
    <div><b data-count="{len(systems)}">{len(systems)}</b><span class="mono">sources of record read</span></div>
  </div>
</section>

{"".join(blocks)}

<section class="sec tint">
  <div class="lab mono"><b>§{k:02d}</b> Systems of record <i></i></div>
  <div class="body">
    <h2 class="h" data-type>It reads the systems <em>you already run.</em></h2>
    <p class="lead" data-after>The ontology is a projection of your systems of record, never another copy. These are the sources the designs above read from.</p>
    <div class="syschips" data-after>{sys_html}</div>
  </div>
</section>

<section class="sec">
  <div class="lab mono"><b>§{k + 1:02d}</b> Other industries <i></i></div>
  <div class="body"><h2 class="h" data-type>An ontology for every industry that runs Pakistan.</h2></div>
</section>
<section class="wide"><div class="designs five">{others}</div></section>

<section class="film short end" id="start">
  <div class="plate" aria-hidden="true"></div>
  <div class="inner">
    <p class="mono">Start here</p>
    <h2 data-type>Build your {e(name.lower())} ontology in house.</h2>
    <div class="cta" data-after>
      <a class="btn white" href="{SITE}/contact/">Request a trial</a>
      <a class="btn line" href="/aineko/">See Aineko work</a>
    </div>
  </div>
</section>
</main>
{footer()}
<script src="/graph-data.js"></script>
<script src="/graph.js"></script>
<script src="/site.js"></script>
</body>
</html>
'''


def graph_data():
    """Every published object becomes a node; every typed link becomes an edge."""
    clusters = []
    for slug, name, _, designs in INDUSTRIES:
        nodes, edges = [], []
        for s, t in designs:
            d = load(s)
            base = len(nodes)
            idx = {o["id"]: base + i for i, o in enumerate(d["objects"])}
            for o in d["objects"]:
                nodes.append(cap(o["label"]))
            for o in d["objects"]:
                for l in o.get("links", []):
                    if l["to"] in idx:
                        edges.append([idx[o["id"]], idx[l["to"]]])
        clusters.append({"name": name, "slug": slug, "nodes": nodes, "edges": edges})
    n_published = sum(len(c["nodes"]) for c in clusters)
    # government and knowledge work: not a published design yet, so it links to the public sector section
    g = GOV[:26]
    clusters.append({"name": "Government and Public Finance", "slug": "", "href": "/#state", "nodes": g,
                     "edges": [[i, i + 1] for i in range(len(g) - 1)] + [[i, (i * 5 + 3) % len(g)] for i in range(0, len(g), 3)]})
    with open(os.path.join(HERE, "graph-data.js"), "w") as f:
        f.write("window.PK_GRAPH=" + json.dumps({"clusters": clusters}, separators=(",", ":")) + ";\n")
    return n_published


HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://pakistanstack.com{path}">
{extra}<script>document.documentElement.className='js'</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500&family=Geist+Mono:wght@400&family=Newsreader:opsz,wght@6..72,300;6..72,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
"""

# where each old one page anchor now lives
ANCHORS = {"top": "/", "aineko": "/aineko/", "hyper": "/hyper-ontology/", "agents": "/agents/",
           "developers": "/developers/", "vision": "/stack/", "sovereign": "/stack/#sovereign", "about": "/about/",
           "industries": "/#industries", "idea": "/#idea", "pov": "/#pov", "build": "/#build", "state": "/#state"}


def blocks():
    """The sections are written once, in src/sections.tpl, each under an <!-- NAME --> marker."""
    import re
    src = open(os.path.join(HERE, "src", "sections.tpl")).read()
    body = src[src.index('<main id="top">') + len('<main id="top">'):src.index("</main>")]
    parts = re.split(r"<!-- ([A-Z ]+) -->", body)
    out = {parts[i].strip(): parts[i + 1].strip() for i in range(1, len(parts), 2)}
    state, found = out["PUBLIC SECTOR"].split('<section class="found">')
    out["PUBLIC SECTOR"], out["FOUNDATION"] = state.strip(), '<section class="found">' + found
    for k in out:
        for a, url in ANCHORS.items():
            out[k] = out[k].replace(f'href="#{a}"', f'href="{url}"')
    return out


def renumber(htm):
    import re
    n = [0]

    def sub(m):
        n[0] += 1
        return f"§{n[0]:02d}"
    return re.sub(r"§\d\d", sub, htm)


def hero(kicker, title, lead, cta=True):
    btn = (f'<div class="cta" data-after><a class="btn white" href="{SITE}/contact/">Request a trial</a>'
           f'<a class="btn line" href="/aineko/">See Aineko work</a></div>') if cta else ""
    return f"""<section class="film short pagehero">
  <div class="plate" aria-hidden="true"></div>
  <div class="inner">
    <p class="mono">{kicker}</p>
    <h1 data-type>{title}</h1>
    <p class="filmlead" data-after>{lead}</p>
    {btn}
  </div>
</section>"""


def sec(label, title, lead, extra="", cls="", sid=""):
    i = f' id="{sid}"' if sid else ""
    return f"""<section class="sec {cls}"{i}>
  <div class="lab mono"><b>§00</b> {label} <i></i></div>
  <div class="body">
    <h2 class="h" data-type>{title}</h2>
    <p class="lead" data-after>{lead}</p>
    {extra}
  </div>
</section>"""


def cards(items):
    return '<section class="wide"><div class="designs five">' + "".join(
        f'<a href="{u}"><span class="mono">{k}</span><h3>{t}</h3><i>→</i></a>' for u, k, t in items) + "</div></section>"


GOV = ["Tender", "Bid Evaluation", "Contract Award", "Purchase Order", "Budget Release", "Payment Voucher",
       "Audit Observation", "Sanction Order", "Licence Application", "Permit Renewal", "Tax Assessment",
       "Refund Claim", "Land Record", "Pension Case", "Subsidy Disbursement", "Tariff Petition",
       "Customs Declaration", "Citizen Complaint", "Board Resolution", "Policy Directive", "Vendor Registration",
       "Inspection Notice", "Grant Application", "Payroll Run", "Recruitment Requisition", "Regulatory Filing",
       "Development Scheme", "Receivable", "Court Notice", "Ministry Summary", "Approval Request", "Utility Bill"]


def marquee(alt=False):
    """Two rows of published object names drifting past each other, edge to edge."""
    labs = []
    for _, _, _, designs in INDUSTRIES:
        for sl, _ in designs:
            for o in load(sl)["objects"]:
                l = cap(o["label"])
                if l not in labs and len(l) < 34:
                    labs.append(l)
    # the work of government and the back office sits beside the physical operation
    gov = GOV[::-1] if alt else GOV
    phys = labs[::-1] if alt else labs
    labs = []
    for i in range(max(len(gov), 28)):
        if i < len(gov):
            labs.append(gov[i])
        if i < len(phys):
            labs.append(phys[i])
    half = len(labs) // 2
    rows = ""
    for r, part in enumerate((labs[:half][:28], labs[half:][:28])):
        spans = "".join(f'<span{" class=g" if (i + r) % 3 == 0 else ""}>{e(x)}</span>' for i, x in enumerate(part))
        rows += f'<div class="row{" rev" if r else ""}"><div class="track">{spans}{spans}</div></div>'
    return f'<section class="mq{" tintbg" if alt else ""}" aria-hidden="true">{rows}</section>'


def write(path, title, desc, body, active="", cls="sub", graph=False, head=""):
    out = os.path.join(HERE, path.strip("/"))
    os.makedirs(out, exist_ok=True)
    PAGES.append(path)
    scripts = ('<script src="/graph-data.js"></script>\n<script src="/graph.js"></script>\n' if graph else "") + '<script src="/site.js"></script>'
    with open(os.path.join(out, "index.html"), "w") as f:
        f.write(HEAD.format(title=e(title), desc=e(desc), path=path, extra=head) + f'<body class="{cls}">\n'
                + body[0] + nav(active) + '\n<main id="top">\n' + renumber(body[1]) + "\n</main>\n" + footer(active)
                + "\n" + scripts + "\n</body>\n</html>\n")


def site():
    B = blocks()
    cta = B["CTA FILM"]
    announce = ('<a class="announce" href="/#industries">Eleven open reference designs for Pakistani industry. '
                '<u>Explore the ontologies</u> <span>→</span></a>\n')
    products = sec("The platform", "One agent, one ontology, <em>and everything built on it.</em>",
                   "Each part has its own page. Start with Aineko to watch an ontology being built.") + cards([
        ("/aineko/", "The coding agent", "Aineko"), ("/hyper-ontology/", "The ontology", "Hyper Ontology"),
        ("/agents/", "Agents and memory", "Pragma and Engram"), ("/developers/", "For your engineers", "Developers"),
        ("/stack/", "The four layers", "The Stack")])
    founder = """<section class="founder" id="founder">
  <div class="founder-in">
    <h2 class="h" data-type>Why we are building <em>Pakistan Stack.</em></h2>
    <div class="player" data-after>
      <video id="fvid" poster="/assets/founder-poster.jpg?v=2" preload="none" playsinline controlslist="nodownload">
        <source src="/assets/founder.mp4" type="video/mp4">
      </video>
      <button class="play" type="button" aria-label="Play the video"><i></i><span class="mono">Play · 1 min 54</span></button>
    </div>
    <p class="mono who" data-after>Muhammad Umar · Cofounder, Pakistan Stack</p>
  </div>
</section>"""
    newest = posts()[:3]
    latest = (sec("From the blog", "One problem at a time, <em>solved in the open.</em>",
                  "Each post takes one public problem at a Pakistani institution and shows the design that solves it.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/blog/">Read the blog</a></div>', sid="blog")
              + post_cards(newest)) if newest else ""
    home = "\n\n".join([B["HERO"], marquee(), founder, B["AINEKO"], B["STATEMENT"], B["FOUNDATION"], products,
                        B["PUBLIC SECTOR"], B["POINT OF VIEW"], B["BUILD NOT BUY"], marquee(True), latest,
                        B["INDUSTRIES"], cta])
    write("/", "Pakistan Stack | Transforming Pakistan's State Owned Enterprises with AI",
          "Pakistan Stack transforms Pakistan's state owned enterprises and government institutions with AI. "
          "Our ambitious goal is to save $2 billion in automated decision making.", (announce, home), cls="", graph=True)

    write("/aineko/", "Aineko | The AI Coding Agent for Enterprise Ontologies",
          "Aineko turns a description of your operation into a governed ontology and a working application.",
          ("", "\n\n".join([
              hero("Aineko · The coding agent", "Describe your operation. Aineko builds the ontology.",
                   "Aineko is our AI coding agent. It turns a plain description of how you work into a governed ontology and a working application."),
              B["AINEKO"], B["FACTORY"], cta])), "aineko")

    write("/hyper-ontology/", "Hyper Ontology | Ontology as Code for Pakistani Institutions",
          "Hyper Ontology models your operation as semantics, kinetics, applications and agents. Ontology as Code.",
          ("", "\n\n".join([B["HYPER ONTOLOGY BANNER"], B["PLUGS IN"], cards([
              ("/aineko/", "Built by", "Aineko"), ("/agents/", "Put to work by", "Pragma and Engram"),
              ("/#industries", "Start from", "An industry ontology")]), cta])), "hyper-ontology")

    pragma = sec("Hyper Pragma", "Agents that run the operation, <em>on your rules.</em>",
                 "Pragma puts agents on the ontology. They watch, triage, maintain and audit on a schedule. Every action routes to a rule, a model or a person, and a judge grades each run in plain words.",
                 sid="pragma")
    engram = sec("Hyper Engram", "Memory that makes the next run <em>better than the last.</em>",
                 "Engram keeps what the agents learn. Runs, outcomes and corrections become training signal. Many observations compress into one principle. Skills go into the weights, knowledge stays in memory.",
                 cls="tint", sid="engram")
    write("/agents/", "Agents | Hyper Pragma and Hyper Engram on Your Ontology",
          "Hyper Pragma runs agents on your ontology. Hyper Engram remembers what they learn.",
          ("", "\n\n".join([B["AGENTS FILM"].replace("<h2 data-type>", "<h1 data-type>").replace("</h2>", "</h1>", 1),
                            pragma, engram, B["SOVEREIGN"].replace('id="sovereign"', ""), cta])), "agents")

    write("/developers/", "Developers | Build Ontologies in House with Pakistan Stack",
          "The studio, the repository and the gateway your engineers use to build ontologies in house.",
          ("", "\n\n".join([
              hero("Developers", "Your engineers build it. Your institution owns it.",
                   "A studio to model in, a repository to review in and a gateway your agents call. Ontology as Code, end to end."),
              B["DEVELOPERS"], B["PLUGS IN"], cards([
                  ("/aineko/", "Watch", "Aineko at work"), ("/hyper-ontology/", "Read", "Ontology as Code"),
                  ("/#industries", "Start from", "A reference design")]), cta])), "developers")

    write("/stack/", "The Stack | Four Sovereign Layers for Pakistan",
          "Models, Hyper Ontology, Hyper Pragma and Hyper Engram. Four sovereign layers deployed inside your walls.",
          ("", "\n\n".join([
              hero("The Stack", "Four layers. All of them yours.",
                   "Sovereign models at the base, the ontology above them, agents on the ontology and memory that learns from every run.", cta=False),
              B["VISION"], B["SOVEREIGN"], cta])), "stack")

    write("/about/", "About | Pakistan Stack",
          "Pakistan Stack exists to transform Pakistan's state owned enterprises and government institutions with AI.",
          ("", "\n\n".join([
              hero("About", "Transforming Pakistan with AI.",
                   "Our ambitious goal is to save $2 billion in automated decision making across Pakistan's state owned enterprises and government institutions.", cta=False),
              B["ABOUT"], cta])), "about")
    print("built home and 6 pages")
    sitemap(blog(cta))


# ------------------------------------------------------------------ blog, sitemap, robots
ORIGIN = "https://pakistanstack.com"
INDEXNOW_KEY = "d4d4b1b5a10607ce50fd9056053ff104"
VERIFY = {"google5c8034f5c559d4ab.html": "google-site-verification: google5c8034f5c559d4ab.html"}
PAGES = []  # every path written by write(), for the sitemap
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def nice_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MONTHS[m - 1]} {y}"


def inline(t):
    t = e(t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)


def md(text):
    """A small Markdown reader for posts: headings, quoted lines, lists and paragraphs of one or two lines."""
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l.rstrip() for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        if lines[0].startswith("## "):
            out.append(f"<h2>{inline(lines[0][3:])}</h2>")
        elif all(l.startswith("> ") for l in lines):
            out.append("<blockquote><p>" + "<br>".join(inline(l[2:]) for l in lines) + "</p></blockquote>")
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        else:
            out.append("<p>" + "<br>".join(inline(l) for l in lines) + "</p>")
    return "\n".join(out)


def posts():
    """Posts are data: src/posts/<slug>.md, front matter of key: value lines, then a Markdown body. Newest first."""
    d = os.path.join(HERE, "src", "posts")
    out = []
    for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not name.endswith(".md"):
            continue
        raw = open(os.path.join(d, name)).read()
        _, fm, body = raw.split("---\n", 2)
        meta = dict(l.split(": ", 1) for l in fm.strip().splitlines() if ": " in l)
        meta["slug"], meta["body"], meta["file"] = name[:-3], body.strip(), os.path.join("src", "posts", name)
        out.append(meta)
    return sorted(out, key=lambda m: m["date"], reverse=True)


def post_cards(items):
    return '<section class="wide"><div class="posts">' + "".join(
        f'<a href="/blog/{m["slug"]}/" data-rise><img src="{e(m["cover_photo"])}" alt="{e(m["cover_alt"])}" loading="lazy" width="1600" height="900">'
        f'<span class="mono">{e(nice_date(m["date"]))} · {e(m["institution"])}</span><h3>{e(m["title"])}</h3>'
        f'<p>{e(m["description"])}</p><i>→</i></a>' for m in items) + "</div></section>"


def blog(cta):
    ps = posts()
    for m in ps:
        url = f'{ORIGIN}/blog/{m["slug"]}/'
        img = ORIGIN + m["cover_photo"]
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": m["title"], "description": m["description"],
              "datePublished": m["date"], "dateModified": m["date"], "image": [img], "mainEntityOfPage": url,
              "author": {"@type": "Person", "name": "Muhammad Umar"},
              "publisher": {"@type": "Organization", "name": "Pakistan Stack", "url": ORIGIN,
                            "logo": {"@type": "ImageObject", "url": ORIGIN + "/brand/logo.png"}}}
        head = (f'<meta property="og:type" content="article">\n<meta property="og:title" content="{e(m["title"])}">\n'
                f'<meta property="og:description" content="{e(m["description"])}">\n<meta property="og:url" content="{url}">\n'
                f'<meta property="og:image" content="{img}">\n<meta name="twitter:card" content="summary_large_image">\n'
                f'<meta name="author" content="Muhammad Umar">\n'
                f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')
        links = f'<a class="btn dark" href="{e(m["architecture_url"])}">Read the reference design</a>'
        if m.get("ontology_url"):
            links += f'<a class="btn out" href="{e(m["ontology_url"])}">Open the ontology</a>'
        body = "\n\n".join([
            hero(f'Blog · {e(m["institution"])}', e(m["title"]), e(m["subtitle"]), cta=False),
            f"""<section class="post">
  <article class="post-in">
    <figure class="cover"><img src="{e(m["cover_photo"])}" alt="{e(m["cover_alt"])}" width="1600" height="900">
      <figcaption class="mono">{e(m["cover_credit"])}</figcaption></figure>
    <p class="mono by">{e(nice_date(m["date"]))} · Muhammad Umar · Cofounder, Pakistan Stack</p>
{md(m["body"])}
    <div class="cta">{links}</div>
  </article>
</section>""", cta])
        write(f'/blog/{m["slug"]}/', f'{m["title"]} | Pakistan Stack', m["description"], ("", body), "blog", head=head)
        with open(os.path.join(HERE, "blog", m["slug"], "index.md"), "w") as f:
            f.write(f'# {m["title"]}\n\n{m["subtitle"]}\n\n{nice_date(m["date"])} · Muhammad Umar · Cofounder, Pakistan Stack\n\n'
                    f'Canonical: {url}\n\n{m["body"]}\n')
    index = "\n\n".join([
        hero("Blog", "One problem at a time, solved in the open.",
             "Each post takes one public problem at a Pakistani institution and shows the design that solves it.", cta=False),
        post_cards(ps), cta])
    write("/blog/", "Blog | AI for Pakistan's State Owned Enterprises | Pakistan Stack",
          "One public problem at a Pakistani institution in every post, and the AI design that solves it. "
          "Our ambitious goal is to save $2 billion.", ("", index), "blog")
    print(f"built blog index and {len(ps)} posts")
    return ps


def lastmod(*files):
    """The newest commit date among the files that feed a page; today when a file is not committed yet."""
    days = []
    for f in files:
        r = subprocess.run(["git", "log", "-1", "--format=%cs", "--", f], cwd=HERE, capture_output=True, text=True)
        dirty = subprocess.run(["git", "status", "--porcelain", "--", f], cwd=HERE, capture_output=True, text=True).stdout.strip()
        days.append(datetime.date.today().isoformat() if dirty or not r.stdout.strip() else r.stdout.strip())
    return max(days)


def sitemap(ps):
    base = lastmod("build.py", os.path.join("src", "sections.tpl"))
    by_slug = {f'/blog/{m["slug"]}/': m["file"] for m in ps}
    paths = PAGES + [f"/ontology/{slug}/" for slug, _, _, _ in INDUSTRIES]
    rows = "".join(f"<url><loc>{ORIGIN}{p}</loc><lastmod>{lastmod(by_slug[p]) if p in by_slug else base}</lastmod></url>\n"
                   for p in paths)
    with open(os.path.join(HERE, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + rows + "</urlset>\n")
    with open(os.path.join(HERE, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {ORIGIN}/sitemap.xml\n")
    with open(os.path.join(HERE, INDEXNOW_KEY + ".txt"), "w") as f:
        f.write(INDEXNOW_KEY)
    for name, text in VERIFY.items():  # search engine ownership files; removing one drops the verification
        with open(os.path.join(HERE, name), "w") as f:
            f.write(text)
    print(f"sitemap: {len(paths)} urls")


def main():
    print(f"graph: {graph_data()} objects")
    total = 0
    for slug, name, line, designs in INDUSTRIES:
        out = os.path.join(HERE, "ontology", slug)
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "index.html"), "w") as f:
            f.write(page(slug, name, line, designs))
        total += 1
    print(f"built {total} industry pages")
    site()


if __name__ == "__main__":
    main()
