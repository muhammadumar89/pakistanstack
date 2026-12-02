#!/usr/bin/env python3
"""Builds the industry ontology pages from the published Pakistan reference designs.

Reads each design's ontology/objects.json from the research repository and writes
ontology/<industry>/index.html. Run again whenever a design is added:  python3 build.py
"""
import html, json, os, sys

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


def nav(root="/"):
    items = "".join(f'<a href="/ontology/{slug}/">{e(name)}</a>' for slug, name, _, _ in INDUSTRIES)
    return f'''<header class="nav" id="nav">
  <a class="logo" href="{root}" aria-label="Pakistan Stack">{MARK}<span>PAKISTAN <b>Stack</b></span></a>
  <nav class="links" id="links">
    <a href="{root}#aineko">Aineko</a>
    <a href="{root}#hyper">Hyper Ontology</a>
    <a href="{root}#agents">Agents</a>
    <div class="drop">
      <button type="button" aria-expanded="false">Industries <i>▾</i></button>
      <div class="menu"><p class="mono">Ontology for</p>{items}</div>
    </div>
    <a href="{root}#developers">Developers</a>
    <a href="{root}#vision">The Stack</a>
    <a href="{root}#about">About</a>
  </nav>
  <a class="btn white" href="{SITE}/contact/">Talk to us</a>
  <button class="burger" type="button" aria-label="Menu" aria-controls="links"><i></i><i></i></button>
</header>'''


def footer(root="/"):
    inds = "".join(f'<a href="/ontology/{slug}/">{e(name)}</a>' for slug, name, _, _ in INDUSTRIES)
    return f'''<footer class="foot">
  <div class="foot-in">
    <div class="brand">
      <a class="logo" href="{root}">{MARK}<span>PAKISTAN <b>Stack</b></span></a>
      <p>AI coding agents for enterprise ontologies.</p>
    </div>
    <div><p class="mono">Platform</p><a href="{root}#aineko">Aineko</a><a href="{root}#hyper">Hyper Ontology</a><a href="{root}#agents">Hyper Pragma</a><a href="{root}#agents">Hyper Engram</a><a href="{root}#developers">Developers</a><a href="{root}#sovereign">Sovereign by design</a></div>
    <div><p class="mono">Ontology for</p>{inds}</div>
    <div><p class="mono">The Stack</p><a href="{root}#idea">The idea</a><a href="{root}#pov">Point of view</a><a href="{root}#vision">The four layers</a></div>
    <div><p class="mono">Company</p><a href="{root}#about">About</a><a href="{SITE}/contact/">Contact</a><a href="{SITE}">CodeNinja Atoms</a></div>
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
      <a class="btn line" href="/#aineko">See Aineko work</a>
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
      <a class="btn line" href="/#aineko">See Aineko work</a>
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
    with open(os.path.join(HERE, "graph-data.js"), "w") as f:
        f.write("window.PK_GRAPH=" + json.dumps({"clusters": clusters}, separators=(",", ":")) + ";\n")
    return sum(len(c["nodes"]) for c in clusters)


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


if __name__ == "__main__":
    if "--nav" in sys.argv:
        print(nav("")); print("=====FOOT====="); print(footer(""))
    else:
        main()
