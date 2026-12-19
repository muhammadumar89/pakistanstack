#!/usr/bin/env python3
"""Builds the industry ontology pages from the published Pakistan reference designs.

Reads each design's ontology/objects.json from the research repository and writes
ontology/<industry>/index.html. Run again whenever a design is added:  python3 build.py
"""
import datetime, html, json, os, re, subprocess, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.environ.get("RESEARCH_DIR", os.path.expanduser("~/codeninja-research"))
SITE = "https://codeatoms.ai"
CONTACT_API = "https://lcll5vyvjrrxp36bihshi3bqoy0sccmd.lambda-url.us-east-1.on.aws/"  # the CodeNinja Atoms contact backend; pakistanstack.com added to its allowed origins 5 Dec 2026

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
       ("developers", "Developers"), ("stack", "The Stack"), ("deploy", "Deploy"), ("blog", "Blog"), ("about", "About")]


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
  <a class="logo" href="/" aria-label="Pakistan Stack">{MARK}<span>PAKISTAN <b>Stack</b></span><small>(a project of CodeNinja)</small></a>
  <nav class="links" id="links">
{links}    <a class="m-only" href="/contact/">Talk to us</a>
  </nav>
  <a class="btn white" href="/contact/">Talk to us</a>
  <button class="burger" type="button" aria-label="Menu" aria-controls="links"><i></i><i></i></button>
</header>'''


def footer(active=""):
    inds = "".join(f'<a href="/ontology/{slug}/">{e(name)}</a>' for slug, name, _, _ in INDUSTRIES)
    return f'''<footer class="foot">
  <div class="foot-in">
    <div class="brand">
      <a class="logo" href="/">{MARK}<span>PAKISTAN <b>Stack</b></span></a>
      <p>AI coding agents for enterprise ontologies. Sovereign AI for Pakistan's institutions.</p>
    </div>
    <div><p class="mono">Platform</p><a href="/aineko/">Aineko</a><a href="/hyper-ontology/">Hyper Ontology</a><a href="/agents/#pragma">Hyper Pragma</a><a href="/agents/#engram">Hyper Engram</a><a href="/developers/">Developers</a><a href="/stack/#sovereign">Sovereign by design</a></div>
    <div><p class="mono">Ontology for</p>{inds}</div>
    <div><p class="mono">The Stack</p><a href="/ai-for-state-owned-enterprises/">AI for state owned enterprises</a><a href="/ai-for-government/">AI for government</a><a href="/sovereign-ai/">Sovereign AI in Pakistan</a><a href="/aviation/">AI for airlines</a><a href="/air-gapped-ai-pakistan/">Air gapped AI</a><a href="/thesis/#idea">The idea</a><a href="/thesis/#pov">Point of view</a><a href="/stack/">The four layers</a></div>
    <div><p class="mono">Company</p><a href="/about/">About</a><a href="/blog/">Blog</a><a href="/contact/">Contact</a></div>
  </div>
  <p class="mono legal">© 2026 Pakistan Stack</p>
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


def ont_desc(name, line):
    """Meta description for an industry ontology page: at least 120 characters, never over 160."""
    d = f"An ontology for {name.lower()} in Pakistan. {line}"
    for tail in (" Built on open reference designs and owned by the institution, inside Pakistan.",
                 " Built on open reference designs and owned by the institution.",
                 " Owned by the institution, inside Pakistan."):
        if len(d) < 125 and len(d + tail) <= 158:
            return d + tail
    return d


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
<meta name="description" content="{e(ont_desc(name, line))}">
<link rel="canonical" href="https://pakistanstack.com/ontology/{slug}/">
{meta_tags(f"/ontology/{slug}/", f"Ontology for {name} in Pakistan | Pakistan Stack", ont_desc(name, line))}<script>document.documentElement.className='js'</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500&family=Geist+Mono:wght@400&family=Newsreader:opsz,wght@6..72,300;6..72,400&display=swap" rel="stylesheet">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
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
      <a class="btn white" href="/contact/">Request a trial</a>
      <a class="btn line" href="/aineko/">See Aineko work</a>
    </div>
  </div>
</section>

<section class="statement tight">
  <p class="mono">Built from real operations in Pakistan</p>
  <p class="big" data-type>Do not start from an empty page. <span class="soft">Start from an ontology your industry already uses.</span></p>
  <div class="nums" data-after>
    <div><b data-count="{len(data)}">{len(data)}</b><span class="mono">reference design{"" if len(data) == 1 else "s"}</span></div>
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
    <p class="lead" data-after>The ontology is a projection of your systems of record, never another copy. By design, {e(name.lower())} records stay with the operator, in Pakistan. These are the sources the designs above read from.</p>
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
    <p class="filmlead" data-after>Built with your engineers and owned by your institution. What it learns about {e(name.lower())} stays with the operator, in Pakistan.</p>
    <div class="cta" data-after>
      <a class="btn white" href="/contact/">Request a trial</a>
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
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/styles.css">
</head>
"""

TITLES = {}  # path -> (title, description), for llms.txt
OG_IMAGE = "https://pakistanstack.com/brand/og.png"
# Google Analytics 4, the pakistanstack.com property's own tag (created 4 Dec 2026). Never the codeatoms.ai id.
GA_ID = "G-63N7ZPZX65"
GA = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
      "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
      f"gtag('js',new Date());gtag('config','{GA_ID}')</script>\n")
ORG = {"@type": "Organization", "@id": "https://pakistanstack.com/#org", "name": "Pakistan Stack",
       "url": "https://pakistanstack.com/", "logo": "https://pakistanstack.com/brand/logo.png",
       "description": "Pakistan Stack (pakistanstack.com) is an AI platform that transforms Pakistan's state owned enterprises and government institutions with AI. It is built so that the models, the data, the decisions and the learning stay with each institution, inside Pakistan.",
       "sameAs": ["https://www.linkedin.com/showcase/pakistanstack", "https://codeatoms.ai"],
       "parentOrganization": {"@type": "Organization", "name": "CodeNinja"}}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


# Plain answers to the questions people and AI engines ask about the name (5 Dec 2026). State what we are.
FAQ = [
    ("What is Pakistan Stack?",
     "Pakistan Stack is an AI platform that transforms Pakistan's state owned enterprises and government institutions. "
     "It gives each institution its own ontology, built by the coding agent Aineko, and AI agents that run on that ontology inside the institution's own walls. "
     "By design, the models, the data, the rules and the learning stay with the institution, inside Pakistan. "
     "Our ambitious goal is to save $2 billion in automated decision making."),
    ("What does sovereign AI mean for Pakistan?",
     "It means Pakistan's institutions hold every part of the AI that decides for them. Open weight models run on hardware they own. "
     "The system is built so that records stay in Pakistan, under Pakistani law. Agents act on an ontology and rules the institution wrote, and a named officer approves each consequential action. "
     "What the system learns improves the institution's own models. It is built with the institution's own engineers, and there is no license to renew."),
    ("Who is building Pakistan Stack?",
     "Pakistan Stack is a fully owned subsidiary of CodeNinja. Its leadership is Muhammad Umar, Mukhtar Ahmad Baig, Adil Khalil and Ibrar Hussain. "
     "Its home is pakistanstack.com."),
    ("How does Pakistan Stack use AI in state owned enterprises?",
     "It builds one governed model of the enterprise: every asset, account, contract and approval. Agents on that model draft routine decisions, "
     "and a named officer approves each one. The system runs on open weight models and hardware the enterprise owns, inside Pakistan. "
     "What it learns stays with the enterprise."),
    ("What does Pakistan Stack include?",
     "Four layers: sovereign open weight models, Hyper Ontology, Hyper Pragma for agents and Hyper Engram for memory. "
     "It publishes open reference designs and ontologies for Pakistani industry, from power and gas to mining, agriculture and manufacturing. "
     "Each layer is held by the institution and runs inside Pakistan."),
]


def faq_section():
    rest = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in FAQ[1:])
    return sec("In brief", "What is <em>Pakistan Stack?</em>", e(FAQ[0][1]), extra=f'<div class="faq" data-after>{rest}</div>', sid="what")


FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}


# Plain answers on the page that owns the country's sovereign AI term (6 Dec 2026). Additions only; nothing above is rewritten.
SOV_QA = [('What is sovereign AI in Pakistan?', 'Sovereign AI in Pakistan is AI that a Pakistani institution owns end to end. The models are open weight models hosted on hardware inside the country, the data stays inside the institution, and what the system learns stays with it.'), ('Why does Pakistan need sovereign AI?', "State owned enterprises and government institutions hold records about citizens, networks and public money. With sovereign AI those records stay inside Pakistan, the institution depends on no foreign model service, and every decision is on the institution's own record."), ('How does an institution in Pakistan build sovereign AI?', "It starts with one operation and one team. Aineko, our coding agent, builds the ontology of that operation with the institution's own engineers. Agents run on it with a named officer approving each action, and the whole system runs on open weight models inside the institution's walls."), ("Who builds sovereign AI for Pakistan's institutions?", "Pakistan Stack brings sovereign AI to Pakistan's state owned enterprises and government institutions. Our ambitious goal is to save $2 billion in automated decision making.")]


def sov_qa():
    rest = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in SOV_QA[1:])
    return sec("In brief", 'Sovereign AI in Pakistan, <em>in plain answers.</em>', e(SOV_QA[0][1]), extra=f'<div class="faq" data-after>{rest}</div>', sid="answers")


def sov_head():
    return globals()["ld"]({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SOV_QA]})


def meta_tags(path, title, desc, image=OG_IMAGE, kind="website"):
    """Open Graph and Twitter tags for every page, breadcrumbs for inner pages, the organisation on home and about."""
    url = "https://pakistanstack.com" + path
    name = title.split(" | ")[0]
    out = (f'<meta property="og:type" content="{kind}">\n<meta property="og:site_name" content="Pakistan Stack">\n'
           f'<meta property="og:title" content="{e(name)}">\n<meta property="og:description" content="{e(desc)}">\n'
           f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{image}">\n'
           f'<meta name="twitter:card" content="summary_large_image">\n')
    if path == "/":
        out += ld({"@context": "https://schema.org", "@graph": [
            ORG, {"@type": "WebSite", "@id": "https://pakistanstack.com/#site", "name": "Pakistan Stack",
                  "url": "https://pakistanstack.com/", "publisher": {"@id": "https://pakistanstack.com/#org"}},
            {"@type": "VideoObject", "name": "Why we are building Pakistan Stack",
             "description": "Muhammad Umar, cofounder of Pakistan Stack, on transforming Pakistan's state owned enterprises and government institutions with AI.",
             "thumbnailUrl": "https://pakistanstack.com/assets/founder-poster.jpg", "contentUrl": "https://pakistanstack.com/assets/founder.mp4",
             "uploadDate": "2026-12-03", "duration": "PT1M54S"}]})
    else:
        parts = [x for x in path.strip("/").split("/") if x]
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Pakistan Stack", "item": "https://pakistanstack.com/"}]
        for i, part in enumerate(parts):
            item = "https://pakistanstack.com/" + "/".join(parts[:i + 1]) + "/"
            label = name if i == len(parts) - 1 else part.replace("-", " ").title()
            if part == "ontology" and i == 0:
                item = "https://pakistanstack.com/#industries"
            crumbs.append({"@type": "ListItem", "position": i + 2, "name": label, "item": item})
        out += ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs})
        if path == "/about/":
            out += ld(dict({"@context": "https://schema.org"}, **ORG))
            out += ld(FAQ_LD)
    return out + GA

# where each old one page anchor now lives
ANCHORS = {"top": "/", "aineko": "/aineko/", "hyper": "/hyper-ontology/", "agents": "/agents/",
           "developers": "/developers/", "vision": "/stack/", "sovereign": "/stack/#sovereign", "about": "/about/",
           "industries": "/#industries", "sovereignty": "/#sovereignty", "idea": "/#idea", "pov": "/#pov", "build": "/#build", "state": "/#state"}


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
    btn = (f'<div class="cta" data-after><a class="btn white" href="/contact/">Request a trial</a>'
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
    TITLES[path] = (title, desc)
    if 'property="og:title"' not in head:
        head = meta_tags(path, title, desc) + head
    else:
        head += GA
    scripts = ('<script src="/graph-data.js"></script>\n<script src="/graph.js"></script>\n' if graph else "") + '<script src="/site.js"></script>'
    with open(os.path.join(out, "index.html"), "w") as f:
        f.write(HEAD.format(title=e(title), desc=e(desc), path=path, extra=head) + f'<body class="{cls}">\n'
                + body[0] + nav(active) + '\n<main id="top">\n' + renumber(body[1]) + "\n</main>\n" + footer(active)
                + "\n" + scripts + "\n</body>\n</html>\n")


def site():
    B = blocks()
    cta = B["CTA FILM"]
    announce = ('<a class="announce" href="/industries/">Eleven open reference designs for Pakistani industry. '
                '<u>Explore the ontologies</u> <span>→</span></a>\n')
    products = sec("The platform", "One agent, one ontology, <em>and everything built on it.</em>",
                   "Each part has its own page. Start with Aineko to watch an ontology being built. Each part serves one end: an institution that owns its AI.") + cards([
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
                  "Each post takes one public problem at a Pakistani institution and shows the design that solves it. Each design is one the institution can build and own.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/blog/">Read the blog</a></div>', sid="blog")
              + post_cards(newest)) if newest else ""

    FEAT = [('Deploy', 'Deploy', "Deploying Open Weight Models Inside Pakistan's Institutions", '/deploy/', '/assets/featured/f0.jpg'), ('Amazon Ergo', 'Frontier Model', 'Amazon Ergo on Hardware the Institution Holds', '/deploy/amazon-ergo/', '/assets/featured/f1.jpg'), ('Sovereign AI', 'Sovereign AI', 'Sovereign AI in Pakistan, Owned End to End', '/sovereign-ai/', '/assets/featured/f2.jpg'), ('Local AI', 'Local AI', 'A 27B Model in 5.93 GB, Running on One Machine', '/deploy/ternary-bonsai-2-5-27b/', '/assets/featured/f3.jpg'), ('Hyper Ontology', 'Hyper Ontology', 'The Institution, Written Down as Code It Owns', '/hyper-ontology/', '/assets/featured/f4.jpg'), ('Industries', 'Industries', 'Reference Designs for Pakistani Industry', '/industries/', '/assets/featured/f5.jpg')]  # 17 Dec 2026 (Umar): the featured strip, ported from codeatoms.ai: chips, large image cards, auto advance
    _arrow = lambda d: f'<svg viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="{d}" stroke="currentColor" stroke-width="1.2"/></svg>'
    platform = ('<section class="featured" id="platform" aria-label="The platform"><div data-glide><div class="fhead"><div class="chips">'
                + "".join(f'<a href="#f{i}" class="{"on" if i == 0 else ""}">{e(ch)}</a>' for i, (ch, _k, _t, _h, _im) in enumerate(FEAT))
                + f'</div><div class="fnav"><button type="button" class="prev" aria-label="Previous">{_arrow("M9 2 4 7l5 5")}</button><button type="button" class="next" aria-label="Next">{_arrow("M5 2l5 5-5 5")}</button></div></div><div class="ftrack">'
                + "".join(f'<a class="card" id="f{i}" href="{h}" draggable="false"><img src="{im}" alt="" width="1600" height="752" loading="{"eager" if i < 2 else "lazy"}" decoding="async" draggable="false"><div class="lbl"><p class="ear">{e(kk)}</p><h3>{e(t)} <span aria-hidden="true">↗</span></h3></div></a>' for i, (_c, kk, t, h, im) in enumerate(FEAT))
                + "</div></div></section>" + FEAT_JS)
    def moved(h):  # 17 Dec 2026: sections moved off the home page keep working links
        return h.replace('href="#aineko"', 'href="/aineko/"').replace('href="#industries"', 'href="/industries/"').replace('href="#idea"', 'href="/thesis/#idea"').replace('href="#pov"', 'href="/thesis/#pov"')
    home = moved("\n\n".join([B["HERO"], platform, B["SOVEREIGNTY"], founder, plat_block(), cta]))
    home = re.sub(r' data-(?:type|after)(?=[ >])', '', home) + GLIDE_JS
    write("/industries/", "Industries: AI Reference Designs for Pakistan | Pakistan Stack", "Open reference designs for Pakistani industry and the public sector: each one an ontology, agents and a named approver, on models the institution holds.",
          ("", "\n\n".join([hero("Industries", "Reference designs for Pakistani industry.", "Each design starts from one public problem and shows the ontology, the agents and the named approver that solve it.", cta=False), B["PUBLIC SECTOR"], B["INDUSTRIES"], cta])))
    write("/thesis/", "The Idea Behind Pakistan Stack | Pakistan Stack", "Why Pakistan's institutions should own the AI that runs them: the idea, the foundation, the point of view and the case for building over buying.",
          ("", "\n\n".join([hero("The idea", "Own the AI that runs you.", "The idea behind Pakistan Stack, the foundation it stands on, and the case for building over buying.", cta=False), B["STATEMENT"], B["FOUNDATION"], B["POINT OF VIEW"], B["BUILD NOT BUY"], cta])))
    write("/", "Pakistan Stack | Transforming State Owned Enterprises with AI",
          "Pakistan Stack transforms Pakistan's state owned enterprises and government with AI. "
          "Our ambitious goal is to save $2 billion in automated decision making.", (announce, home), cls="", graph=True)

    write("/aineko/", "Aineko | The AI Coding Agent for Enterprise Ontologies",
          "Aineko is the AI coding agent of Pakistan Stack. It turns a description of your operation into a governed ontology and a working application you own.",
          ("", "\n\n".join([
              hero("Aineko · The coding agent", "Describe your operation. Aineko builds the ontology.",
                   "Aineko is our AI coding agent. It turns a plain description of how you work into a governed ontology and a working application. It runs on open weight models inside your institution."),
              B["AINEKO"], B["FACTORY"], cta])), "aineko")

    write("/hyper-ontology/", "Enterprise Ontology for Pakistan | Hyper Ontology by Pakistan Stack",
          "Hyper Ontology is the enterprise ontology for Pakistani institutions: semantics, kinetics, applications and agents. Ontology as Code.",
          ("", "\n\n".join([B["HYPER ONTOLOGY BANNER"].replace('<h2 class="h" data-type>Every enterprise', '<h1 class="h" data-type>Every enterprise', 1).replace("writes it down once.</h2>", "writes it down once.</h1>", 1), B["PLUGS IN"], cards([
              ("/aineko/", "Built by", "Aineko"), ("/agents/", "Put to work by", "Pragma and Engram"),
              ("/#industries", "Start from", "An industry ontology")]), cta])), "hyper-ontology")

    pragma = sec("Hyper Pragma", "Agents that run the operation, <em>on your rules.</em>",
                 "Pragma puts agents on the ontology. They watch, triage, maintain and audit on a schedule. Every action routes to a rule, a model or a person, and a judge grades each run in plain words. The rules are the institution's own, and consequential actions wait for a named officer.",
                 sid="pragma")
    engram = sec("Hyper Engram", "Memory that makes the next run <em>better than the last.</em>",
                 "Engram keeps what the agents learn. Runs, outcomes and corrections become training signal. Many observations compress into one principle. Skills go into the weights, knowledge stays in memory. The system is built so that this memory stays inside the institution.",
                 cls="tint", sid="engram")
    write("/agents/", "Agents | Hyper Pragma and Hyper Engram on Your Ontology",
          "Hyper Pragma runs AI agents on your ontology with a named person approving each action. Hyper Engram remembers what they learn, inside your institution.",
          ("", "\n\n".join([B["AGENTS FILM"].replace("<h2 data-type>", "<h1 data-type>").replace("</h2>", "</h1>", 1),
                            pragma, engram, B["SOVEREIGN"].replace('id="sovereign"', ""), cta])), "agents")

    write("/developers/", "Developers | Build Ontologies in House with Pakistan Stack",
          "The studio, the repository and the gateway your engineers use to build ontologies in house. Ontology as Code, owned by your institution in Pakistan.",
          ("", "\n\n".join([
              hero("Developers", "Your engineers build it. Your institution owns it.",
                   "A studio to model in, a repository to review in and a gateway your agents call. Ontology as Code, end to end. The skill to build and run it stays with Pakistani engineers."),
              B["DEVELOPERS"], B["PLUGS IN"], cards([
                  ("/aineko/", "Watch", "Aineko at work"), ("/hyper-ontology/", "Read", "Ontology as Code"),
                  ("/#industries", "Start from", "A reference design")]), cta])), "developers")

    write("/stack/", "The Stack | Four Sovereign Layers for Pakistan",
          "Models, Hyper Ontology, Hyper Pragma and Hyper Engram. Four sovereign layers for Pakistani institutions, deployed inside your walls and owned by you.",
          ("", "\n\n".join([
              hero("The Stack", "Four layers. All of them yours.",
                   "Sovereign models at the base, the ontology above them, agents on the ontology and memory that learns from every run. Each layer is held by the institution and runs inside Pakistan.", cta=False),
              B["VISION"],
              sec("Sovereign layers", "What the institution holds, <em>layer by layer.</em>",
                  "Each layer answers one question of sovereignty. Who holds the model, who owns the meaning, who decides and who keeps the learning.",
                  extra='<ul class="checks" data-after>' + "".join(f"<li><b>{k}</b><span>{v}</span></li>" for k, v in [
                      ("Models and compute", "Open weight models the institution holds and can inspect, on hardware it owns in Pakistan, air gapped where the work requires it."),
                      ("Hyper Ontology", "The institution written down as code it owns. Ontology as Code, in its own repository, readable by its own engineers."),
                      ("Hyper Pragma", "Agents act on rules the institution wrote. A named officer approves each consequential action, and every action is on the record."),
                      ("Hyper Engram", "What the system learns stays with the institution and trains its own models. A better model drops in underneath, and the learning is kept."),
                  ]) + "</ul>"),
              B["SOVEREIGN"], cards([
                  ("/sovereign-ai/", "The thesis", "Sovereign AI for Pakistan"),
                  ("/ai-for-state-owned-enterprises/", "For", "State owned enterprises"),
                  ("/ai-for-government/", "For", "Government institutions"),
                  ("/aineko/", "Built by", "Aineko"), ("/developers/", "Built with", "Your engineers")]), cta])), "stack")

    write("/about/", "About Pakistan Stack | AI for Pakistan's Institutions",
          "About Pakistan Stack, built to transform Pakistan's state owned enterprises and government institutions with AI, inside Pakistan.",
          ("", "\n\n".join([
              hero("About", "Transforming Pakistan with AI.",
                   "Our ambitious goal is to save $2 billion in automated decision making across Pakistan's state owned enterprises and government institutions.", cta=False),
              faq_section(), B["ABOUT"], cta])), "about")

    # ---- the trial form: posts to the CodeNinja Atoms contact backend, marked as Pakistan Stack with the page it came from
    form = """<form class="trial" id="trial-form" novalidate>
<label>Name<input name="fullname" required autocomplete="name"></label>
<label>Work email<input name="email" type="email" required autocomplete="email"></label>
<label>Institution<input name="org" required autocomplete="organization"></label>
<label>Your role<input name="role" autocomplete="organization-title"></label>
<label class="full">Which operation would you like to start with?<textarea name="message" required rows="5"></textarea></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="status" role="status" aria-live="polite"></p>
<button class="btn dark" type="submit" data-label="Send request">Send request</button>
<p class="note">A person reads every request and replies by email. Nothing is published.</p>
</form>
<script>
(function(){var f=document.getElementById('trial-form');if(!f)return;var t0=Date.now(),s=f.querySelector('.status'),b=f.querySelector('button');
try{var st=new URLSearchParams(location.search).get('start');if(st&&!f.message.value)f.message.value='I would like to start with: '+st.slice(0,200)}catch(x){}
var from='';try{var r=document.referrer?new URL(document.referrer):null;if(r&&r.hostname.indexOf('pakistanstack.com')>-1)from=r.pathname}catch(x){}
f.addEventListener('submit',function(e){e.preventDefault();
var d={name:f.fullname.value,email:f.email.value,company:f.org.value,role:f.role.value,message:'[Pakistan Stack] '+f.message.value+(from?' (from page '+from+')':''),website:f.website.value,elapsed:Date.now()-t0,page:location.origin+location.pathname+(from?' from '+from:'')};
b.disabled=true;b.textContent='Sending';s.textContent='';
fetch('""" + CONTACT_API + """',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)}).then(function(r){return r.json()}).then(function(j){
if(j.ok){try{if(window.gtag)gtag('event','generate_lead',{form_id:'trial-form',page_path:from||location.pathname})}catch(x){}
var w=document.createElement('div');w.className='sent';var h=document.createElement('h3');h.textContent='Thank you. Your request is with the Pakistan Stack team.';var p=document.createElement('p');p.textContent='We will reply by email to '+d.email+'.';w.appendChild(h);w.appendChild(p);f.replaceWith(w);return}
s.textContent=j.error||'Something went wrong. Please try again.';b.disabled=false;b.textContent=b.dataset.label})
.catch(function(){s.textContent='We could not send your request. Please try again in a moment.';b.disabled=false;b.textContent=b.dataset.label})});})();
</script>"""
    write("/contact/", "Request a Trial | Talk to Pakistan Stack",
          "Request a trial of Pakistan Stack for a state owned enterprise or government institution. One short form, read by a person, answered by email.",
          ("", "\n\n".join([
              hero("Request a trial", "Start with one operation.",
                   "Tell us the institution and the decision you want to run on rules you own. We reply by email and set up a trial. The trial runs inside your own walls.", cta=False),
              sec("Talk to us", "One short form. <em>A person reads it.</em>",
                  "Our ambitious goal is to save $2 billion in automated decision making, one institution at a time.", extra=form + '<p class="mono">What happens next: <a href="/trial-plan/">the ninety day trial plan</a>, week by week, or <a href="/assets/pakistan-stack-ninety-day-trial-plan.pdf">as a PDF to forward</a>, or <a href="/trial-plan/build/">build the plan for your own operation</a>.</p>', sid="form")])))

    # ---- one owning page per locked search term
    FIN = "https://www.finance.gov.pk/publications/FY_2026_SOE_Biannual_Report%20_6%20Months.pdf"
    PROFIT = "https://profit.pakistantoday.com.pk/2026/10/06/pakistans-loss-making-soes-bleed-rs3428-billion-as-debt-crosses-rs10-trillion"
    NINE = '<ul class="checks" data-after>' + "".join(f"<li><b>{k}</b><span>{v}</span></li>" for k, v in [
        ("Models", "Open weight models the institution holds and can inspect, served inside Pakistan. The endpoint, its price and its behaviour are the institution's own."),
        ("Compute", "Hardware the institution or the country owns, on premises, and air gapped where the work requires it."),
        ("Data", "The system is built so that records stay inside the institution and inside Pakistan, under Pakistani law."),
        ("Meaning", "The ontology is the institution written down as code it owns. Ontology as Code, in its own repository."),
        ("Decisions", "Agents act on rules the institution wrote. A named officer approves each consequential action. Every action is on the record."),
        ("Memory and learning", "What the system learns stays with the institution and trains its own models. Skills go into the weights, knowledge stays in memory."),
        ("Understanding", "The institution can read the ontology, the rules and the record of every run, and inspect the weights it holds. Holding the weights is the start. Understanding what runs is the larger part of ownership."),
        ("Talent", "Built with Pakistani engineers, who own what is built and work with coding agents. The capacity stays in the country."),
        ("Continuity", "There is no license to renew. A better model drops in underneath, and everything learned is kept."),
    ]) + "</ul>"
    sovereign = sec("Sovereign by design", "It runs inside the institution, <em>inside Pakistan.</em>",
                    "Open weight models on hardware the institution owns, air gapped where it needs to be. "
                    "The records never leave, and what the system learns stays with the institution. "
                    "It is built with the institution's own engineers, and there is no license to renew.",
                    extra='<div class="cta" data-after><a class="btn dark" href="/sovereign-ai/">What sovereign AI means for Pakistan</a><a class="btn out" href="/ai-tender-clauses/">AI tender clauses for your request for proposal</a></div>')
    goal = sec("The goal", "Our ambitious goal is to save <em>$2 billion</em> in automated decision making.",
               "One institution at a time, one problem at a time. Autonomy for every institution and less bureaucracy in every decision.",
               cls="tint")
    write("/ai-for-state-owned-enterprises/", "AI for State Owned Enterprises in Pakistan | Pakistan Stack",
          "AI for Pakistan's state owned enterprises: an ontology and agents inside each enterprise. "
          "Our ambitious goal is to save $2 billion.",
          ("", "\n\n".join([
              hero("State owned enterprises", "AI for Pakistan's state owned enterprises.",
                   "Pakistan Stack puts an ontology and AI agents inside each enterprise, so routine decisions run on rules the enterprise owns, with a named officer approving each one. By design, the models, the records and the learning stay in Pakistan."),
              sec("The current state", "The losses are public. <em>The decisions behind them sit in separate systems.</em>",
                  f'In the six months to December 2025, 23 loss making federal enterprises lost Rs342.8 billion, the <a href="{FIN}">Finance Division reported</a>. '
                  f'The report names power distribution, transport and infrastructure as its most significant pressure points, and <a href="{PROFIT}">Profit covered it</a> on 6 October 2026.'),
              sec("How", "One model of the enterprise, <em>built in house.</em>",
                  "Aineko, our coding agent, turns a description of the operation into an ontology: every asset, account, contract and approval in one governed model. "
                  "It reads the systems the enterprise already runs and replaces none of them.", cls="tint"),
              sec("The value", "Agents draft. <em>A named officer decides.</em>",
                  "Agents on the ontology match what was sent with what was billed, rank the cases worth an inspection and draft the correction. "
                  "Every action routes to a rule, a model or a person, and every approval is on the record."),
              cards([("/blog/power-distribution-loss-pakistan/", "Power distribution", "Find the loss, not the village"),
                     ("/blog/railway-derailments-pakistan/", "Railways", "Find the weak point first"),
                     ("/aviation/", "National airline", "AI for airlines in Pakistan"),
                     ("/trial-plan/build/", "Trial plan", "Build your ninety day plan"),
                     ("/ai-board-paper/", "For the board", "The AI board paper"),
                     ("/ai-readiness-state-owned-enterprises/", "Self assessment", "Score your AI readiness"),
                     ("/pakistan-public-asset-incidents/", "The data", "Public asset incidents, a dated register"),
                     ("/ontology/power-and-utilities/", "Ontology for", "Power and Utilities"),
                     ("/ontology/oil-and-gas/", "Ontology for", "Oil and Gas"),
                     ("/aineko/", "Built by", "Aineko"), ("/stack/", "Deployed as", "Four sovereign layers")]),
              sec("The national interest", "The saving stays in Pakistan. <em>So does the system that found it.</em>",
                  "The enterprises that carry the fiscal burden decide faster, and on the record. "
                  "Each one holds its own models, its own ontology and its own memory, so every year of work makes its own system better.", cls="tint"),
              sovereign, goal, cta])))
    write("/ai-for-government/", "AI for Government in Pakistan | Pakistan Stack",
          "AI for government in Pakistan: an ontology of each institution's own work and agents that run on it, inside its own walls.",
          ("", "\n\n".join([
              hero("Government institutions", "AI for government in Pakistan.",
                   "Pakistan Stack gives ministries, regulators and public bodies an ontology of their own work and AI agents that run on it, inside their own walls. It is designed so that every record stays in Pakistan, under Pakistani law."),
              sec("The current state", "Every decision crosses many offices. <em>Each one keeps its own record.</em>",
                  "A tender, a budget release, a licence or a pension case moves through several offices before it is settled. "
                  "Each office holds its part, and no one system shows the whole case."),
              sec("How", "The work of government, <em>modelled as it really runs.</em>",
                  "The ontology holds the tender, the bid evaluation, the contract award, the payment voucher and the audit observation as linked objects. "
                  "Each one is anchored in the system of record it came from.", cls="tint"),
              sec("The value", "Rules decide the routine. <em>Officers decide the rest.</em>",
                  "Agents check each case against the rules, draft the next step and route it to the officer who must approve it. "
                  "Every approval carries the role, the time and a written reason."),
              cards([("/blog/steel-production-count-pakistan/", "Tax administration", "Count every billet"),
                     ("/blog/canal-breach-chashma-pakistan/", "Canal irrigation", "Find the weak reach first"),
                     ("/#state", "The public sector", "Government and public finance"),
                     ("/hyper-ontology/", "The ontology", "Hyper Ontology"), ("/agents/", "Agents and memory", "Pragma and Engram"),
                     ("/ai-for-state-owned-enterprises/", "Also for", "State owned enterprises"),
                     ("/sovereign-ai/", "Deployed as", "Sovereign AI")]),
              sec("The national interest", "Public decisions on systems <em>the state itself holds.</em>",
                  "The rules are the institution's own, written down as code it owns. "
                  "The models run on its own hardware, its engineers build alongside ours, and the system is designed so that the record of every decision stays with the institution.", cls="tint"),
              sovereign, goal, cta])))
    write("/sovereign-ai/", "Sovereign AI in Pakistan | Pakistan Stack",
          "Sovereign AI for Pakistan: open weight models, your own hardware, your own ontology and memory, running inside the country.",
          ("", "\n\n".join([
              hero("Sovereign AI", "Sovereign AI for Pakistan.",
                   "AI that an institution owns end to end: open weight models, its own hardware, its own ontology and its own memory, running inside Pakistan."),
              sec("What sovereign means", "Own the model, the data <em>and what the system learns.</em>",
                  "Sovereign AI is frontier open weight models hosted by the institution itself, in the country. "
                  "Nothing about its customers, its network or its decisions reaches a foreign model service."),
              sec("The parts of sovereignty", "Nine things <em>a Pakistani institution holds.</em>",
                  "Sovereignty is complete when each of these sits with the institution, inside Pakistan.",
                  extra=NINE, cls="tint"),
              sec("The national interest", "The institutions that carry the fiscal burden <em>decide faster, on the record.</em>",
                  "State owned enterprises and public bodies make the decisions that shape the public accounts. "
                  "When those decisions run on systems the country owns, the saving, the data and the skill all stay in Pakistan."),
              sec("Why it matters", "An AI you rent learns for its vendor. <em>One you own learns for you.</em>",
                  "Every run, outcome and correction stays in the institution's memory and makes the next run sharper. "
                  "When a better model ships, the institution swaps the model and keeps everything it learned.", cls="tint"),
              sec("The four layers", "Models, ontology, agents <em>and memory.</em>",
                  "Sovereign models at the base, Hyper Ontology above them, Hyper Pragma agents on the ontology and Hyper Engram memory that learns from every run. Each layer is held by the institution.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/stack/">See the four layers</a></div>'),
              sov_qa(),
              sec("What the rules say, dated", "Pakistan's AI policy, <em>read for an institution.</em>",
                  'The federal cabinet approved the National Artificial Intelligence Policy 2025 on 30 July 2025, '
                  '<a href="https://www.dawn.com/news/1927634">Dawn reported</a>, and <a href="https://tribune.com.pk/story/2558712/cabinet-approves-hajj-2026-national-ai-policies">The Express Tribune</a> covered the same meeting. '
                  'The <a href="https://www.moitt.gov.pk/SiteImage/Policies/National%20AI%20Policy.pdf">policy text</a> is published by the Ministry of IT and Telecommunication.',
                  extra='<div class="faq" data-after>'
                        '<h3>National compute and data</h3><p>The policy plans a national AI compute grid of high performance computing centres, and a national and provincial AI data repository built by upgrading existing public sector data centres.</p>'
                        '<h3>National data security</h3><p>It calls for a national data security policy with security standards, auditing and monitoring, and a defence in depth strategy for national data assets.</p>'
                        '<h3>Sandboxes</h3><p>It sets up AI regulatory sandboxes, with a target of at least 50 enterprises benefiting by 2027.</p>'
                        '<h3>Data governance, in draft</h3><p>The ministry lists a Data Governance Policy 2026 as a draft dated 26 June 2026 on its <a href="https://moitt.gov.pk/Policies">policies page</a>.</p>'
                        '<h3>What it means for an institution</h3><p>An institution that keeps its models, records and learning on its own hardware inside Pakistan is building the same national compute, data and security the policy describes, one operation at a time. Read on 17 December 2026.</p></div>'
                        '<div class="cta" data-after><a class="btn dark" href="/ai-tender-clauses/">AI tender clauses for your request for proposal</a></div>'),
              cards([("/ai-for-state-owned-enterprises/", "For", "State owned enterprises"), ("/ai-for-government/", "For", "Government institutions"),
                     ("/hyper-ontology/", "The ontology", "Hyper Ontology"), ("/agents/", "Agents and memory", "Pragma and Engram"),
                     ("/air-gapped-ai-pakistan/", "Deployed", "Air gapped, inside the plant"),
                     ("/blog/", "One problem at a time", "The blog")]),
              goal, cta])), head=sov_head())
    air = [m for m in posts() if "airline" in m["institution"].lower() or "pia" in m["title"].lower()]
    write("/aviation/", "AI for Airlines in Pakistan | Pakistan Stack",
          "AI for a national airline in Pakistan: disruption recovery, aircraft availability and crew rostering on an ontology the airline owns.",
          ("", "\n\n".join([
              hero("Aviation", "AI for airlines in Pakistan.",
                   "A national carrier runs thousands of decisions a day: which aircraft flies, which crew is legal, which passengers move when the weather closes an airport. Pakistan Stack puts those decisions on one ontology the airline owns, with a named manager approving each one."),
              sec("The decisions", "Three decisions <em>an airline runs every day.</em>",
                  "Each one crosses operations control, engineering, crew and reservations. "
                  "Each one is made today across separate systems, under time pressure."),
              cards([("/blog/flight-disruption-recovery-pia-pakistan/", "Disruption recovery", "Fog closes five airports at once: re plan aircraft, crew and passengers in minutes"),
                     ("/blog/aircraft-availability-pia-pakistan/", "Aircraft availability", "Know which aircraft can fly tomorrow, and why the rest cannot"),
                     ("/contact/?start=" + urllib.parse.quote("AI for crew rostering at a national airline"), "Crew rostering", "Keep every roster legal when the schedule moves")]),
              sec("How", "One model of the airline, <em>built in house.</em>",
                  "Aineko, our coding agent, turns the operation into an ontology: every aircraft, rotation, crew pairing, slot and booking as linked objects. "
                  "It reads the systems the airline already runs and replaces none of them.", cls="tint"),
              sec("The value", "Agents draft the plan. <em>The duty manager decides.</em>",
                  "When the day breaks, agents draft the recovery: which flights to swap, which crew to call, which passengers to rebook. "
                  "Every change routes to a named approver and stays on the record."),
              sec("From the blog", "Airline problems, <em>solved in the open.</em>",
                  "Each post takes one public problem and shows the design an airline could build and own.", cls="tint"),
              post_cards(air) if air else "",
              sec("Sovereign by design", "The airline owns it, <em>inside Pakistan.</em>",
                  "Open weight models on hardware the airline holds. The operational record and what the system learns stay with the airline.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + urllib.parse.quote("AI for a national airline") + '">Request a trial for an airline</a><a class="btn out" href="/sovereign-ai/">What sovereign AI means for Pakistan</a></div>'),
              goal, cta])))
    write("/air-gapped-ai-pakistan/", "Air Gapped AI for Pakistan's Plants and Utilities | Pakistan Stack",
          "Air gapped AI for Pakistan's plants and utilities: one way reads, an offline model registry and a named approver, with nothing leaving the site.",
          ("", "\n\n".join([
              hero("Air gapped AI", "Air gapped AI for Pakistan's plants and utilities.",
                   "A fertilizer plant, a grid control room or a refinery will not open a network path to the outside. Pakistan Stack is designed to run AI inside that perimeter, with no connection out."),
              sec("How it runs", "Nothing leaves the site. <em>Nothing writes back by accident.</em>",
                  "The AI reads the control system through a one way link, so it can see the plant but never change it. "
                  "Models arrive through an offline registry the plant controls, and the last approved version stays in service if an update fails.",
                  extra='<div class="faq" data-after><h3>One way read</h3><p>Plant data flows out of the control network into the AI. Nothing flows back.</p>'
                        '<h3>Offline model registry</h3><p>New open weight models are checked and loaded by the plant\'s own engineers, with no internet connection.</p>'
                        '<h3>Last approved version kept</h3><p>If an update fails its tests, the plant keeps running on the version it already trusts.</p>'
                        '<h3>A named approver</h3><p>Agents draft. A named shift superintendent or control engineer approves every step, on the record.</p></div>'),
              sec("Where it fits", "The plants that carry <em>the national load.</em>",
                  "Urea plants restarting after a gas cut, power distribution companies tracing losses, and oil and gas sites watching safety. "
                  "Each runs on an ontology of its own operation.", cls="tint"),
              cards([("/blog/urea-plant-restart-pakistan/", "Urea plants", "Restart safely when gas returns"),
                     ("/ontology/steel-and-fertilizer/", "Ontology for", "Steel and Fertilizer"),
                     ("/ontology/power-and-utilities/", "Ontology for", "Power and Utilities"),
                     ("/ontology/oil-and-gas/", "Ontology for", "Oil and Gas"),
                     ("https://codeatoms.ai/air-gapped-ai/", "Reference", "Air gapped AI, in depth")]),
              sec("Sovereign by design", "Air gapped is <em>sovereignty you can test.</em>",
                  "The models, the records and what the system learns stay with the institution, inside Pakistan.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + urllib.parse.quote("Air gapped AI for a plant") + '">Request a trial for a plant</a><a class="btn out" href="/sovereign-ai/">What sovereign AI means for Pakistan</a></div>'),
              goal, cta])))
    print("built home and 9 pages")
    ps = blog(cta)
    register(ps, cta, goal)
    trial_plan(cta, goal)
    trial_airline(cta, goal)
    trial_builder(cta, goal)
    cost_of_waiting(cta, goal)
    tender_clauses(cta, goal)
    board_paper(cta, goal)
    readiness(cta, goal)
    deploy_pages(cta, goal)
    platform_pages(cta, goal)
    sitemap(ps)
    llms()


# ------------------------------------------------------------------ blog, sitemap, robots
ORIGIN = "https://pakistanstack.com"
INDEXNOW_KEY = "d4d4b1b5a10607ce50fd9056053ff104"
VERIFY = {"google5c8034f5c559d4ab.html": "google-site-verification: google5c8034f5c559d4ab.html",
          "BingSiteAuth.xml": '<?xml version="1.0"?>\n<users>\n\t<user>46BBC66EF7F3D4373C1B99162097366F</user>\n</users>\n'}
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
        head += globals()["ld"]({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Pakistan Stack", "item": ORIGIN + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": ORIGIN + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": m["title"], "item": url}]})
        links = f'<a class="btn dark" href="/contact/?start={urllib.parse.quote(m["title"])}">Request a trial for this problem</a>'
        links += f'<a class="btn out" href="{e(m["architecture_url"])}">Read the reference design</a>'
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
    <p class="mono more">More from Pakistan Stack: {'<a href="/aviation/">AI for airlines in Pakistan</a> · <a href="/trial-plan/airline/">The airline trial plan</a> · ' if ("airline" in m["institution"].lower() or "pia" in m["title"].lower()) else ''}<a href="/ai-for-government/">AI for government in Pakistan</a> · <a href="/ai-for-state-owned-enterprises/">AI for state owned enterprises in Pakistan</a> · <a href="/sovereign-ai/">Sovereign AI for Pakistan</a> · <a href="/pakistan-public-asset-incidents/">The incident register</a> · <a href="/cost-of-waiting/">The cost of a waiting day</a> · <a href="/trial-plan/">The ninety day trial plan</a></p>
  </article>
</section>""", cta])
        write(f'/blog/{m["slug"]}/', f'{m.get("seo_title") or m["title"]} | Pakistan Stack', m["description"], ("", body), "blog", head=head)
        with open(os.path.join(HERE, "blog", m["slug"], "index.md"), "w") as f:
            f.write(f'# {m["title"]}\n\n{m["subtitle"]}\n\n{nice_date(m["date"])} · Muhammad Umar · Cofounder, Pakistan Stack\n\n'
                    f'Canonical: {url}\n\n{m["body"]}\n')
    index = "\n\n".join([
        hero("Blog", "One problem at a time, solved in the open.",
             "Each post takes one public problem at a Pakistani institution and shows the design that solves it. Each design is one the institution can build and own.", cta=False),
        post_cards(ps),
        '<section class="wide"><p class="mono">Every incident in these posts, with its two sources, is in one table: <a href="/pakistan-public-asset-incidents/">the incident register</a> (CSV and JSON). What one waiting day costs your own operation: <a href="/cost-of-waiting/">the cost of a waiting day</a>.</p></section>',
        cta])
    write("/blog/", "Blog | AI for Pakistan's State Owned Enterprises | Pakistan Stack",
          "One public problem at a Pakistani institution in every post, and the AI design that solves it. "
          "Our ambitious goal is to save $2 billion.", ("", index), "blog")
    print(f"built blog index and {len(ps)} posts")
    return ps


def register(ps, cta, goal):
    """Move 7 (11 Dec 2026): a dated register of the public incidents our posts covered, with CSV and JSON beside it."""
    import csv
    cols = ["post_date", "institution", "what_happened", "what_goes_wrong", "source_url", "corroboration_url", "design_url", "post_url"]
    recs = [dict(zip(cols, [m["date"], m["institution"], m["description"], m["problem"], m["source_url"], m["corroboration_url"],
                             m["architecture_url"], f'{ORIGIN}/blog/{m["slug"]}/'])) for m in ps]
    with open(os.path.join(HERE, "pakistan-public-asset-incidents.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(recs)
    newest = max(m["date"] for m in ps)
    with open(os.path.join(HERE, "pakistan-public-asset-incidents.json"), "w") as fh:
        json.dump({"name": "Public asset incidents in Pakistan, a dated register", "url": ORIGIN + "/pakistan-public-asset-incidents/",
                   "as_of": newest, "source": "each row restates only what two published outlets reported, as linked in the row",
                   "license": "CC BY 4.0", "publisher": "Pakistan Stack", "incidents": recs}, fh, indent=1, ensure_ascii=False)
    host = lambda u: urllib.parse.urlparse(u).netloc.replace("www.", "")
    rows = "".join(f'<tr><td class="mono">{e(nice_date(m["date"]))}</td><td>{e(m["institution"])}</td><td>{e(m["description"])}</td>'
                   f'<td><a href="{e(m["source_url"])}">{e(host(m["source_url"]))}</a><br><a href="{e(m["corroboration_url"])}">{e(host(m["corroboration_url"]))}</a></td>'
                   f'<td><a href="/blog/{m["slug"]}/">{e(m["title"].split(":")[0])}</a></td></tr>' for m in ps)
    table = ('<section class="wide"><div class="reg"><table><thead><tr><th>Post</th><th>Institution</th><th>What happened</th>'
             '<th>Two sources</th><th>The design</th></tr></thead><tbody>' + rows + '</tbody></table>'
             f'<p class="mono">As of {nice_date(newest)}. Each row restates only what two published outlets reported, linked in the row. The date is when our post was published.</p>'
             '<p class="mono">Download the data: <a href="/pakistan-public-asset-incidents.csv">CSV</a> · <a href="/pakistan-public-asset-incidents.json">JSON</a>. '
             f'Free to reuse under CC BY 4.0. Cite as: Pakistan Stack, Public asset incidents in Pakistan, {nice_date(newest)}, pakistanstack.com.</p></div></section>')
    dataset = ld({"@context": "https://schema.org", "@type": "Dataset", "name": "Public asset incidents in Pakistan, a dated register",
                  "description": "Public incidents at Pakistani state owned enterprises and public institutions, each with two published sources and the AI design that answers it.",
                  "url": ORIGIN + "/pakistan-public-asset-incidents/", "dateModified": newest, "creator": {"@type": "Organization", "name": "Pakistan Stack", "url": ORIGIN},
                  "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by/4.0/", "spatialCoverage": "Pakistan",
                  "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": ORIGIN + "/pakistan-public-asset-incidents.csv"},
                                   {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": ORIGIN + "/pakistan-public-asset-incidents.json"}],
                  "variableMeasured": cols})
    write("/pakistan-public-asset-incidents/", "Public Asset Incidents in Pakistan, a Dated Register | Pakistan Stack",
          "A dated register of public incidents at Pakistan's state owned enterprises and institutions, each with two sources and the AI design that answers it.",
          ("", "\n\n".join([
              hero("The register", "Public asset incidents in Pakistan, in one table.",
                   "Every public incident our posts have covered: a derailment, a canal breach, a gas loss, a grounded fleet. Each row has two published sources and the design that would answer it.", cta=False),
              table,
              sec("How to read it", "One incident, <em>one design that answers it.</em>",
                  "Each row links the two outlets that reported the facts and the post that shows how an institution would solve the problem with AI it owns. "
                  "The register grows by one row with every post.", cls="tint"),
              sec("Why it matters", "Every incident is a decision <em>that can be made earlier.</em>",
                  "When the records an institution already holds sit on one ontology, the warning shows before the next incident. "
                  "A named officer approves every action, on the record.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + urllib.parse.quote("A problem from the incident register") + '">Request a trial for one of these problems</a><a class="btn out" href="/trial-plan/">The ninety day trial plan</a><a class="btn out" href="/cost-of-waiting/">The cost of a waiting day</a></div>'),
              goal, cta])), head=dataset)


def trial_plan(cta, goal):
    """Move 10 (12 Dec 2026): what a ninety day trial at a Pakistani institution looks like, printable, for a sponsor to forward."""
    phases = [
        ("Weeks 1 to 3", "One operation, modelled.", "Our engineers sit with the institution's own people and write one operation down as an ontology with Aineko: the assets, the people, the rules and the decisions. The records the institution already holds are connected where they sit, inside its walls."),
        ("Weeks 4 to 8", "Agents draft, an officer approves.", "Agents run on the institution's own rules and draft each decision in that operation. The named approving officer accepts, changes or rejects every draft, and every action is on the record."),
        ("Weeks 9 to 13", "Measured against its own baseline.", "The institution measures the operation against the baseline it recorded in week one, with its own numbers. The sponsor decides what comes next on that record."),
    ]
    roles = [("Sponsor", "A senior leader who owns the operation and decides at day ninety."),
             ("Approving officer", "The named officer who approves every consequential action the agents draft."),
             ("Two engineers", "The institution's own engineers, who build with ours and own what is built.")]
    owns = ["The ontology of the operation, as code in the institution's own repository (Ontology as Code)",
            "The rules the agents follow, written by the institution",
            "The record of every draft, approval and action in the trial",
            "The models and everything they learned, inside the institution and inside Pakistan",
            "The baseline and the measurement, in the institution's own numbers"]
    ph = '<ol class="steps" data-after>' + "".join(f"<li><p class=\"mono\">{e(w)}</p><h3>{e(t)}</h3><p>{e(d)}</p></li>" for w, t, d in phases) + "</ol>"
    # Move 13 (13 Dec 2026): one worked example per sector the team offers trials in; no institution named
    examples = [
        ("A national shipping line", "Vessel turnaround in port",
         "Weeks 1 to 3: the vessel, the berth window, the cargo plan and the turnaround steps are written down as an ontology.",
         "Weeks 4 to 8: agents draft the next turnaround plan and flag the step that will run late; the operations manager approves each plan.",
         "Weeks 9 to 13: hours alongside per call, against the baseline the line recorded in week one.", "https://codeatoms.ai/port-digital-twin/", "Port digital twin reference design"),
        ("Gas transmission", "Pipeline integrity near a high voltage electrode station",
         "Weeks 1 to 3: pipeline segments, test posts, readings and the mitigation rules are written down as an ontology.",
         "Weeks 4 to 8: agents draft the segments to survey next and the mitigation for each reading out of range; the integrity engineer approves each draft.",
         "Weeks 9 to 13: segments surveyed and readings out of range closed, against the week one baseline.", "https://codeatoms.ai/dc-interference-gas-pipelines-pakistan/", "Corridor Guard, a Pakistan reference design"),
        ("Fuel distribution", "Depot stock and tank level integrity",
         "Weeks 1 to 3: tanks, gauges, receipts and dispatches at one terminal are written down as an ontology.",
         "Weeks 4 to 8: agents reconcile gauge levels with receipts and dispatches each shift and draft the follow up for every gap; the terminal manager approves each one.",
         "Weeks 9 to 13: unexplained stock gaps per month, against the week one baseline.", "https://codeatoms.ai/tank-gauge-integrity-pakistan/", "Tank gauging integrity, a Pakistan reference design"),
    ]
    ex = '<div class="faq" data-after>' + "".join(
        f'<h3>{e(sector)}: {e(op)}</h3><p>{e(a)}</p><p>{e(b)}</p><p>{e(c)}</p><p class="mono">Reference: <a href="{e(u)}">{e(lbl)}</a></p>'
        for sector, op, a, b, c, u, lbl in examples) + '</div>'
    pdf = '/assets/pakistan-stack-ninety-day-trial-plan.pdf'

    rl = '<ul class="checks" data-after>' + "".join(f"<li><b>{e(k)}</b><span>{e(v)}</span></li>" for k, v in roles) + "</ul>"
    ow = '<ul class="checks" data-after>' + "".join(f"<li><b>Owned</b><span>{e(x)}</span></li>" for x in owns) + "</ul>"
    start = urllib.parse.quote("Ninety day trial")
    howto = ld({"@context": "https://schema.org", "@type": "HowTo", "name": "A ninety day AI trial at a Pakistani institution",
                "totalTime": "P13W", "url": ORIGIN + "/trial-plan/",
                "step": [{"@type": "HowToStep", "position": i + 1, "name": f"{w}: {t}", "text": d} for i, (w, t, d) in enumerate(phases)]})
    write("/trial-plan/", "A Ninety Day AI Trial for a Pakistani Institution | Pakistan Stack",
          "What a ninety day Pakistan Stack trial at a state owned enterprise looks like: three phases, four named roles, and what the institution owns on day ninety.",
          ("", "\n\n".join([
              hero("The trial plan", "A ninety day AI trial, week by week.",
                   "One operation at a state owned enterprise or government institution, run on rules the institution owns. This page is written to be printed and forwarded to the person who decides.", cta=False),
              sec("Three phases", "Thirteen weeks, <em>one operation.</em>", "Each phase ends with something the institution can see and keep.", extra=ph + '<p class="mono" data-after>Choose your own institution and operation: <a href="/trial-plan/build/">build your trial plan</a>.</p>'),
              sec("Worked examples", "One operation <em>in three sectors.</em>", "The same thirteen weeks, written out for the sectors where trials are offered now. Each example is one operation, chosen by the institution.", extra=ex + '<p class="mono" data-after>For a national airline, the plan is written out in full: <a href="/trial-plan/airline/">the airline disruption recovery trial</a>.</p>', sid="examples"),
              sec("Four roles", "The institution names <em>four people.</em>", "A sponsor, an approving officer and two engineers. Our team works beside them.", extra=rl, cls="tint"),
              sec("Day ninety", "What the institution <em>owns on day ninety.</em>", "Everything built in the trial stays with the institution, inside Pakistan.", extra=ow),
              sec("Start", "Forward this page, <em>or request the trial.</em>",
                  "Tell us the institution and the operation. A person reads every request and replies by email.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + start + '">Request a ninety day trial</a><a class="btn out" href="' + pdf + '">Download the plan as a PDF</a><a class="btn out" href="/pakistan-public-asset-incidents/">See the problems in the register</a><a class="btn out" href="/ai-tender-clauses/">AI tender clauses</a><a class="btn out" href="/ai-board-paper/">The AI board paper</a></div>'),
              goal, cta])), head=howto)


AIRLINE_FACTS = [  # move 16 (14 Dec 2026): dated facts from the three airline posts' cited sources; (date, fact, post slug, source)
    ("2026-11-05", "The national airline told lawmakers that 17 to 18 aircraft were flying and 14 were waiting for engines and parts.",
     "aircraft-availability-pia-pakistan", "https://www.brecorder.com/news/40447489"),
    ("2026-11-25", "Two leased aircraft stopped flying without notice, and wide body aircraft were moved onto the UK routes overnight.",
     "fleet-reassignment-pia-pakistan", "https://www.dawn.com/news/2047053"),
    ("2026-12-05", "Fog disrupted flights at five airports at once and three flights were diverted into Islamabad.",
     "flight-disruption-recovery-pia-pakistan", "https://www.dawn.com/news/2049141"),
]
AIRLINE_PDF = "/assets/pakistan-stack-airline-trial-plan.pdf"


def trial_airline(cta, goal):
    """Move 16 (14 Dec 2026): the ninety day trial worked through for a national airline, one operation: disruption recovery."""
    phases = [
        ("Weeks 1 to 3", "One rotation, modelled.",
         "Our engineers sit with the airline's operations control team and write one rotation down as an ontology with Aineko: the aircraft, the crews and their duty limits, the slots, the maintenance windows and the rules for recovering a cancelled leg. "
         "The airline records its week one baseline: the minutes from a disruption to a recovered schedule."),
        ("Weeks 4 to 8", "Agents draft the recovery, the controller decides.",
         "For each disruption on that rotation, agents draft the recovery: which aircraft and which crew cover the cancelled leg, and what moves with them. "
         "The duty operations controller accepts, changes or rejects every draft, and every action is on the record."),
        ("Weeks 9 to 13", "Minutes to a recovered schedule.",
         "The airline measures the minutes from each disruption to a recovered schedule against its week one baseline, with its own numbers. The sponsor decides what comes next on that record."),
    ]
    roles = [("Sponsor", "The head of operations, who owns the rotation and decides at day ninety."),
             ("Approving officer", "The duty operations controller, who approves every recovery the agents draft."),
             ("Two engineers", "The airline's own engineers, who build with ours and own what is built.")]
    owns = ["The ontology of the rotation, as code in the airline's own repository (Ontology as Code)",
            "The recovery rules the agents follow, written by the airline",
            "The record of every disruption, draft, approval and action in the trial",
            "The models and everything they learned, inside the airline and inside Pakistan",
            "The baseline and the measurement, in the airline's own numbers"]
    ph = '<ol class="steps" data-after>' + "".join(f"<li><p class=\"mono\">{e(w)}</p><h3>{e(t)}</h3><p>{e(d)}</p></li>" for w, t, d in phases) + "</ol>"
    facts = '<div class="faq" data-after>' + "".join(
        f'<h3>{e(nice_date(d))}</h3><p>{e(f)}</p><p class="mono"><a href="/blog/{s}/">Read the piece</a> · <a href="{e(u)}">Source</a></p>'
        for d, f, s, u in AIRLINE_FACTS) + '</div>'
    rl = '<ul class="checks" data-after>' + "".join(f"<li><b>{e(k)}</b><span>{e(v)}</span></li>" for k, v in roles) + "</ul>"
    ow = '<ul class="checks" data-after>' + "".join(f"<li><b>Owned</b><span>{e(x)}</span></li>" for x in owns) + "</ul>"
    start = urllib.parse.quote("Ninety day trial: airline disruption recovery")
    howto = ld({"@context": "https://schema.org", "@type": "HowTo", "name": "A ninety day AI trial for a national airline: disruption recovery",
                "totalTime": "P13W", "url": ORIGIN + "/trial-plan/airline/",
                "step": [{"@type": "HowToStep", "position": i + 1, "name": f"{w}: {t}", "text": d} for i, (w, t, d) in enumerate(phases)]})
    write("/trial-plan/airline/", "A Ninety Day AI Trial for a National Airline | Pakistan Stack",
          "A ninety day Pakistan Stack trial for a national airline: one rotation, disruption recovery drafted by agents, approved by the duty operations controller.",
          ("", "\n\n".join([
              hero("The airline trial plan", "Ninety days to recover a disrupted day faster.",
                   "One operation at a national airline: when a leg is cancelled, which aircraft and which crew cover it. Written to be printed and forwarded to the person who decides.", cta=False),
              sec("Why this operation", "Three disruptions <em>in five weeks.</em>",
                  "Each was reported in the national press. Each piece below works through one of them, and the decision about which aircraft and crew fly next.", extra=facts, cls="tint"),
              sec("Three phases", "Thirteen weeks, <em>one rotation.</em>", "Each phase ends with something the airline can see and keep.", extra=ph),
              sec("Four roles", "The airline names <em>four people.</em>", "A sponsor, an approving officer and two engineers. Our team works beside them.", extra=rl, cls="tint"),
              sec("Day ninety", "What the airline <em>owns on day ninety.</em>", "Everything built in the trial stays with the airline, inside Pakistan.", extra=ow),
              sec("Start", "Forward this plan, <em>or request this trial.</em>",
                  "The request arrives with the operation already named. A person reads every request and replies by email.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + start + '">Request this trial</a><a class="btn out" href="' + AIRLINE_PDF + '">Download the plan as a PDF</a><a class="btn out" href="/trial-plan/">The general trial plan</a><a class="btn out" href="/aviation/">AI for airlines in Pakistan</a></div>'),
              goal, cta])), head=howto)


TRIAL_OPS = {  # move 19 (15 Dec 2026): operations already written on the site; (operation, approving officer, baseline measure, piece slug or None)
    "A national airline": [
        ("Disruption recovery", "the duty operations controller", "minutes from a disruption to a recovered schedule", "flight-disruption-recovery-pia-pakistan"),
        ("Fleet reassignment when an aircraft is withdrawn", "the head of operations", "hours from a withdrawn aircraft to an approved fleet plan", "fleet-reassignment-pia-pakistan"),
        ("Returning grounded aircraft to service", "the head of engineering", "days each grounded aircraft waits for its engine or parts", "aircraft-availability-pia-pakistan"),
    ],
    "Gas transmission and distribution": [
        ("Excavation near high pressure lines", "the network engineer on duty", "digging permits checked against the line records before work starts", "excavation-gas-line-strikes-pakistan"),
        ("Pipeline integrity near a high voltage electrode station", "the integrity engineer", "segments surveyed and readings out of range closed", None),
        ("Gas distribution losses", "the distribution zone engineer", "the gap between gas bought and gas billed, by zone", "gas-distribution-loss-pakistan"),
    ],
    "Fuel distribution": [
        ("Depot stock cover", "the terminal manager", "days of stock cover known at each shift, against the count by hand", "fuel-stock-cover-pakistan"),
        ("Tank level integrity", "the terminal manager", "unexplained stock gaps per month", None),
    ],
    "Power": [
        ("Power distribution losses", "the subdivision engineer", "the gap between energy sent into each feeder and energy billed", "power-distribution-loss-pakistan"),
        ("Power plant cyber defense", "the named shift engineer", "instructions checked against the plant's own records before they run", "power-plant-cyber-defense-pakistan"),
    ],
    "Railway": [
        ("Derailment prevention", "the divisional engineer", "weak points found and repaired before an inquiry, by section", "railway-derailments-pakistan"),
    ],
    "Port and shipping": [
        ("Vessel turnaround in port", "the operations manager", "hours alongside per call", None),
    ],
}


def trial_phases(op, officer, measure):
    return [("Weeks 1 to 3", "One operation, modelled.",
             f"{op}: the assets, the people, the rules and the decisions are written down as an ontology with Aineko, on the institution's own records, inside its walls. Week one records the baseline: {measure}."),
            ("Weeks 4 to 8", "Agents draft, an officer approves.",
             f"Agents draft each decision in {op[0].lower() + op[1:]}. {officer[0].upper() + officer[1:]} accepts, changes or rejects every draft, and every action is on the record."),
            ("Weeks 9 to 13", "Measured against its own baseline.",
             f"The institution measures {measure} against week one, with its own numbers. The sponsor decides what comes next on that record.")]


def trial_builder(cta, goal):
    """Move 19 (15 Dec 2026): a reader picks the kind of institution and one operation; the page writes the thirteen weeks and a prefilled request."""
    data = {k: [{"op": o, "officer": a, "measure": m, "piece": ("/blog/" + p + "/") if p else "",
                 "phases": trial_phases(o, a, m)} for o, a, m, p in v] for k, v in TRIAL_OPS.items()}
    kinds = "".join(f'<option value="{e(k)}">{e(k)}</option>' for k in TRIAL_OPS)
    form = ('<div class="builder" data-after><p><label for="tb-kind"><b>The institution</b></label><br><select id="tb-kind">' + kinds + '</select></p>'
            '<p><label for="tb-op"><b>The operation</b></label><br><select id="tb-op"></select></p>'
            '<div id="tb-out" aria-live="polite"></div>'
            '<div class="cta"><a class="btn dark" id="tb-req" href="/contact/">Request this trial</a><a class="btn out" href="/trial-plan/">The general trial plan</a><a class="btn out" href="/cost-of-waiting/">The cost of a waiting day</a></div></div>')
    noscript = "<noscript>" + "".join(
        f'<h3>{e(k)}: {e(r["op"])}</h3><ol>' + "".join(f"<li><b>{e(w)}</b> {e(d)}</li>" for w, t, d in r["phases"]) + "</ol>"
        f'<p><a href="/contact/?start={urllib.parse.quote(k + ": " + r["op"])}">Request this trial</a></p>'
        for k, rows in data.items() for r in rows) + "</noscript>"
    js = ("<script>(function(){var D=" + json.dumps(data) + ";var k=document.getElementById('tb-kind'),o=document.getElementById('tb-op'),out=document.getElementById('tb-out'),q=document.getElementById('tb-req');"
          "function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}"
          "function ops(){o.innerHTML='';D[k.value].forEach(function(r,i){var x=document.createElement('option');x.value=i;x.textContent=r.op;o.appendChild(x)});show()}"
          "function show(){var r=D[k.value][+o.value||0];var h='<ol class=\"steps\">';r.phases.forEach(function(p){h+='<li><p class=\"mono\">'+esc(p[0])+'</p><h3>'+esc(p[1])+'</h3><p>'+esc(p[2])+'</p></li>'});h+='</ol>';"
          "h+='<p class=\"mono\">Approving officer: '+esc(r.officer)+'. Week one baseline: '+esc(r.measure)+'.'+(r.piece?' <a href=\"'+r.piece+'\">Read the piece on this problem</a>':'')+'</p>';out.innerHTML=h;"
          "q.href='/contact/?start='+encodeURIComponent(k.value+': '+r.op)}"
          "k.addEventListener('change',ops);o.addEventListener('change',show);"
          "q.addEventListener('click',function(){try{if(window.gtag)gtag('event','trial_builder_request',{institution:k.value,operation:D[k.value][+o.value||0].op})}catch(x){}});ops()})();</script>")
    write("/trial-plan/build/", "Build Your Ninety Day AI Trial Plan | Pakistan Stack",
          "Choose your kind of institution and one operation, and see the ninety day Pakistan Stack trial for it, with the approving officer and the week one baseline.",
          ("", "\n\n".join([
              hero("Build your trial plan", "Your institution, your operation, ninety days.",
                   "Choose the kind of institution and one operation. The page writes out the thirteen weeks, the officer who approves, and the baseline you measure against.", cta=False),
              sec("The builder", "Two choices, <em>one plan.</em>", "Every operation here is one the site already works through. The request arrives with your operation already named.", extra=form + noscript + js),
              goal, cta])))


BRAND_MD = ("## What is Pakistan Stack?\n\n"  # ep12 (13 Dec 2026): answer the brand question on the home page copy itself
            "Pakistan Stack (pakistanstack.com) is an AI platform built to transform the state owned enterprises "
            "and government institutions of Pakistan with AI. Each institution holds its own models, data, decisions and learning, inside Pakistan. "
            "Our ambitious goal is to save $2 billion in automated decision making.\n\n")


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


class _Text(__import__("html.parser").parser.HTMLParser):
    """The readable text of a built page's <main>, as Markdown."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.on, self.skip, self.tag = [], False, 0, ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.on = True
        if tag in ("script", "style", "canvas", "svg", "button"):
            self.skip += 1
        if self.on and not self.skip and tag in ("h1", "h2", "h3", "p", "li", "article", "section", "blockquote", "figcaption", "span", "div", "a"):
            self.tag = tag
            if tag in ("h1", "h2", "h3"):
                self.out.append("\n\n" + "#" * int(tag[1]) + " ")
            elif tag in ("p", "li", "blockquote", "figcaption", "article"):
                self.out.append("\n\n" + ("- " if tag == "li" else ""))
            else:
                self.out.append(" ")

    def handle_endtag(self, tag):
        if tag == "main":
            self.on = False
        if tag in ("script", "style", "canvas", "svg", "button"):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if self.on and not self.skip and data.strip():
            self.out.append(data.strip() + " ")


def page_text(path):
    raw = open(os.path.join(HERE, path.strip("/"), "index.html")).read()
    raw = re.sub(r'<section class="mq.*?</section>', "", raw, flags=re.S)  # the marquee is decoration
    t = _Text()
    t.feed(raw)
    txt = re.sub(r"[ \t]+", " ", "".join(t.out))
    return re.sub(r"\n\s*\n\s*", "\n\n", txt).strip()


def llms():
    """llms.txt, llms-full.txt and a Markdown copy beside every page, for AI engines and agents."""
    order = sorted(TITLES, key=lambda p: (p != "/", p.startswith("/blog/"), p.startswith("/ontology/"), p))
    lines = ["# Pakistan Stack", "",
             "> Pakistan Stack transforms Pakistan's state owned enterprises and government institutions with AI. "
             "The system is built so that the models, the data, the decisions and the learning stay with each institution, inside Pakistan. "
             "Our ambitious goal is to save $2 billion in automated decision making.",
             ""]
    for q, a in FAQ:
        lines += [f"## {q}", "", a, ""]
    lines += ["## Pages", ""]
    full = ["# Pakistan Stack", "", lines[2], ""]
    for q, a in FAQ:
        full += [f"## {q}", "", a, ""]
    for p in order:
        title, desc = TITLES[p]
        lines.append(f"- [{title.split(' | ')[0]}]({ORIGIN}{p}index.md): {desc}")
        body = page_text(p)
        if not (p.startswith("/blog/") and p != "/blog/"):  # posts already carry a hand written Markdown copy
            with open(os.path.join(HERE, p.strip("/"), "index.md"), "w") as f:
                f.write(f"Canonical: {ORIGIN}{p}\n\n" + (BRAND_MD if p == "/" else "") + f"{body}\n")
        full += ["", "---", "", f"Source: {ORIGIN}{p}", "", body]
    lines += ["", "## Contact", "", "- [Talk to us](https://pakistanstack.com/contact/)", ""]
    with open(os.path.join(HERE, "llms.txt"), "w") as f:
        f.write("\n".join(lines))
    with open(os.path.join(HERE, "llms-full.txt"), "w") as f:
        f.write("\n".join(full) + "\n")
    print(f"llms: {len(order)} pages")


WAITS = [  # move 22 (16 Dec 2026): what waits in an operation; only facts already published on the site. (kind, unit noun, public example, source label, source url, piece slug, trial start)
    ("Ships waiting off port for a berth", "ships", "About fifteen ships waited off Karachi Port for a dry cargo berth in early December 2026, most of them costing about $30,000 a day.", "Business Recorder", "https://www.brecorder.com/news/40452668/congestion-at-ports-is-a-nightmare-haleem", "karachi-port-berth-waits-pakistan", "Port and shipping: Berth and yard planning"),
    ("Aircraft on the ground waiting for engines or parts", "aircraft", "When the national airline was privatised, 15 aircraft were flying and 16 were grounded.", "Business Recorder", "https://www.brecorder.com/news/40447489", "aircraft-availability-pia-pakistan", "A national airline: Returning grounded aircraft to service"),
    ("Fuel depots waiting on an uplift below their stock cover", "depots", "Diesel stocks at oil marketing companies fell below twenty days of cover.", "The Express Tribune", "https://tribune.com.pk/story/2628846/diesel-stocks-at-omcs-fall-below-20-day-cover", "fuel-stock-cover-pakistan", "Fuel distribution: Depot stock cover"),
    ("Trains held after a derailment", "trains", "The Shalimar Express left the track at Lahore station on 3 December 2026, its third derailment in 11 days.", "Dawn", "https://www.dawn.com/news/2048865", "railway-derailments-pakistan", "Railway: Derailment prevention"),
]


def cost_of_waiting(cta, goal):
    """Move 22 (16 Dec 2026): the reader's own count and daily cost of what waits, multiplied in the browser; nothing is sent until they ask."""
    data = [{"kind": k, "unit": u, "example": x, "src": sl, "url": su, "piece": "/blog/" + p + "/", "start": st} for k, u, x, sl, su, p, st in WAITS]
    kinds = "".join(f'<option value="{i}">{e(r["kind"])}</option>' for i, r in enumerate(data))
    form = ('<div class="builder" data-after>'
            '<p><label for="cw-kind"><b>What waits in your operation</b></label><br><select id="cw-kind">' + kinds + '</select></p>'
            '<p><label for="cw-n"><b>How many wait today</b></label><br><input id="cw-n" type="number" min="0" step="1" inputmode="numeric" value="1"></p>'
            '<p><label for="cw-c"><b>What one waiting day costs you, for each</b></label><br><input id="cw-c" type="number" min="0" step="1" inputmode="numeric" value="0"> '
            '<select id="cw-cur" aria-label="Currency"><option>PKR</option><option>USD</option></select></p>'
            '<div id="cw-out" aria-live="polite"></div>'
            '<div class="cta"><a class="btn dark" id="cw-req" href="/contact/">Request a trial with this figure</a><a class="btn out" href="/trial-plan/build/">Build the trial plan</a><a class="btn out" href="/ai-tender-clauses/">AI tender clauses</a></div></div>')
    noscript = "<noscript><p>The calculator needs JavaScript. The public examples it uses:</p><ul>" + "".join(
        f'<li><b>{e(r["kind"])}.</b> {e(r["example"])} <a href="{r["url"]}">{e(r["src"])}</a>. <a href="{r["piece"]}">Read the piece</a>. '
        f'<a href="/contact/?start={urllib.parse.quote(r["start"])}">Request a trial</a></li>' for r in data) + "</ul></noscript>"
    js = ("<script>(function(){var D=" + json.dumps(data) + ";var k=document.getElementById('cw-kind'),n=document.getElementById('cw-n'),c=document.getElementById('cw-c'),cur=document.getElementById('cw-cur'),out=document.getElementById('cw-out'),q=document.getElementById('cw-req');"
          "function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}"
          "function f(v){return Math.round(v).toLocaleString('en-US')}"
          "function show(){var r=D[+k.value],a=Math.max(0,+n.value||0),b=Math.max(0,+c.value||0),day=a*b,u=cur.value;"
          "var h='<p class=\"big\"><b>'+u+' '+f(day)+'</b> a day. <b>'+u+' '+f(day*30)+'</b> over thirty days.</p>'"
          "+'<p class=\"mono\">'+f(a)+' '+esc(r.unit)+' waiting, at '+u+' '+f(b)+' a day each, in your own figures.</p>'"
          "+'<p>The public record: '+esc(r.example)+' <a href=\"'+r.url+'\">'+esc(r.src)+'</a>. <a href=\"'+r.piece+'\">Read the piece on this problem</a>.</p>';out.innerHTML=h;"
          "q.href='/contact/?start='+encodeURIComponent(r.start+'. '+f(a)+' '+r.unit+' waiting at '+u+' '+f(b)+' a day each')}"
          "[k,n,c,cur].forEach(function(x){x.addEventListener('input',show);x.addEventListener('change',show)});"
          "q.addEventListener('click',function(){try{if(window.gtag)gtag('event','waiting_cost_request',{kind:D[+k.value].kind,currency:cur.value})}catch(x){}});show()})();</script>")
    write("/cost-of-waiting/", "Cost of a Waiting Day: AI for Pakistani Institutions | Pakistan Stack",
          "Pick what waits in your operation, enter how many wait and what one day costs you, and see your daily and thirty day cost of waiting in your own figures.",
          ("", "\n\n".join([
              hero("The cost of a waiting day", "What waits in your operation costs you every day.",
                   "Ships off the port, aircraft on the ground, depots below cover, trains held. Enter your own two numbers and see what one day and thirty days of waiting cost your institution.", cta=False),
              sec("The calculator", "Your numbers, <em>your cost.</em>",
                  "Everything runs in your browser and nothing is sent. The figures are yours; the page claims no saving. When you ask for a trial, the request arrives with your operation and your daily figure already written.",
                  extra=form + noscript + js),
              goal, cta])))


TENDER = [  # move 25 (17 Dec 2026): clauses worded only from what the site already says about ownership (SOV_QA, the trial plan). (title, clause, what the bidder answers)
    ("Open weight models held by the institution", "The models used in the system are open weight models, hosted on hardware the institution controls. The institution holds the weights and may run them without the bidder.", "Name each model, its licence, and where its weights will sit on the last day of the contract."),
    ("Data and processing inside Pakistan", "Every record the system reads and every computation it runs stays inside Pakistan, inside the institution's own walls or a facility it names. No record leaves for a foreign model service.", "Show where each record is stored and processed, and confirm no call leaves the country."),
    ("The ontology in the institution's own repository", "The ontology of the operation (assets, people, rules and decisions) is delivered as code in a repository the institution owns, Ontology as Code, readable and changeable by its own engineers.", "Give the repository, its format, and how the institution's engineers change it without the bidder."),
    ("A named officer approves every action", "Agents draft. Every consequential action routes to a named approving officer of the institution, and every draft, approval and rejection is on the record.", "Describe the approval path and show the record of one approved and one rejected draft."),
    ("Memory kept by the institution", "What the system learns in operation (its memory, its feedback, its records of decisions) stays with the institution and is not reused by the bidder elsewhere.", "State where the memory is kept and confirm it is not reused outside the institution."),
    ("Engineers in Pakistan, building with the institution's own", "The system is built with the institution's own engineers, by a team working in Pakistan, so the institution can run and extend it after handover.", "Name the roles on the build team, where they work, and which institution engineers build alongside them."),
    ("Handover at contract end", "At contract end the institution holds the models, the ontology, the rules, the records and the memory, and the system keeps running without the bidder. There is no licence to renew.", "List what the institution holds on the last day and how it proves the system runs without the bidder."),
    ("A ninety day trial against the institution's own baseline", "Before any larger contract, one operation runs a ninety day trial measured against the baseline the institution records in week one, in its own numbers.", "Describe the trial operation, the baseline measure and who decides at day ninety."),
]


def tender_clauses(cta, goal):
    """Move 25 (17 Dec 2026): clauses a procurement officer pastes into an AI request for proposal, with a Copy all button and a plain text file."""
    txt = "AI tender clauses for state owned enterprises in Pakistan\nSource: https://pakistanstack.com/ai-tender-clauses/\n\n" + "\n\n".join(
        f"{i}. {t}\nClause: {c}\nThe bidder answers: {a}" for i, (t, c, a) in enumerate(TENDER, 1)) + "\n"
    with open(os.path.join(HERE, "ai-tender-clauses.txt"), "w") as f:
        f.write(txt)
    items = '<ol class="steps" data-after>' + "".join(
        f'<li><p class="mono">Clause {i}</p><h3>{e(t)}</h3><p>{e(c)}</p><p class="mono">The bidder answers: {e(a)}</p></li>' for i, (t, c, a) in enumerate(TENDER, 1)) + "</ol>"
    start = urllib.parse.quote("Tender clauses: ")
    tools = ('<div class="cta" data-after><button class="btn dark" id="tc-copy" type="button">Copy all clauses</button>'
             '<a class="btn out" href="/ai-tender-clauses.txt" download>Download as plain text</a>'
             f'<a class="btn out" href="/contact/?start={start}">Request a trial before the tender</a></div><p class="mono" id="tc-msg" aria-live="polite"></p>')
    js = ("<script>(function(){var T=" + json.dumps(txt) + ";var b=document.getElementById('tc-copy'),m=document.getElementById('tc-msg');"
          "b.addEventListener('click',function(){var done=function(){m.textContent='All eight clauses copied. Paste them into your request for proposal.';try{if(window.gtag)gtag('event','tender_clauses_copied',{})}catch(x){}};"
          "if(navigator.clipboard){navigator.clipboard.writeText(T).then(done,function(){m.textContent='Copy blocked by the browser. Use the plain text download.'})}else{m.textContent='Use the plain text download.'}})})();</script>")
    write("/ai-tender-clauses/", "AI Tender Clauses for State Owned Enterprises | Pakistan Stack",
          "Eight clauses a procurement officer can paste into an AI request for proposal in Pakistan, each with the one line a bidder must answer.",
          ("", "\n\n".join([
              hero("AI tender clauses", "Eight clauses for your AI request for proposal.",
                   "Written for the officer who drafts an AI tender at a state owned enterprise or government institution in Pakistan. Paste them in, and every bid answers the same questions about who owns the system.", cta=False),
              sec("The clauses", "What every bidder <em>must answer.</em>",
                  "Each clause states what the institution holds. Each answer line is what the bidder writes back, so bids can be compared on ownership, not on slides.",
                  extra=items + tools + js),
              sec("Before the tender", "Test the clauses on <em>one operation first.</em>",
                  "A ninety day trial on one operation shows what each clause looks like in practice, measured against your own baseline.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/trial-plan/">The ninety day trial plan</a><a class="btn out" href="/cost-of-waiting/">The cost of a waiting day</a><a class="btn out" href="/ai-board-paper/">The AI board paper</a><a class="btn out" href="/sovereign-ai/">What sovereign AI means for Pakistan</a></div>', cls="tint"),
              goal, cta])))


FEAT_JS = """<script>(function(){var r=document.getElementById('platform');if(!r)return;var t=r.querySelector('.ftrack'),cs=[].slice.call(t.querySelectorAll('.card')),ch=[].slice.call(r.querySelectorAll('.chips a')),pv=r.querySelector('.prev'),nx=r.querySelector('.next');
function cur(){var x=t.scrollLeft,b=0,d=1e9;cs.forEach(function(c,i){var q=Math.abs(c.offsetLeft-cs[0].offsetLeft-x);if(q<d){d=q;b=i}});return b}
function to(i){i=Math.max(0,Math.min(cs.length-1,i));t.scrollTo({left:cs[i].offsetLeft-cs[0].offsetLeft,behavior:'smooth'})}
function mark(){var i=cur();ch.forEach(function(a,j){a.classList.toggle('on',j===i)});pv.disabled=t.scrollLeft<4;nx.disabled=t.scrollLeft+t.clientWidth>=t.scrollWidth-4}
ch.forEach(function(a,j){a.addEventListener('click',function(e){e.preventDefault();to(j)})});pv.addEventListener('click',function(){to(cur()-1)});nx.addEventListener('click',function(){to(cur()+1)});
t.addEventListener('scroll',function(){requestAnimationFrame(mark)},{passive:true});
var down=false,sx=0,sl=0,moved=false;t.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse')return;down=true;moved=false;sx=e.clientX;sl=t.scrollLeft});
window.addEventListener('pointermove',function(e){if(!down)return;var dx=e.clientX-sx;if(Math.abs(dx)>4){moved=true;t.classList.add('drag')}t.scrollLeft=sl-dx});
window.addEventListener('pointerup',function(){if(!down)return;down=false;if(moved){t.classList.remove('drag');to(cur())}});
t.addEventListener('click',function(e){if(moved){e.preventDefault();moved=false}},true);
var DWELL=3200,el=0,seen=false,still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function touch(){el=0;paint()}function paint(){var i=cur();ch.forEach(function(a,j){a.style.setProperty('--p',j===i?Math.min(1,el/DWELL):0)})}
['wheel','touchstart','pointerdown','keydown'].forEach(function(ev){r.addEventListener(ev,touch,{passive:true})});
if('IntersectionObserver' in window)new IntersectionObserver(function(es){seen=es[0].isIntersecting},{threshold:.4}).observe(t);else seen=true;
var lt=0;function loop(ts){var dt=lt?Math.min(ts-lt,100):0;lt=ts;if(seen&&!document.hidden&&!down){el+=dt;if(el>=DWELL){el=0;var i=cur();to(i>=cs.length-1?0:i+1)}paint()}requestAnimationFrame(loop)}if(!still)requestAnimationFrame(loop);
mark()})();</script>"""

GLIDE_JS = """<script>(function(){function init(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var els=[].slice.call(document.querySelectorAll('[data-glide],main>section.sec>.body,main>section.found,main>section.founder>.founder-in,main>section.film:not(.hero)>.inner,main>section.cards,main>.cards'));if(!els.length)return;
var S=els.map(function(e){e.style.willChange='transform,opacity';e.style.transformOrigin='50% 0';
 var tx=[].slice.call(e.querySelectorAll('h2')).map(function(t){var cs=getComputedStyle(t),lh=parseFloat(cs.lineHeight);if(isNaN(lh))lh=parseFloat(cs.fontSize)*1.15;return {el:t,lh:lh}});
 return {el:e,cur:-1,tgt:0,tx:tx}});
function ease(x){return 1-Math.pow(1-x,3)}
function paint(o){var p=o.cur,e=o.el;e.style.transform='translate3d(0,'+((1-p)*170).toFixed(1)+'px,0) scale('+(.95+.05*p).toFixed(4)+')';e.style.opacity=(.18+.82*p).toFixed(3);
 o.tx.forEach(function(t){t.el.style.lineHeight=(t.lh*(1+.3*(1-p))).toFixed(1)+'px'})}
function measure(){var vh=window.innerHeight;S.forEach(function(o){var top=o.el.parentElement.getBoundingClientRect().top;o.tgt=ease(Math.max(0,Math.min(1,(vh-top)/(vh*.9))));if(o.cur<0||document.hidden){o.cur=o.tgt;paint(o)}})}
var run=false;function loop(){var busy=false;S.forEach(function(o){var d=o.tgt-o.cur;if(Math.abs(d)>.0008){o.cur+=d*.11;busy=true;paint(o)}else if(d){o.cur=o.tgt;paint(o)}});if(busy)requestAnimationFrame(loop);else run=false}
function kick(){measure();if(!run&&!document.hidden){run=true;requestAnimationFrame(loop)}}
window.addEventListener('scroll',kick,{passive:true});window.addEventListener('resize',kick);measure()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();</script>"""


# ------------------------------------------------------------------ the four platforms of Hyper Anthologies (Umar, 17 Dec 2026): the same platforms on every Stack, each described in this Stack's own context
PLAT_SITE = {'stack': 'Pakistan Stack', 'label': "The platform Pakistan's institutions hold", 'who': 'institution', 'place': 'Pakistan', 'models': 'open weight models', 'd': {'pragma': 'Run open weight models as governed agents, inside the institution, inside Pakistan', 'ontology': 'Write the state owned enterprise down once, in meaning and rules every model reads', 'engram': 'Keep every decision inside Pakistan, and distill it into weights the institution owns', 'noesis': 'Inspect the model the institution holds, and watch its concepts for drift'}}
PLAT = [  # (key, name, layer, path, what it is, how it works)
    ("pragma", "Hyper Pragma", "The Agentic Layer", "/hyper-pragma/",
     "Hyper Pragma turns the context of your operation into governed action. Agents run inside your boundary, on weights you hold, and a named person approves every action that matters.",
     ["Dedicated inference for the models you hold, on your own hardware.", "Agents read the ontology before they act, so no agent guesses what a record means.",
      "The model is a component. Swap it when a better one ships and keep the context, the memory and the configuration.",
      "Every workflow is graded against its own instructions after each run, and starts the next run with what it learned."]),
    ("ontology", "Hyper Ontology", "The Foundation Layer", "/hyper-ontology/",
     "Hyper Ontology carries what your operation means and how it moves: every object, field and link with a meaning an agent can read, and only the actions that are legal right now under the rules you set.", []),
    ("engram", "Hyper Engram", "The Memory Layer", "/hyper-engram/",
     "Hyper Engram keeps the decisions and the judgment created through the work, as memory that never leaves your boundary. When there is enough of it, that judgment is distilled into model weights you own.",
     ["Every draft, approval and correction is kept, with who decided and why.", "The memory stays inside your boundary. No training data is exported.",
      "When decisions are dense enough, they are distilled into a model that carries your own expertise.", "The distilled model belongs to you outright."]),
    ("noesis", "Hyper Noesis", "The Interpretability Layer", "/hyper-noesis/",
     "Hyper Noesis makes the intelligence you own inspectable. It opens the model, surfaces the concepts it judges with, and watches them for drift. It is possible only because the weights are yours.",
     ["Open the model Hyper Engram distills, and any open weight model you hold.", "See the concepts the model uses when it judges a case.",
      "Watch those concepts over time and be told when they drift.", "Correct what you find, and carry the intelligence forward."]),
]
PLAT_FIT = {  # how each platform serves each model we deploy; a deployment design, written from the model's own facts
    "pragma": {"amazon-ergo": "Ergo carries the long agentic work. With a context window of 1 million tokens it reads a whole operation's records in one pass, and Hyper Pragma routes each action it drafts to a named approver.",
               "inkling-2-small": "Inkling 2 Small reads text and images, so Hyper Pragma agents can work from drawings, photographs and scanned records as well as tables.",
               "inkling-2-mini": "Inkling 2 Mini runs on one machine, so Hyper Pragma places an agent at the site itself: a depot, a plant or a control room with no link out.",
               "glm-5-3": "GLM 5.3 is built for long engineering tasks, so Hyper Pragma gives it the work that runs for hours: reconciliations, code and plans with many steps.",
               "ternary-bonsai-2-5-27b": "Bonsai fits in 5.93 GB, so Hyper Pragma places an agent at the site itself: a depot, a plant or a control room with no link out."},
    "engram": {"amazon-ergo": "Every draft Ergo writes and every correction a person makes is kept. That record is the teaching material for the model you will own.",
               "inkling-2-small": "Every draft Inkling 2 Small writes and every correction a person makes is kept, pictures included, tied to the object they show.",
               "inkling-2-mini": "The judgment gathered from larger models is distilled into a small model such as Inkling 2 Mini, so a site keeps its expertise on one machine.",
               "glm-5-3": "Every plan GLM 5.3 drafts and every correction a person makes is kept. That record is the teaching material for the model you will own.",
               "ternary-bonsai-2-5-27b": "The judgment gathered from larger models is distilled into a small model such as Bonsai, so a site keeps its expertise on one machine."},
    "noesis": {"amazon-ergo": "Ergo's licence lets you run, fine tune and modify the weights, so Hyper Noesis can inspect the model you run and any model distilled from it.",
               "inkling-2-small": "Inkling 2 Small ships under Apache 2.0 with open weights, so nothing stands between Hyper Noesis and the model.",
               "inkling-2-mini": "Inkling 2 Mini ships under Apache 2.0 and is small enough to study closely, which makes it a good first model to open and understand.",
               "glm-5-3": "GLM 5.3 ships under its maker's own licence, so read it first. Hyper Noesis works on the weights you hold and on any model Hyper Engram distills.",
               "ternary-bonsai-2-5-27b": "Bonsai ships under Apache 2.0 and is small enough to study closely, which makes it a good first model to open and understand."},
}


def plat_block():
    """Home page: the platforms list, after Palantir's: a large name, one line in this Stack's context, a number, a hairline."""
    S = PLAT_SITE
    rows = "".join(f'<li><a href="{path}"><h3><span>Hyper</span> {e(name.split(" ", 1)[1])}</h3><p>{e(S["d"][key])}</p><i class="mono" aria-hidden="true">/0.{i}</i></a></li>'
                   for i, (key, name, _l, path, _w, _h) in enumerate(PLAT, 1))
    return (f'<section class="plat" id="platforms"><div class="plat-in" data-glide><p class="mono plat-k">Hyper Anthologies · {e(S["label"])}</p>'
            f'<ul role="list">{rows}</ul></div></section>')


PP_SITE = {'op': 'Wagon repair queue', 'objs': ['wagon', 'bogie', 'job card', 'workshop'], 'approver': 'divisional mechanical engineer', 'placecap': 'Pakistan', 'mission': 'Transforming the state owned enterprises and government institutions of Pakistan.', 'sov': '/sovereign-ai/', 'sovl': 'Sovereign AI in Pakistan', 'st': {'pragma': ('Agents on models the institution holds.', 'Governed by its own rules, approved by a named officer, better after every run.'), 'engram': ("The institution's judgment, kept in Pakistan.", 'Every decision becomes memory, and memory becomes weights the institution owns.'), 'noesis': ('A model you hold is a model you can read.', 'Open the weights held in Pakistan and see what the model judges with.')}}  # 17 Dec 2026 (Umar): richer product pages in the codeatoms.ai language, in this Stack's own context


def _pp_win(title, side, rows):
    """A drawn product window: an illustration of the design, built from rows (kind, a, b)."""
    out = []
    for r in rows:
        kind, a, b = (list(r) + ["", ""])[:3]
        if kind == "h":
            out.append(f'<p class="w-h">{e(a)}</p>')
        elif kind == "msg":
            out.append(f'<p class="w-msg">{e(a)}</p>')
        elif kind == "say":
            out.append(f'<p class="w-say">{e(a)}</p>')
        elif kind == "ok":
            out.append(f'<p class="w-ok"><i></i>{e(a)}<span>{e(b)}</span></p>')
        elif kind == "card":
            out.append(f'<div class="w-card"><b>{e(a)}</b><span>{e(b)}</span></div>')
        elif kind == "rule":
            out.append(f'<p class="w-rule">{e(a)}</p>')
        elif kind == "kv":
            out.append(f'<p class="w-kv"><span>{e(a)}</span><b>{e(b)}</b></p>')
        elif kind == "bar":
            out.append(f'<div class="w-bar"><span>{e(a)}</span><u><i style="width:{int(b)}%"></i></u></div>')
        elif kind == "spark":
            out.append('<svg class="w-spark" viewBox="0 0 300 70" preserveAspectRatio="none" aria-hidden="true"><polyline fill="none" stroke="currentColor" stroke-width="2" points="0,40 30,38 60,41 90,37 120,39 150,36 180,38 210,30 240,22 270,16 300,12"/></svg>')
    sd = "".join(f'<li class="{"on" if i == 0 else ""}">{e(x)}</li>' for i, x in enumerate(side))
    return (f'<div class="pp-win" aria-hidden="true"><div class="w-bar-top"><i></i><i></i><i></i><span class="mono">{e(title)}</span></div>'
            f'<div class="w-body"><ul class="w-side">{sd}</ul><div class="w-main">{"".join(out)}</div></div></div>')


def _pp_steps(items):
    return '<ol class="pp-steps">' + "".join(f'<li><b>{"ABCD"[i]}</b><p>{e(t)}</p></li>' for i, t in enumerate(items)) + "</ol>"


def platform_pages(cta, goal):
    """Hyper Pragma, Hyper Engram and Hyper Noesis: a dark hero with the wordmark, a two tone statement, a product window with lettered steps,
    the model stack, four numbered features, this Stack's mission, and the four platforms. Hyper Ontology keeps its own page."""
    S, P = PLAT_SITE, PP_SITE
    fr = next((m for m in DEPLOY if m["tier"] == "Frontier"), DEPLOY[0]); lo = next((m for m in DEPLOY if m["tier"] == "Local"), DEPLOY[-1])
    F, L, op, objs, appr, who, place = fr["name"], lo["name"], P["op"], P["objs"], P["approver"], S["who"], S["place"]
    D = {
     "pragma": dict(short="Pragma", how_h="Agents that run the operation, and learn from every run.",
        how_l=f"Hyper Pragma puts {F} to work as agents that read your ontology, take governed actions and get better after every run.",
        win=("Pragma", ["New chat", "Chats", "Projects", "Tasks"], [("msg", f"Run the {op.lower()} check and draft what is needed."), ("say", "I will read the ontology first, then pull the open records."),
             ("ok", "search the ontology", f"{objs[0]}, {objs[1]}"), ("ok", f"read {objs[2]} records", "inside your boundary"), ("card", "Draft ready for approval", f"Routed to the {appr}"), ("kv", "Model", f"{F} · on your hardware")]),
        steps=["Before it acts, the agent reads the ontology: what each object means, and which actions it may take.", "It checks what already exists, so it never does the same work twice.",
               f"It drafts through the ontology's own actions, cites the records, and leaves the decision to the {appr}."],
        feats=[("Built on your ontology", ["An agent never guesses what a record means. It reads the ontology first: every object, every link and the actions your operation allows.", "The rules travel with the agent. Every agent carries the same rules, enforced on every run."],
                ("Ontology", ["Objects", "Rules"], [("h", f"{op} ontology")] + [("card", o, "An object every agent reads before it acts") for o in objs[:3]] + [("rule", "Never close a record. Only propose it."), ("rule", "Never act twice on one case. Check first.")])),
               ("The right model for each job", [f"{F} takes the long reasoning in the data centre. {L} runs on one machine at the site.", "Hyper Pragma routes each job to the model that fits it. Swap a model and the context, the memory and the rules stay."],
                ("Routing", ["Models", "Routes"], [("h", "Which model does what"), ("kv", "Long reasoning", F), ("kv", "At the site, no link out", L), ("kv", "Approval", appr.capitalize()), ("rule", "Swap the model. Keep the context.")])),
               ("A fleet on a schedule", ["Each agent has one job: watch, triage, gather evidence, maintain, audit.", "They run on their own schedule, inside your walls, and every agent carries the same hard rules."],
                ("Scheduled", ["Tasks", "Runs"], [("h", "Scheduled tasks"), ("kv", "intake", "every 30 minutes"), ("kv", "triage", "twice an hour"), ("kv", "evidence", "hourly"), ("kv", "maintainer", "hourly"), ("kv", "audit", "weekly")])),
               ("Better after every run", ["After each run a judge grades the work against the workflow's own instructions, with a reason.", "The workflow writes a lesson from the grade and starts its next run with its best lessons. A person can stop any lesson."],
                ("Memory", ["Runs", "Lessons"], [("h", "Self improving memory"), ("kv", "Latest run", "Strong"), ("bar", "Score", 92), ("rule", "Lesson: end every run with one line of counts."), ("rule", "Lesson: look for an existing record before creating one.")]))]),
     "engram": dict(short="Engram", how_h="Every decision kept. Then turned into a model you own.",
        how_l="Hyper Engram records what your people and agents decide, keeps it inside your boundary, and distills it into weights that belong to you.",
        win=("Engram", ["Decisions", "Corrections", "Lessons", "Distillation"], [("h", "Decision record"), ("card", f"{op}: draft approved", f"{appr.capitalize()} · reason recorded"), ("card", f"{op}: draft changed", "The correction is kept as a lesson"),
             ("kv", "Kept inside", P["placecap"]), ("bar", "Decisions toward distillation", 64), ("kv", "Teacher", F), ("kv", "Distilled into", L)]),
        steps=["Every draft, approval, change and rejection is kept, with who decided and why.", "The record never leaves your boundary, and no training data is exported.",
               "When there are enough decisions, they are distilled into a model that carries your own expertise."],
        feats=[("Every decision, on the record", ["Agents draft and people decide. Both sides of that exchange are kept.", f"A correction by the {appr} is worth more than a thousand documents, so it is never lost."],
                ("Decisions", ["All", "Changed"], [("h", "This week"), ("card", "Approved as drafted", "Kept with the approver's name"), ("card", "Changed before approval", "Kept with the reason"), ("card", "Rejected", "Kept, and never drafted that way again")])),
               ("Inside your boundary", ["Memory builds up in your own environment, on storage you hold.", f"Nothing learned from your operation leaves {place}."],
                ("Boundary", ["Store", "Access"], [("h", "Where the memory lives"), ("kv", "Memory store", "Your own servers"), ("kv", "Country", P["placecap"]), ("kv", "Exported training data", "None"), ("kv", "Held by", f"The {who}")])),
               ("From a frontier model to one you own", [f"{F} does the work first, and every correction is kept.", f"That judgment is distilled into a small model such as {L}, which runs on one machine."],
                ("Distillation", ["Teacher", "Student"], [("h", "Distillation"), ("kv", "Teacher", F), ("bar", "Decision density", 64), ("kv", "Student", L), ("rule", "The student belongs to you.")])),
               ("Yours outright", ["The decision archive and the distilled model are yours.", "They stay when a contract ends, and they move with you to the next model."],
                ("Holdings", ["Assets"], [("h", "What you hold"), ("ok", "The decision archive", ""), ("ok", "The lessons", ""), ("ok", "The distilled weights", ""), ("ok", "The right to inspect them", "")]))]),
     "noesis": dict(short="Noesis", how_h="Open the model. See what it judges with.",
        how_l="Hyper Noesis opens the weights you hold, surfaces the concepts the model uses, and watches them for drift.",
        win=("Noesis", ["Models", "Concepts", "Drift", "Corrections"], [("h", "Concepts in use"), ("bar", f"{objs[0]} overdue", 82), ("bar", f"{objs[3]} missing", 67), ("bar", "approval outstanding", 41),
             ("kv", "Model", f"{L} · weights you hold"), ("card", "Drift watch", "No concept moved this week")]),
        steps=["It opens a model you hold: the one Hyper Engram distilled, or an open weight model you run.", "It surfaces the concepts the model uses when it judges a case.",
               "It watches those concepts over time and tells you when one drifts."],
        feats=[("Only possible on weights you hold", ["A model behind someone else's service cannot be opened.", f"{L} ships with open weights, so the model can be read as well as run."],
                ("Models", ["Held", "Inspect"], [("h", "Models you can open"), ("kv", L, "Open weights, held by you"), ("kv", F, "Open weights, held by you"), ("kv", "Your distilled model", "Yours outright"), ("rule", "A model you hold is a model you can study.")])),
               ("Concepts, in plain words", ["Each concept is named in the words of your own operation.", "Your engineers see which concepts fired on a case, and how strongly."],
                ("Concepts", ["Case", "All"], [("h", "On this case"), ("bar", f"{objs[0]} overdue", 82), ("bar", f"{objs[1]} worn", 58), ("bar", f"{objs[3]} missing", 67), ("bar", "approval outstanding", 41)])),
               ("Drift, caught early", ["A concept that shifts is a model that is changing its mind.", "Hyper Noesis flags the shift before it reaches a decision."],
                ("Drift", ["Watch", "Alerts"], [("h", f"{objs[0]} overdue · twelve weeks"), ("spark", "", ""), ("kv", "Status", "Rising, flagged"), ("kv", "Sent to", appr.capitalize())])),
               ("Correct it and carry it forward", ["What you find goes back to Hyper Engram as a correction.", "The next distilled model carries the fix."],
                ("Corrections", ["Open", "Closed"], [("h", "Corrections"), ("ok", "Concept reviewed", ""), ("ok", "Correction recorded in Hyper Engram", ""), ("ok", "Carried into the next model", "")]))]),
    }
    for key, name, layer, path, what, how in PLAT:
        if key == "ontology":
            continue
        d = D[key]; a, b = P["st"][key]; start = urllib.parse.quote(name + ": ")
        idx = "".join(f'<li><a href="#{h}">{e(t)}</a></li>' for h, t in [("how", "How it works"), ("models", "The model stack"), ("f1", d["feats"][0][0]), ("mission", "The mission")])
        heroh = (f'<section class="pp-hero"><div class="pp-stage">{_pp_win(*d["win"])}</div><div class="pp-foot"><div><p class="mono">{e(S["stack"])} · Hyper Anthologies · {e(layer)}</p>'
                 f'<h1 class="pp-wm"><span>Hyper</span> {e(d["short"])}.</h1><p class="pp-d">{e(S["d"][key])}.</p></div><ul class="pp-idx mono">{idx}<li><a href="/contact/?start={start}">Request a deployment →</a></li></ul></div></section>')
        state = (f'<section class="pp-state"><div class="pp-top mono"><span>Hyper <i>{{</i> {e(d["short"])} <i>}}</i></span><a href="/contact/?start={start}">Request a deployment</a></div>'
                 f'<h2 data-glide><span>{e(a)}</span> <span class="m">{e(b)}</span></h2><p class="mono pp-sf">{e(what)}</p></section>')
        howh = (f'<section class="pp-blk" id="how"><div class="pp-in" data-glide><p class="pp-eye">How it works</p><div class="pp-two"><h2>{e(d["how_h"])}</h2><p class="pp-lede">{e(d["how_l"])}</p></div>'
                f'<div class="pp-demo">{_pp_win(*d["win"])}{_pp_steps(d["steps"])}</div><p class="mono pp-cap">Illustrative screen. Operation shown: {e(op.lower())}.</p></div></section>')
        rows = "".join(f'<li><div><p class="mono">{e(m["tier"])} model</p><h3><a href="/deploy/{m["slug"]}/">{e(m["name"])}</a></h3><p class="pp-hw">{e(m["hw_short"])}</p></div><p>{e(PLAT_FIT[key][m["slug"]])}</p></li>'
                       for m in DEPLOY if m["slug"] in PLAT_FIT[key])
        models = (f'<section class="pp-blk pp-models" id="models"><div class="pp-in" data-glide><p class="pp-eye">The model stack</p><div class="pp-two"><h2>How {e(S["models"])} fit {e(name)}.</h2>'
                  f'<p class="pp-lede">Each model we deploy is served differently, because each one is different. This is the deployment design for the models on {e(S["stack"])} today.</p></div><ul class="pp-mrows">{rows}</ul>'
                  '<p class="mono pp-cap"><a href="/deploy/">Every model we deploy</a></p></div></section>')
        feats = "".join(f'<section class="pp-blk pp-f{" alt" if i % 2 == 0 else ""}" id="f{i}"><div class="pp-in" data-glide><div class="pp-fgrid"><div><p class="mono pp-num">/0.{i}</p><h3>{e(t)}</h3>{_pp_steps(st)}</div>{_pp_win(*w)}</div></div></section>'
                        for i, (t, st, w) in enumerate(d["feats"], 1))
        mission = (f'<section class="pp-mission" id="mission"><div class="pp-in" data-glide><p class="mono">The mission</p><h2>{e(P["mission"])}</h2>'
                   f'<p>{e(name)} is one of the four platforms {e(S["stack"])} deploys toward it, on hardware the {e(who)} holds in {e(place)}.</p>'
                   f'<div class="cta"><a class="btn white" href="/contact/?start={start}">Request a deployment</a><a class="btn line" href="{P["sov"]}">{e(P["sovl"])}</a></div></div></section>')
        title, desc = TITLES[path] if path in TITLES else ("", "")
        write(path, {"pragma": f'Hyper Pragma: Governed AI Agents on Open Weights | {S["stack"]}', "engram": f'Hyper Engram: The AI Memory You Own | {S["stack"]}',
                     "noesis": f'Hyper Noesis: Inspect the AI Model You Hold | {S["stack"]}'}[key],
              S["d"][key] + f'. {name}: {layer.lower()} of Hyper Anthologies.',
              ("", "\n\n".join([heroh, state, howh, models, feats, mission, plat_block(), goal, cta]) + GLIDE_JS), cls="sub pp")


# ------------------------------------------------------------------ goal two (Umar, 17 Dec 2026): the deployment platform. One dict per model; every fact read on the maker's page and linked.
DEPLOY_DAY = "17 December 2026"
DEPLOY_SITE = {'stack': 'Pakistan Stack', 'who': 'institution', 'place': 'Pakistan', 'approver': 'officer of the institution', 'hub_title': 'Deploy Open Weight Models in Pakistan | Pakistan Stack', 'hub_desc': 'Pakistan Stack deploys open weight models on hardware a Pakistani institution holds: the model, where it runs, the stack above it and what it costs.', 'h1': "We deploy open weight models inside Pakistan's institutions.", 'lead': 'Pakistan Stack deploys frontier and local open weight models on hardware a state owned enterprise or government institution holds inside Pakistan, with the ontology, the agents, the memory and the inspection above them. The origin of every model is stated.', 'rule': 'American models come first, and others are listed where they fit. Each page states where the model and its base model come from, so the institution chooses with the facts in front of it.', 'page_tail': 'in Pakistan', 'req': 'Request this deployment'}
DEPLOY = [
    {'slug': 'amazon-ergo', 'name': 'Amazon Ergo', 'maker': 'Amazon Frontier Model Research', 'origin': 'United States', 'tier': 'Frontier', 'released': '1 December 2026', 'what': 'Amazon Ergo is a frontier open weight model for software engineering and agentic work, released by Amazon Frontier Model Research on 1 December 2026.', 'size': '1.1 trillion parameters in total, 55 billion active for each token, and a context window of 1 million tokens.', 'licence': "Amazon Ergo Open Weights License. It is free of charge to run, fine tune, modify, redistribute and build into commercial products, under the maker's acceptable use policy.", 'hardware': 'The MXFP4 checkpoint is a 626 GB download, so Ergo runs on a server node with several data centre GPUs. The maker supports SGLang and vLLM on your own hardware.', 'hw_short': 'A server node with several data centre GPUs', 'src': 'https://huggingface.co/Amazon-FMR/Ergo', 'src_label': "Amazon's model card", 'cost': [("The weights are free of charge under the maker's licence.", 'https://huggingface.co/Amazon-FMR/Ergo', 'The licence'), ("The maker's own hosted price is $1 for a million input tokens and $3 for a million output tokens. On your own hardware you pay for servers and power in place of tokens.", 'https://www.aboutamazon.com/amazon-ergo', "Amazon's announcement")], 'local': 'Ergo is a data centre model. For a laptop, a desktop or a small site server, a small model from the local track runs beside it on the same ontology.', 'kindi': ''},
    {'slug': 'glm-5-3', 'name': 'GLM 5.3', 'maker': 'Z.AI', 'origin': 'China', 'tier': 'Frontier', 'released': '2026', 'what': 'GLM 5.3 is the flagship open weight model from Z.AI, a lab in China, built for complex software engineering and long agentic tasks.', 'size': '753 billion parameters in total, about 40 billion active for each token, and a context window of 1 million tokens.', 'licence': "A custom licence published in the maker's repository. Read it in the repository you download.", 'hardware': 'A model of this size runs on a server node with several data centre GPUs. The maker lists SGLang, vLLM and Transformers for serving it on your own hardware.', 'hw_short': 'A server node with several data centre GPUs', 'src': 'https://huggingface.co/zai-org/GLM-5.3', 'src_label': "The maker's model card", 'cost': [("The weights are free to download under the maker's licence.", 'https://huggingface.co/zai-org/GLM-5.3', 'The weights')], 'local': 'GLM 5.3 is a data centre model. For a laptop, a desktop or a small site server, a small model from the local track runs beside it on the same ontology.', 'kindi': ''},
    {'slug': 'ternary-bonsai-2-5-27b', 'name': 'Ternary Bonsai 2.5 27B', 'maker': 'PrismML', 'origin': 'United States, from a base model made in China', 'tier': 'Local', 'released': '24 November 2026', 'what': 'Ternary Bonsai 2.5 27B is a small open weight model from PrismML, a United States company, released on 24 November 2026 and built for agents on everyday hardware. It is derived from the Qwen3.8 27B base model, which comes from China.', 'size': '27.36 billion parameters stored as ternary weights in 5.93 GB, with a context window of 262,144 tokens. It takes text and images and writes text.', 'licence': 'Apache 2.0.', 'hardware': 'The maker says it runs on NVIDIA and Intel GPUs through llama.cpp and on Apple devices through MLX. A laptop or a single GPU is enough.', 'hw_short': 'A laptop or a single GPU', 'src': 'https://docs.prismml.com/models/bonsai-2-5-27b', 'src_label': "The maker's documentation", 'cost': [('The weights are free of charge under Apache 2.0.', 'https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF', 'The weights')], 'local': 'Bonsai is the local track: a laptop or one GPU, no cloud, no network path out.', 'kindi': 'Kindi runs the Bonsai family on graphics cards from a 1 GB Quadro K420 to current RTX cards, its documentation says.'},
]
KINDI = ("Kindi is an inference engine by Amir Husain for running open models on low cost graphics cards and on the CPU, with no data sent to the cloud. "
         "Its own page says it is free for personal and non commercial use under AGPL 3.0, and that a company needs a commercial licence, from $50 a year for each system.")
KINDI_URL = "https://amirhusain.com/software/kindi/"


def deploy_pages(cta, goal):
    """Goal two: /deploy/ hub, one page per model in a fixed format, and the release record."""
    S = DEPLOY_SITE
    who, place = S["who"], S["place"]
    envs = ('<div class="faq" data-after><h3>On premises</h3><p>In your own server room, on servers you own.</p>'
            '<h3>Air gapped</h3><p>No network path out. Updates are carried in and checked by you.</p>'
            f'<h3>In country data centre</h3><p>A hall in {e(place)}, under a contract in your own name.</p></div>')

    def layers(n):
        return ('<div class="faq" data-after>'
                f'<h3>Hyper Ontology for {e(n)}</h3><p>Before {e(n)} reads a single record, Hyper Ontology gives it the meaning of your operation: every object, field and link, and the actions that are legal right now under the rules you set.</p>'
                f'<h3>Hyper Pragma on {e(n)}</h3><p>Hyper Pragma runs {e(n)} as the reasoning model behind governed agents, inside your boundary, on weights you hold. The model is a component: when a better one ships it goes in underneath, and your context, memory and configuration stay.</p>'
                f'<h3>Hyper Engram with {e(n)}</h3><p>Hyper Engram keeps every decision and correction made while {e(n)} works, as memory that stays inside your boundary. When there is enough of it, that judgment is distilled into weights you own.</p>'
                f'<h3>Hyper Noesis and {e(n)}</h3><p>Because you hold the weights, Hyper Noesis can open them. It surfaces the concepts the model judges with and watches them for drift.</p></div>'
                '<div class="cta" data-after><a class="btn out" href="/hyper-ontology/">Hyper Ontology</a><a class="btn out" href="/hyper-pragma/">Hyper Pragma</a><a class="btn out" href="/hyper-engram/">Hyper Engram</a><a class="btn out" href="/hyper-noesis/">Hyper Noesis</a><a class="btn out" href="/stack/">The whole stack</a></div>')

    def steps(n):
        rows = [("Weeks 1 to 2", "Simulate", "We model one operation in Hyper Praxis and agree the measure with you before anything is installed."),
                ("Weeks 2 to 4", "Install", f"We load {n} on hardware you hold and prove that no call leaves your boundary."),
                ("Weeks 3 to 6", "Write the ontology", "Our engineers sit with yours and write the operation down in Hyper Ontology."),
                ("Weeks 6 to 12", "Run the agents", f"Hyper Pragma agents draft on {n}. A named {S['approver']} approves every action that matters."),
                ("Day 90", "Measure and hand over", "The operation is measured against its own baseline, and you hold everything that was built.")]
        return '<ol class="steps" data-after>' + "".join(f'<li><p class="mono">{e(w)}</p><h3>{e(t)}</h3><p>{e(d)}</p></li>' for w, t, d in rows) + "</ol>"

    for m in DEPLOY:
        n = m["name"]
        start = urllib.parse.quote("Deploy: " + n)
        facts = ('<div class="faq" data-after>'
                 f'<h3>Maker and origin</h3><p>{e(m["maker"])}. Origin: {e(m["origin"])}.</p>'
                 f'<h3>Size</h3><p>{e(m["size"])}</p>'
                 f'<h3>Licence</h3><p>{e(m["licence"])}</p>'
                 f'<p class="mono">Read on {DEPLOY_DAY}: <a href="{e(m["src"])}">{e(m["src_label"])}</a></p></div>')
        cost = ('<div class="faq" data-after>' + "".join(f'<p>{e(t)} <a href="{e(u)}">{e(l)}</a></p>' for t, u, l in m["cost"])
                + '<p>Servers are quoted by your hardware vendor against the hardware above. Our fee is quoted for each deployment, for one operation at a time.</p></div>')
        local = f'<div class="faq" data-after><p>{e(m["local"])}</p>' + (f'<h3>Kindi</h3><p>{e(m["kindi"])} {e(KINDI)} <a href="{KINDI_URL}">Kindi</a></p>' if m["kindi"] else "") + "</div>"
        holds = ('<div class="faq" data-after>' + "".join(f"<p>{e(x)}.</p>" for x in [
            f"The weights of {n}, on your own hardware", "The ontology of the operation, as code in your own repository",
            "The agents, their rules and the record of every action", "The memory, and any weights distilled from it",
            "The means to inspect and correct what the model has learned"]) + "</div>"
            f'<div class="cta" data-after><a class="btn dark" href="/contact/?start={start}" onclick="try{{if(window.gtag)gtag(\'event\',\'deploy_request\',{{model:\'{m["slug"]}\'}})}}catch(x){{}}">{e(S["req"])}</a><a class="btn out" href="/deploy/">Every model we deploy</a></div>')
        write(f'/deploy/{m["slug"]}/', f'Deploy {n} {S["page_tail"]} | {S["stack"]}',
              f'How {S["stack"]} deploys {n} on hardware you hold in {place}: the hardware, the environments, the stack above it, the steps and the cost.'[:158],
              ("", "\n\n".join([
                  hero(f'Deploy · {m["tier"]} model', f"{n}, deployed inside your walls.", m["what"], cta=False),
                  sec("The model", f"What {e(n)} is, <em>from its maker.</em>", "Every fact below is read from the maker's own page and linked.", extra=facts),
                  sec("Hardware", "What it <em>runs on.</em>", e(m["hardware"]), cls="tint"),
                  sec("Environments", "Where we <em>deploy it.</em>", f"Three environments, all of them yours. The {e(who)} chooses, and the weights never leave it.", extra=envs),
                  sec("The deployment design", f"The stack above <em>{e(n)}.</em>", f"A model alone runs nothing. This is how the four layers of Hyper Anthologies sit on {e(n)} inside your {e(who)}.", extra=layers(n), cls="tint"),
                  sec("Steps and timeline", "Ninety days, <em>one operation.</em>", "We deploy as a managed engagement. Our engineers work inside your environment with yours.", extra=steps(n)),
                  sec("Indicative cost", "What you pay for, <em>in public figures.</em>", "Open weights change the bill: you pay for hardware, power and the work, with no token meter on your own servers.", extra=cost, cls="tint"),
                  sec("Run it locally", "The same stack, <em>on one machine.</em>", "Local AI runs with no cloud and no network path out.", extra=local),
                  sec("What you hold", "On the last day, <em>it is all yours.</em>", f"Nothing built from your operation belongs to a vendor.", extra=holds, cls="tint"),
                  goal, cta])), active="deploy")

    rows = "".join(f'<tr><td><b><a href="/deploy/{m["slug"]}/">{e(m["name"])}</a></b></td><td>{e(m["maker"])}</td><td>{e(m["origin"])}</td><td>{e(m["tier"])}</td><td>{e(m["hw_short"])}</td><td class="mono">{e(m["released"])}</td></tr>' for m in DEPLOY)
    table = ('<section class="wide"><div class="reg" data-after><table><thead><tr><th>Model</th><th>Maker</th><th>Origin</th><th>Track</th><th>Runs on</th><th>Released</th></tr></thead><tbody>'
             + rows + f'</tbody></table><p class="mono">{e(S["rule"])} Facts read on {DEPLOY_DAY}. <a href="/deploy/releases/">The release record</a></p></div></section>')
    stack4 = ('<div class="faq" data-after><h3>Hyper Ontology</h3><p>The foundation: what your operation means and which actions are legal right now.</p>'
              '<h3>Hyper Pragma</h3><p>The agents: governed action on weights you hold, with the model as a component you can swap.</p>'
              '<h3>Hyper Engram</h3><p>The memory: decisions kept inside your boundary and distilled into weights you own.</p>'
              '<h3>Hyper Noesis</h3><p>The inspection: the concepts your model judges with, opened and watched for drift.</p>'
              '<h3>Hyper Praxis</h3><p>The simulation: the operation is modelled and measured before anything is installed.</p></div>'
              '<div class="cta" data-after><a class="btn out" href="/hyper-ontology/">Hyper Ontology</a><a class="btn out" href="/hyper-pragma/">Hyper Pragma</a><a class="btn out" href="/hyper-engram/">Hyper Engram</a><a class="btn out" href="/hyper-noesis/">Hyper Noesis</a><a class="btn out" href="/stack/">The whole stack</a></div>')
    localsec = f'<div class="faq" data-after><h3>Small models</h3><p>The local track above runs on a laptop, a desktop or one GPU.</p><h3>Kindi</h3><p>{e(KINDI)} <a href="{KINDI_URL}">Kindi</a></p></div>'
    items = ld({"@context": "https://schema.org", "@type": "ItemList", "name": f"Open weight models deployed by {S['stack']}",
                "itemListElement": [{"@type": "ListItem", "position": i, "name": m["name"], "url": f'{ORIGIN}/deploy/{m["slug"]}/'} for i, m in enumerate(DEPLOY, 1)]})
    write("/deploy/", S["hub_title"], S["hub_desc"],
          ("", "\n\n".join([
              hero("Deploy", S["h1"], S["lead"], cta=False),
              sec("Models we deploy", "Pick the model. <em>We deploy it where you are.</em>", "Each model has its own page: the hardware, the environments, the stack above it, the steps and the cost."),
              table,
              sec("The stack above the model", "Swap the model. <em>Keep the context.</em>", "Hyper Anthologies is a sovereign stack. The model is the part that changes; the meaning, the memory and the record stay with you.", extra=stack4, cls="tint"),
              sec("Where it runs", "Three environments, <em>all of them yours.</em>", "", extra=envs),
              sec("Local AI", "Frontier models in the hall. <em>Small models on one machine.</em>", "Not every decision needs a data centre. A small open weight model on local hardware reads the same ontology.", extra=localsec, cls="tint"),
              sec("How we work", "A managed deployment, <em>inside your environment.</em>", "Our engineers work beside yours for ninety days on one operation. At the end you hold the weights, the ontology, the agents, the memory and the means to inspect them.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + urllib.parse.quote("Deploy: help us choose a model") + '">Request a deployment</a><a class="btn out" href="/deploy/releases/">The release record</a></div>'),
              goal, cta])), active="deploy", head=items)

    rrows = "".join(f'<tr><td class="mono">{DEPLOY_DAY}</td><td><b><a href="/deploy/{m["slug"]}/">{e(m["name"])}</a></b></td><td>{e(m["maker"])}</td><td class="mono">{e(m["released"])}</td><td><a href="{e(m["src"])}">{e(m["src_label"])}</a></td></tr>' for m in DEPLOY)
    write("/deploy/releases/", f'Model Release Record | {S["stack"]}',
          f'The dated record of open weight models {S["stack"]} deploys: when each was added, who makes it, when it was released and where its facts were read.'[:158],
          ("", "\n\n".join([
              hero("Deploy · Release record", "Every model, dated.", f"When a new open weight model ships, {S['stack']} reads the maker's page, works out how to deploy it, and adds it here.", cta=False),
              '<section class="wide"><div class="reg" data-after><table><thead><tr><th>Added</th><th>Model</th><th>Maker</th><th>Maker\'s release</th><th>Source</th></tr></thead><tbody>'
              + rrows + '</tbody></table><p class="mono">A model is added once its maker has published the weights and a model card.</p></div></section>',
              sec("Deploy one", "Each model has <em>a deployment page.</em>", "", extra='<div class="cta" data-after><a class="btn dark" href="/deploy/">Every model we deploy</a></div>', cls="tint"),
              goal, cta])), active="deploy")


def board_paper(cta, goal):
    """Move 28 (18 Dec 2026): a one page paper a director or ministry officer tables, asking the board to approve a ninety day trial on one operation. Runs in the browser; nothing is sent until they ask."""
    data = {k: [{"op": o, "officer": a, "measure": m} for o, a, m, p in v] for k, v in TRIAL_OPS.items()}
    kinds = "".join(f'<option value="{e(k)}">{e(k)}</option>' for k in TRIAL_OPS)
    form = ('<div class="builder bp-in" data-after>'
            '<p><label for="bp-kind"><b>The institution</b></label><br><select id="bp-kind">' + kinds + '</select></p>'
            '<p><label for="bp-op"><b>The operation</b></label><br><select id="bp-op"></select></p>'
            '<p><label for="bp-c"><b>What one waiting day costs the operation today</b></label><br><input id="bp-c" type="number" min="0" step="1" inputmode="numeric" value="0"> '
            '<select id="bp-cur" aria-label="Currency"><option>PKR</option><option>USD</option></select> <a href="/cost-of-waiting/">Work it out first</a></p>'
            '<p><label for="bp-sp"><b>The sponsor, by role</b></label><br><input id="bp-sp" type="text" value="Managing Director"></p>'
            '<p><label for="bp-ap"><b>The approving officer, by role</b></label><br><input id="bp-ap" type="text" placeholder="Filled from the operation"></p>'
            '</div><div id="bp-out" class="bp-paper" aria-live="polite"></div>'
            '<div class="cta"><button class="btn dark" id="bp-print" type="button">Print the board paper</button><a class="btn out" id="bp-req" href="/contact/">Request a trial for this paper</a><a class="btn out" href="/ai-tender-clauses/">AI tender clauses</a></div>')
    noscript = ("<noscript><p>The paper needs JavaScript to fill in. Its six sections: the decision asked of the board; the operation and its public problem; "
                "the cost of a waiting day in the institution's own figures; what the institution holds; the sponsor and the approving officer; the decision at day ninety.</p></noscript>")
    js = ("<script>(function(){var D=" + json.dumps(data) + ";function g(i){return document.getElementById(i)}"
          "var k=g('bp-kind'),o=g('bp-op'),c=g('bp-c'),cur=g('bp-cur'),sp=g('bp-sp'),ap=g('bp-ap'),out=g('bp-out'),q=g('bp-req'),pr=g('bp-print'),touched=false;"
          "function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}"
          "function f(v){return Math.round(v).toLocaleString('en-US')}"
          "function ops(){o.innerHTML='';D[k.value].forEach(function(r,i){var x=document.createElement('option');x.value=i;x.textContent=r.op;o.appendChild(x)});pick()}"
          "function pick(){if(!touched)ap.value=D[k.value][+o.value||0].officer;show()}"
          "function show(){var r=D[k.value][+o.value||0],day=Math.max(0,+c.value||0),u=cur.value;"
          "var cost=day>0?u+' '+f(day)+' a day, '+u+' '+f(day*30)+' over thirty days, in the institution\\'s own figures.':'To be entered from the institution\\'s own figures before the paper is tabled.';"
          "var S=[['1. The decision asked','The board is asked to approve a ninety day AI trial on one operation: '+r.op+'. No larger contract is approved by this paper.'],"
          "['2. The operation and its problem',r.op+' at '+k.value.toLowerCase()+'. Week one records the baseline: '+r.measure+'.'],"
          "['3. The cost of a waiting day',cost],"
          "['4. What the institution holds','Open weight models on its own hardware inside Pakistan, the ontology of the operation as code in its own repository, every record, the memory and the decisions. There is no licence to renew.'],"
          "['5. Sponsor and approving officer','Sponsor: '+(sp.value||'to be named')+'. Approving officer: '+(ap.value||'to be named')+'. Agents draft; the approving officer accepts, changes or rejects every draft, on the record.'],"
          "['6. The decision at day ninety','The sponsor brings the measured result against the week one baseline back to the board, which decides whether to extend, widen or stop.']];"
          "var h='<p class=\"mono\">Board paper. For approval.</p><h3>A ninety day AI trial on '+esc(r.op.charAt(0).toLowerCase()+r.op.slice(1))+'</h3>';"
          "S.forEach(function(x){h+='<h4>'+esc(x[0])+'</h4><p>'+esc(x[1])+'</p>'});"
          "h+='<p class=\"mono\">Prepared with pakistanstack.com/ai-board-paper/</p>';out.innerHTML=h;"
          "q.href='/contact/?start='+encodeURIComponent('Board paper: '+r.op)}"
          "k.addEventListener('change',function(){touched=false;ops()});o.addEventListener('change',function(){touched=false;pick()});"
          "ap.addEventListener('input',function(){touched=true;show()});[c,cur,sp].forEach(function(x){x.addEventListener('input',show);x.addEventListener('change',show)});"
          "pr.addEventListener('click',function(){try{if(window.gtag)gtag('event','board_paper_printed',{institution:k.value,operation:D[k.value][+o.value||0].op})}catch(x){}window.print()});"
          "q.addEventListener('click',function(){try{if(window.gtag)gtag('event','board_paper_request',{institution:k.value})}catch(x){}});ops()})();</script>")
    write("/ai-board-paper/", "AI Board Paper for State Owned Enterprises Pakistan | Pakistan Stack",
          "A one page paper a director or ministry officer can table at a state owned enterprise board in Pakistan, asking it to approve a ninety day AI trial.",
          ("", "\n\n".join([
              hero("The AI board paper", "A paper your board can approve in one sitting.",
                   "Written for the director or ministry officer who tables the decision at a state owned enterprise in Pakistan. Choose one operation, add your own figure, and print a one page paper asking the board for a ninety day trial.", cta=False),
              sec("The paper", "Six sections, <em>one decision.</em>",
                  "Everything runs in your browser and nothing is sent. The paper names roles, never people, and claims no saving: the figure is yours. When you ask for a trial, the request arrives with the operation already named.",
                  extra=form + noscript + js),
              sec("After the board", "From approval to <em>week one.</em>",
                  "The approved paper becomes the trial: the operation modelled in weeks one to three, agents drafting from week four, the result measured against your own baseline at week thirteen.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/trial-plan/">The ninety day trial plan</a><a class="btn out" href="/trial-plan/build/">Build the trial plan</a><a class="btn out" href="/ai-for-state-owned-enterprises/">AI for state owned enterprises</a><a class="btn out" href="/ai-readiness-state-owned-enterprises/">Score your AI readiness</a></div>', cls="tint"),
              goal, cta])))


READY_PK = [  # move 31 (19 Dec 2026): twelve questions worded only from TENDER and SOV_QA. (layer, question)
    ("Models", "Are the models open weight models whose weights the enterprise holds and can run without any vendor?"),
    ("Compute", "Does every record and every computation stay inside Pakistan, on hardware the enterprise controls or a facility it names?"),
    ("Meaning", "Is the ontology of the operation (assets, people, rules, decisions) kept as code in a repository the enterprise owns?"),
    ("Decisions", "Does every consequential action an agent drafts route to a named approving officer, with every approval and rejection on the record?"),
    ("Memory", "Does what the system learns in operation stay with the enterprise, never reused by a vendor elsewhere?"),
    ("Talent", "Is the system built with the enterprise's own engineers, by a team working in Pakistan?"),
    ("Continuity", "On the last day of a contract, does the enterprise hold the models, ontology, rules, records and memory, with no licence to renew?"),
    ("Baseline", "Is the operation measured against a baseline the enterprise recorded itself, in its own numbers?"),
    ("Agents", "Do agents read the ontology before they act, so no agent guesses what a record means?"),
    ("Learning", "Can the enterprise distill its own decisions into model weights it owns?"),
    ("Understanding", "Can the enterprise inspect the weights it holds and see what the model judges with?"),
    ("Sponsor", "Is one operation, one sponsor and one approving officer named for a first trial?"),
]


def readiness(cta, goal):
    """Move 31 (19 Dec 2026): a twelve question AI readiness self assessment for a state owned enterprise, scored in the browser; nothing is sent until they ask."""
    qs = "".join(f'<li><p class="mono">{i:02d} · {e(l)}</p><h3>{e(q)}</h3><p class="rd-a" role="radiogroup" aria-label="{e(l)}">'
                 + "".join(f'<label><input type="radio" name="rd{i}" value="{v}"{" checked" if v == "u" else ""}> {t}</label>'
                           for v, t in (("h", "Held by us in Pakistan"), ("v", "Held by a vendor"), ("u", "Not known"))) + '</p></li>'
                 for i, (l, q) in enumerate(READY_PK, 1))
    form = ('<ol class="steps rd-in" data-after>' + qs + '</ol><div id="rd-out" class="bp-paper" aria-live="polite"></div>'
            '<div class="cta"><button class="btn dark" id="rd-print" type="button">Print the gap sheet</button><a class="btn out" id="rd-req" href="/contact/">Request a trial on the weakest layer</a><a class="btn out" href="/ai-board-paper/">The AI board paper</a></div>')
    noscript = "<noscript><p>The score needs JavaScript. Count the questions your enterprise answers with held by us in Pakistan: that is your score out of twelve.</p></noscript>"
    js = ("<script>(function(){var L=" + json.dumps([l for l, q in READY_PK]) + ",Q=" + json.dumps([q for l, q in READY_PK]) + ";"
          "function g(i){return document.getElementById(i)}var out=g('rd-out'),req=g('rd-req'),pr=g('rd-print');"
          "function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}"
          "function show(){var n=0,gap=[];L.forEach(function(l,i){var x=document.querySelector('input[name=rd'+(i+1)+']:checked');var v=x?x.value:'u';if(v==='h')n++;else gap.push([l,Q[i],v])});"
          "var w=gap.length?gap[0][0]:'none';"
          "var h='<p class=\"mono\">AI readiness gap sheet</p><h3>'+n+' of 12 layers held in Pakistan</h3>';"
          "if(gap.length){h+='<p>Weakest layer: <b>'+esc(w)+'</b>. The gaps, in order:</p><ul>';gap.forEach(function(r){h+='<li><b>'+esc(r[0])+'</b> ('+(r[2]==='v'?'held by a vendor':'not known')+'): '+esc(r[1])+'</li>'});h+='</ul>'}"
          "else{h+='<p>Every layer is held. The next step is a trial on one operation, measured against your own baseline.</p>'}"
          "h+='<p class=\"mono\">Prepared with pakistanstack.com/ai-readiness-state-owned-enterprises/</p>';out.innerHTML=h;"
          "req.href='/contact/?start='+encodeURIComponent('Readiness: '+n+' of 12, weakest layer '+w);req.dataset.score=n}"
          "document.querySelectorAll('.rd-a input').forEach(function(x){x.addEventListener('change',show)});"
          "pr.addEventListener('click',function(){try{if(window.gtag)gtag('event','readiness_printed',{score:req.dataset.score})}catch(x){}window.print()});"
          "req.addEventListener('click',function(){try{if(window.gtag)gtag('event','readiness_request',{score:req.dataset.score})}catch(x){}});show()})();</script>")
    write("/ai-readiness-state-owned-enterprises/", "AI Readiness for State Owned Enterprises in Pakistan | Pakistan Stack",
          "Twelve questions a state owned enterprise in Pakistan answers to score its own AI readiness, layer by layer, ending in a printable gap sheet.",
          ("", "\n\n".join([
              hero("AI readiness", "Score your enterprise in twelve questions.",
                   "Written for the officer at a state owned enterprise or government institution in Pakistan who must say where the enterprise stands on AI. Answer each layer, see what the enterprise holds and what it does not, and print the gap sheet.", cta=False),
              sec("The assessment", "Twelve layers, <em>one score.</em>",
                  "Everything runs in your browser and nothing is sent. Each question asks who holds one layer of the system. When you ask for a trial, the request arrives with your score and your weakest layer already named.",
                  extra=form + noscript + js),
              sec("After the score", "Close the weakest layer <em>on one operation.</em>",
                  "A ninety day trial on one operation closes the gaps in order, measured against your own baseline, and the board paper asks for it in one sitting.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/trial-plan/">The ninety day trial plan</a><a class="btn out" href="/ai-tender-clauses/">AI tender clauses</a><a class="btn out" href="/sovereign-ai/">What sovereign AI means for Pakistan</a></div>', cls="tint"),
              goal, cta])))


def main():
    print(f"graph: {graph_data()} objects")
    total = 0
    for slug, name, line, designs in INDUSTRIES:
        out = os.path.join(HERE, "ontology", slug)
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "index.html"), "w") as f:
            f.write(page(slug, name, line, designs))
        TITLES[f"/ontology/{slug}/"] = (f"Ontology for {name} in Pakistan | Pakistan Stack", ont_desc(name, line))
        total += 1
    print(f"built {total} industry pages")
    site()


if __name__ == "__main__":
    main()
