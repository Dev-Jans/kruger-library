#!/usr/bin/env python3
"""Builds the whole static site from data files. No third-party packages.

    python3 tools/build_site.py

Inputs
  data/site.json        site title and tagline
  data/taxonomy.json    categories > subcategories > species (from the uploaded species list)
  data/qa.json          answered questions (added as research is done)
  data/digests.json     digest archive entries
  content/<category>/<slug>.html   a finished article body (optional; a species without one gets a "in preparation" page)

Outputs: index.html, species/**, qa/**, digests/, sky/, about/, search/, 404.html, assets/js/data.js, assets/js/qa-data.js
"""
import json, os, re, html, datetime, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
J = lambda p: json.load(open(p, encoding='utf-8'))
SITE = J('data/site.json')
TAX = J('data/taxonomy.json')['categories']
QA = J('data/qa.json') if os.path.exists('data/qa.json') else []
DIG = J('data/digests.json') if os.path.exists('data/digests.json') else []
E = html.escape
TODAY = datetime.date.today().isoformat()

OUTLINE = {
 'mammals': ['How it got its name', 'Identification and anatomy', 'Behaviour and social life', 'Diet and foraging', 'Ecological role and niche', 'Symbiotic and other relationships', 'Movement, range and population history', 'Local names and beliefs', 'Diagrams and references'],
 'birds': ['How it got its name', 'Morphology (shape, plumage, bill, wings)', 'Biology and breeding', 'Behaviour and communication', 'Migration and movement', 'Ecological role and niche', 'Symbiotic and other relationships', 'Status and threats', 'Local names and beliefs', 'Diagrams and references'],
 'reptiles': ['How it got its name', 'Identification and anatomy', 'Biology, temperature and the dry season', 'Diet, hunting and defence', 'Ecological role and niche', 'Symbiotic and other relationships', 'Myths and local beliefs', 'Diagrams and references'],
 'amphibians': ['How it got its name', 'Identification and call', 'Biology and life cycle', 'Rain, breeding and the dry season', 'Ecological role and niche', 'Symbiotic and other relationships', 'Local names and beliefs', 'Diagrams and references'],
 'fish': ['How it got its name', 'Identification and anatomy', 'Biology and breeding', 'Feeding and place in the food web', 'Ecological role and niche', 'Symbiotic and other relationships', 'Status, introductions and threats', 'Diagrams and references'],
 'arthropods': ['How it got its name', 'Identification and body plan', 'Life cycle and biology', 'Behaviour and communication', 'Ecological role and niche', 'Symbiotic and other relationships', 'Medical, farming or ecological importance', 'Local names and beliefs', 'Diagrams and references'],
 'plants': ['How it got its name', 'Identification: how to tell it apart', 'Biology, growth and reproduction', 'Ecological role and niche', 'Symbiotic and other relationships', 'Medicinal and traditional uses', 'Traditions and cultural beliefs', 'Diagrams and references'],
 'diseases': ['What it is', 'Cause and how it spreads', 'Signs in animals', 'Risk to people (zoonotic?)', 'Effects on wildlife and the ecosystem', 'Detection, management and history in the Lowveld', 'Diagrams and references'],
}

def slug_url(cat, slug): return f'species/{cat}/{slug}.html'

# ------------------------------------------------------------------ collect articles
def read_article(cat, slug):
    p = f'content/{cat}/{slug}.html'
    if not os.path.exists(p): return None
    s = open(p, encoding='utf-8').read()
    meta = {}
    m = re.match(r'\s*<!--\s*meta:\s*(\{.*?\})\s*-->', s, re.S)
    if m:
        meta = json.loads(m.group(1)); s = s[m.end():]
    return {'meta': meta, 'body': s}

flat = []
for c in TAX:
    for sc in c['subcats']:
        for sp in sc['species']:
            sp['_cat'] = c; sp['_sub'] = sc
            sp['_art'] = read_article(c['id'], sp['slug'])
            flat.append(sp)
for c in TAX:
    c['n'] = sum(len(s['species']) for s in c['subcats'])
    c['done'] = sum(1 for s in c['subcats'] for x in s['species'] if x['_art'])
TOTAL, DONE = len(flat), sum(1 for x in flat if x['_art'])

# ------------------------------------------------------------------ shell
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M3 24h26" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="M16 24V13" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="M5 13c2-5 7-6 11-3 4-3 9-2 11 3-4-1-8 0-11 2-3-2-7-3-11-2z" fill="#b8892b"/></svg>'

def shell(title, depth, body, desc='', about=''):
    r = '../' * depth or './'
    cats_nojs = ''.join(f'<li><a href="{r}species/{c["id"]}/index.html">{E(c["name"])}</a></li>' for c in TAX)
    d = desc or SITE['tagline']
    return f'''<!doctype html>
<html lang="en-ZA" data-root="{r}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(d)}">
<meta name="theme-color" content="#1f4d3a">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <button class="menu-btn" id="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="sidebar">&#9776;</button>
  <a class="brand" href="{r}index.html">{LOGO}<span class="t">{E(SITE['title'])}<small>{E(SITE['short'])}</small></span></a>
  <div class="searchbox" role="search">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
    <input id="q" type="search" placeholder="Search species, topics, answers…  ( / )" autocomplete="off" aria-label="Search the site" aria-controls="results">
    <div class="results" id="results" role="listbox"></div>
  </div>
  <button class="ask-btn hdr" data-ask="" data-about="{E(about)}" type="button">Ask a question</button>
  <button class="icon-btn" id="theme-btn" type="button" aria-label="Change theme">&#9680;</button>
</header>
<div class="layout">
  <aside class="sidebar" id="sidebar" aria-label="Menu"><nav><ul>{cats_nojs}</ul></nav></aside>
  <div class="scrim"></div>
  <main id="main"><div class="wrap">
{body}
  </div></main>
</div>
<button class="ask-btn fab" data-ask="" data-about="{E(about)}" type="button">Ask a question</button>
<dialog id="ask-dlg" aria-labelledby="ask-h">
  <form method="dialog" onsubmit="return false">
    <h2 id="ask-h">Ask a research question</h2>
    <p class="small" id="ask-note"></p>
    <label for="ask-q">Your question</label>
    <textarea id="ask-q" placeholder="For example: why do hippos make their distinct call, and how?"></textarea>
    <label for="ask-about">Species or group it belongs to (optional)</label>
    <input id="ask-about" list="ask-list" placeholder="e.g. Birds › Vultures, or a species name">
    <datalist id="ask-list"></datalist>
    <div class="row">
      <button type="button" class="btn ghost" id="ask-cancel">Cancel</button>
      <button type="button" class="btn ghost" id="ask-copy">Copy question</button>
      <button type="button" class="btn primary" id="ask-send">Send as GitHub issue</button>
    </div>
  </form>
</dialog>
<script src="{r}assets/js/config.js"></script>
<script src="{r}assets/js/data.js"></script>
<script src="{r}assets/js/qa-data.js"></script>
<script src="{r}assets/js/site.js"></script>
</body>
</html>
'''

def write(path, s):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)

def fix_root(s, depth): return s.replace('{{ROOT}}', '../' * depth or './')

# ------------------------------------------------------------------ species pages
def tags_html(sp):
    out = ''
    for t in sp.get('tags', []):
        cls = 'big5' if t == 'Big 5' else ('mig' if 'migrant' in t else '')
        out += f'<span class="tag {cls}">{E(t)}</span>'
    return f'<div class="tags">{out}</div>' if out else ''

def crumbs(sp, depth):
    r = '../' * depth
    c, s = sp['_cat'], sp['_sub']
    return f'<div class="crumbs"><a href="{r}index.html">Home</a> &rsaquo; <a href="{r}species/{c["id"]}/index.html">{E(c["name"].split(":")[0])}</a> &rsaquo; {E(s["name"])}</div>'

catflat = {}
for c in TAX:
    catflat[c['id']] = [sp for s in c['subcats'] for sp in s['species']]

def pager(sp):
    lst = catflat[sp['_cat']['id']]; i = lst.index(sp)
    h = '<nav class="pager" aria-label="Previous and next">'
    if i > 0: h += f'<a href="{lst[i-1]["slug"]}.html"><small>&larr; Previous</small>{E(lst[i-1]["name"])}</a>'
    else: h += '<span></span>'
    if i < len(lst) - 1: h += f'<a class="next" href="{lst[i+1]["slug"]}.html"><small>Next &rarr;</small>{E(lst[i+1]["name"])}</a>'
    return h + '</nav>'

def species_page(sp):
    c, s = sp['_cat'], sp['_sub']
    art = sp['_art']
    body = crumbs(sp, 2) + f'<h1>{E(sp["name"])}</h1>'
    sci = sp.get('sci') or (art['meta'].get('sci') if art else '')
    if sci: body += f'<p class="sci">{E(sci)}</p>'
    body += tags_html(sp)
    if art:
        m = art['meta']
        body += '<div class="meta-row"><span class="status done">Article published</span>'
        if m.get('updated'): body += f'<span>Updated {E(m["updated"])}</span>'
        if m.get('read'): body += f'<span>{int(m["read"])} min read</span>'
        body += '</div>'
        if m.get('summary'): body += f'<p class="lede">{E(m["summary"])}</p>'
        body += '<div class="article">' + fix_root(art['body'], 2) + '</div>'
    else:
        body += '<p><span class="status todo">Article in preparation</span></p>'
        facts = {}
        if sp.get('listed_as'): facts['As written in your list'] = sp['listed_as']
        facts['Group'] = f'{c["name"].split(":")[0]} › {s["name"]}'
        for k, v in sp.get('facts', {}).items(): facts[k] = v
        body += '<div class="card"><h2 style="margin-top:0;border:0">From your species list</h2><dl class="facts">' + ''.join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in facts.items()) + '</dl>'
        if sp.get('note'): body += f'<p class="small" style="margin-bottom:0">Note: {E(sp["note"])}</p>'
        body += '</div>'
        body += '<h2>What this article will cover</h2><ol class="outline">' + ''.join(f'<li>{E(x)}</li>' for x in OUTLINE[c['id']]) + '</ol>'
        body += '<div class="notice"><strong>This article has not been written yet.</strong> Each article is researched from peer-reviewed papers and official sources, with diagrams, and added one at a time. You can ask a question about this species below and it will be researched sooner.</div>'
    body += f'<h2>Questions about this {"topic" if c["id"]=="diseases" else "species"}</h2><div data-qa="{sp["slug"]}" data-label="{E(sp["name"])}" data-about="{E(c["name"].split(":")[0])} › {E(sp["name"])}"></div>'
    body += pager(sp)
    desc = (art['meta'].get('summary') if art else '') or f'{sp["name"]}: {c["name"].split(":")[0].lower()} of the Greater Kruger and Sabi Sand. Article in preparation.'
    write(f'species/{c["id"]}/{sp["slug"]}.html', shell(f'{sp["name"]} | {SITE["title"]}', 2, body, desc, about=f'{c["name"].split(":")[0]} › {sp["name"]}'))

for sp in flat: species_page(sp)

# ------------------------------------------------------------------ category pages
for c in TAX:
    pct = round(100 * c['done'] / c['n']) if c['n'] else 0
    b = f'<div class="crumbs"><a href="../../index.html">Home</a> &rsaquo; {E(c["name"])}</div><h1>{E(c["name"])}</h1><p class="lede">{E(c["blurb"])}</p>'
    b += f'<p><span class="status {"done" if c["done"] else "todo"}">{c["done"]} of {c["n"]} articles published</span></p><div class="bar" style="max-width:340px"><i style="width:{pct}%"></i></div>'
    b += '<p class="small">A filled dot means the article is published. Subgroups are reading aids chosen for this site; they are not a formal classification.</p>'
    for s in c['subcats']:
        b += f'<div class="subgroup" id="{s["id"]}"><h2>{E(s["name"])}</h2><span class="small">{len(s["species"])}</span></div><ul class="splist">'
        for sp in s['species']:
            b += f'<li><a href="{sp["slug"]}.html"><span>{E(sp["name"])}' + (f'<br><span class="small">{E(sp["sci"])}</span>' if sp.get('sci') else '') + f'</span><span class="dot{" on" if sp["_art"] else ""}" title="{"article published" if sp["_art"] else "article in preparation"}"></span></a></li>'
        b += '</ul>'
    b += f'<h2>Questions about {E(c["name"].split(":")[0].lower())}</h2><div data-qa="" data-qa-cat="{c["id"]}" data-label="{E(c["name"].split(":")[0].lower())}" data-about="{E(c["name"].split(":")[0])}"></div>'
    write(f'species/{c["id"]}/index.html', shell(f'{c["name"]} | {SITE["title"]}', 2, b, c['blurb'], about=c['name'].split(':')[0]))

# ------------------------------------------------------------------ Q&A pages
def qa_preview(e):
    t = re.sub(r'<[^>]+>', ' ', e.get('answer_html', '')); t = re.sub(r'\s+', ' ', t).strip()
    return t[:220] + ('…' if len(t) > 220 else '')
slug2sp = {sp['slug']: sp for sp in flat}
qa_js = []
for e in QA:
    sps = [slug2sp[s] for s in e.get('species', []) if s in slug2sp]
    cats = sorted(set(e.get('cats', []) + [x['_cat']['id'] for x in sps]))
    labels = [x['name'] for x in sps] + [next(c['name'].split(':')[0] for c in TAX if c['id'] == k) for k in e.get('cats', [])]
    qa_js.append({'id': e['id'], 'q': e['question'], 'species': e.get('species', []), 'cats': cats, 'date': e.get('date', ''), 'preview': qa_preview(e), 'labels': labels})
    b = f'<div class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="index.html">Questions and answers</a></div><h1>{E(e["question"])}</h1>'
    b += '<div class="tags">' + ''.join(f'<a class="tag" href="../species/{x["_cat"]["id"]}/{x["slug"]}.html">{E(x["name"])}</a>' for x in sps) + f'<span class="tag">{E(e.get("date",""))}</span></div>'
    b += '<div class="article">' + fix_root(e.get('answer_html', ''), 1) + '</div>'
    if e.get('sources'):
        b += '<h2>Sources</h2><ol class="refs">' + ''.join(f'<li><a href="{E(s["url"])}">{E(s["title"])}</a></li>' for s in e['sources']) + '</ol>'
    write(f'qa/{e["id"]}.html', shell(f'{e["question"]} | {SITE["title"]}', 1, b, qa_preview(e)))

b = '<h1>Questions and answers</h1><p class="lede">Questions from readers, researched and answered in the same way as the articles. Each answer is attached to the species or group it belongs to.</p>'
b += '<p><button class="btn primary" data-ask="" type="button">Ask a question</button></p>'
b += '<div class="filters"><select id="qa-cat" aria-label="Filter by category"></select><input id="qa-text" type="search" placeholder="Filter questions…" aria-label="Filter questions"></div><div id="qa-list"></div>'
write('qa/index.html', shell(f'Questions and answers | {SITE["title"]}', 1, b, 'Researched answers to reader questions.'))

# ------------------------------------------------------------------ digests
b = '<h1>Digest archive</h1><p class="lede">The dated research digests that came before the articles. They stay here as a record; finished material is moved into the species articles.</p>'
for d in sorted(DIG, key=lambda x: x['date'], reverse=True):
    size = ''
    if os.path.exists(d['file']): size = f' ({os.path.getsize(d["file"])/1e6:.1f} MB PDF)'
    note = f'<p class="small">{E(d["note"])}</p>' if d.get('note') else ''
    b += f'<article class="qa-item"><h3><a href="../{E(d["file"])}">{E(d["title"])}</a></h3><p>{E(d["summary"])}</p>{note}<div class="tags"><span class="tag">{E(d["date"])}</span><span class="tag">PDF{size}</span></div></article>'
if not DIG: b += '<div class="notice">No digests yet.</div>'
write('digests/index.html', shell(f'Digest archive | {SITE["title"]}', 1, b, 'Dated research digests.'))

# ------------------------------------------------------------------ sky
sky_py = 'sky/index.html'
b = '''<h1>Night sky from the Lowveld</h1>
<p class="lede">What can be seen from the Greater Kruger each week, with the local names and beliefs that go with it.</p>
<div class="notice"><strong>This section is a framework.</strong> Weekly sky notes are added to the digest archive first (see the latest digest PDF), and the finished material is moved here.</div>
<h2>What each sky page will contain</h2>
<ul>
<li>Events visible from the area that week, with times worked out for Skukuza and the method stated.</li>
<li>The planets, Moon phase and moonrise and moonset, and dark-sky windows.</li>
<li>One or two focus subjects: a constellation, a star, a deep-sky object, or the Moon.</li>
<li>Tsonga names and beliefs, with the source for each and a note where a name is uncertain.</li>
<li>Sky maps drawn for the week.</li>
</ul>
<p><a class="btn primary" href="../digests/index.html">Open the digest archive</a></p>
<h2>Questions about the night sky</h2><div data-qa="" data-qa-cat="sky" data-label="the night sky" data-about="Night sky"></div>'''
write(sky_py, shell(f'Night sky | {SITE["title"]}', 1, b, 'Weekly night sky notes for the Lowveld.'))

# ------------------------------------------------------------------ about
b = f'''<h1>About and method</h1>
<p class="lede">{E(SITE['about'])}</p>
<h2>How each article is made</h2>
<ol>
<li><strong>Questions first.</strong> An article is built around the why-and-how questions a curious person would ask about the species: how it lives, why it looks and behaves the way it does, and what it does for the ecosystem.</li>
<li><strong>Sources, strongest first.</strong> Peer-reviewed papers, then official agencies and institutes (for example SANParks, SANBI, the Endangered Wildlife Trust, universities and museums), then quality journalism. Social media and content farms are not used, and Wikipedia is not cited.</li>
<li><strong>Evidence is labelled.</strong> A single small study is called that. Where sources disagree, the disagreement is shown. Where nothing was found, the article says so instead of filling the gap.</li>
<li><strong>Every claim has a reference.</strong> Numbered references sit at the end of each paragraph, and each article has its own reference list with links.</li>
<li><strong>How it got its name.</strong> Each article explains the name and where it came from, and says when the origin is uncertain.</li>
<li><strong>Diagrams.</strong> Drawings are labelled as schematic when they are not to scale or not measured, and they show only what the sources support.</li>
</ol>
<h2>Asking questions</h2>
<p>The <em>Ask a question</em> button is on every page. A question opens as a GitHub issue in this site&rsquo;s repository. It is researched, and the answer is added to the Q&amp;A and attached to the species or group you chose.</p>
<h2>Where the list comes from</h2>
<p>The categories and species follow a field-guide species list for the Sabi Sand area of the Greater Kruger. Spellings follow that list and are checked when each article is researched. Groupings inside a category are reading aids chosen for this site. In the list as supplied, bird number 344 is missing, so 346 birds appear.</p>
<p class="small">{TOTAL} entries in total; {DONE} articles published. Built {TODAY}.</p>'''
write('about/index.html', shell(f'About and method | {SITE["title"]}', 1, b, 'How the articles are researched and written.'))

# ------------------------------------------------------------------ search page
b = '<h1>Search</h1><div id="search-results"></div>'
write('search/index.html', shell(f'Search | {SITE["title"]}', 1, b, 'Search results'))

# ------------------------------------------------------------------ 404
b = '<h1>Page not found</h1><p>That page does not exist (yet). Try the search box above, or go back <a href="./index.html">home</a>.</p>'
# GitHub Pages serves 404.html at whatever address was asked for, so relative paths need a base
base_js = '<script>(function(){if(location.protocol==="file:")return;var s=location.pathname.split("/");var g=/\\.github\\.io$/.test(location.hostname)&&s.length>2;document.write("<base href=\\""+(g?"/"+encodeURIComponent(decodeURIComponent(s[1]))+"/":"/")+"\\">")})()</script>'
write('404.html', shell(f'Not found | {SITE["title"]}', 0, b).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + base_js, 1))

# ------------------------------------------------------------------ home
cards = ''
for c in TAX:
    pct = round(100 * c['done'] / c['n']) if c['n'] else 0
    cards += f'<a class="catcard" href="species/{c["id"]}/index.html"><h3>{E(c["name"].split(":")[0])}</h3><p>{E(c["blurb"])}</p><div class="bar"><i style="width:{pct}%"></i></div><div class="small" style="margin-top:6px">{c["done"]} of {c["n"]} articles published</div></a>'
cards += '<a class="catcard" href="sky/index.html"><h3>Night sky</h3><p>What to see from the Lowveld each week, with Tsonga names and beliefs.</p><div class="small">Weekly notes in the digest archive</div></a>'
latest = sorted(DIG, key=lambda x: x['date'], reverse=True)[:3]
lt = ''.join(f'<li><a href="{E(d["file"])}">{E(d["title"])}</a><br><span class="small">{E(d["summary"])}</span></li>' for d in latest)
pub = [sp for sp in flat if sp['_art']]
pub_html = ''.join(f'<li><a href="{slug_url(sp["_cat"]["id"], sp["slug"])}">{E(sp["name"])}</a> <span class="small">&middot; {E(sp["_cat"]["name"].split(":")[0])}</span></li>' for sp in pub[:8])
bg = '<svg class="bg" viewBox="0 0 200 120" aria-hidden="true"><path d="M0 100h200" stroke="#fff" stroke-width="3"/><path d="M100 100V52" stroke="#fff" stroke-width="4"/><path d="M20 52c10-24 38-30 80-14 42-16 70-10 80 14-30-6-56-2-80 10-24-12-50-16-80-10z" fill="#fff"/></svg>'
b = f'''<section class="hero">{bg}
<h1>{E(SITE['title'])}</h1>
<p>{E(SITE['tagline'])}</p>
<div class="actions"><a class="btn primary" href="species/mammals/index.html">Browse the species</a><button class="btn ghost" type="button" data-ask="">Ask a question</button></div>
</section>
<p class="lede" style="font-family:var(--read)">{E(SITE['intro'])}</p>
<h2>Browse by category</h2>
<div class="grid">{cards}</div>
<div class="grid" style="margin-top:22px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
 <div class="card"><h3 style="margin-top:0">Latest research</h3>{('<ul>' + pub_html + '</ul><p class="small">Published articles, newest listed first by category.</p>') if pub else ''}<ul>{lt}</ul><p><a href="digests/index.html">Digest archive &rarr;</a></p></div>
 <div class="card"><h3 style="margin-top:0">Questions and answers</h3><p>Ask anything about the animals, plants, rocks and sky of the Greater Kruger. Questions are researched properly and the answers are kept here, attached to the right species.</p><p><a class="btn primary" href="qa/index.html">See the Q&amp;A</a></p></div>
 <div class="card"><h3 style="margin-top:0">How the articles are made</h3><p>Technical enough for a guide, clear enough for anyone: sources are named, evidence is graded, and every article explains where the name came from.</p><p><a href="about/index.html">About and method &rarr;</a></p></div>
</div>
<p class="small" style="margin-top:22px">{TOTAL} species and topics listed; {DONE} articles published so far. New articles are added one section at a time.</p>'''
write('index.html', shell(SITE['title'], 0, b, SITE['tagline']))

# ------------------------------------------------------------------ data files for the browser
cats_js = []
idx = []
for c in TAX:
    subs = []
    for s in c['subcats']:
        subs.append({'id': s['id'], 'name': s['name'], 'sp': [[x['slug'], x['name'], 1 if x['_art'] else 0] for x in s['species']]})
        for x in s['species']:
            text = ' '.join([x.get('listed_as', ''), ' '.join(x.get('tags', [])), x.get('note', ''), ' '.join(str(v) for v in x.get('facts', {}).values())])
            if x['_art']:
                text += ' ' + x['_art']['meta'].get('summary', '') + ' ' + ' '.join(re.findall(r'<h[23][^>]*>(.*?)</h[23]>', x['_art']['body']))
            idx.append([x['name'], slug_url(c['id'], x['slug']), c['name'].split(':')[0], s['name'], x.get('sci', ''), 1 if x['_art'] else 0, re.sub(r'<[^>]+>', '', text), 'sp'])
    cats_js.append({'id': c['id'], 'name': c['name'], 'blurb': c['blurb'], 'n': c['n'], 'done': c['done'], 'subs': subs})
for e in qa_js:
    idx.append([e['q'], f'qa/{e["id"]}.html', 'Q&A', '', '', 1, e['preview'], 'qa'])
idx.append(['Night sky', 'sky/index.html', 'Night sky', '', '', 1, 'astronomy planets moon stars constellations Tsonga', 'page'])
idx.append(['Digest archive', 'digests/index.html', 'Digests', '', '', 1, 'weekly research digest pdf', 'page'])
write('assets/js/data.js', 'window.SITE=' + json.dumps({'title': SITE['title'], 'cats': cats_js, 'idx': idx}, ensure_ascii=False, separators=(',', ':')) + ';\n')
write('assets/js/qa-data.js', 'window.QA=' + json.dumps(qa_js, ensure_ascii=False, separators=(',', ':')) + ';\n')

# sitemap-style list for checking
print(f'built {TOTAL} species pages ({DONE} published), {len(QA)} Q&A, {len(DIG)} digests')
