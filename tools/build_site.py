#!/usr/bin/env python3
"""Builds the whole static site from data files. No third-party packages.

    python3 tools/build_site.py

Inputs
  data/site.json        site title and tagline
  data/taxonomy.json    categories > subcategories > species (from the uploaded species list)
  data/tree/*.txt       the tree for each category, holding every entry on the list
  data/south-africa/*.txt  the other South African animals, hung onto the same trees
  data/qa.json          answered questions (added as research is done)
  content/<category>/<slug>.html   a finished article body (optional; a species without one gets a "in preparation" page)

Outputs: index.html, species/**, qa/**, astronomy/, sky/, about/, search/, 404.html, assets/js/data.js, assets/js/qa-data.js
"""
import json, os, re, html, datetime, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
J = lambda p: json.load(open(p, encoding='utf-8'))
SITE = J('data/site.json')
TAX = J('data/taxonomy.json')['categories']
QA = J('data/qa.json') if os.path.exists('data/qa.json') else []
E = html.escape
TODAY = datetime.date.today().isoformat()
# changes only when a style or script changes, so browsers fetch the new one
VER = hashlib.md5(b''.join(open('assets/' + f, 'rb').read() for f in ('css/site.css', 'js/site.js', 'js/tree.js', 'js/record.js'))).hexdigest()[:8]

# changes whenever the content does, so the menu and the search never run on an old copy
import glob
DVER = hashlib.md5(b''.join(open(f, 'rb').read() for f in sorted(glob.glob('data/**/*.*', recursive=True) + glob.glob('content/**/*.html', recursive=True) + ['tools/build_site.py']))).hexdigest()[:8]

OUTLINE = {
 'mammals': ['How it got its name', 'Identification and anatomy', 'Behaviour and social life', 'Diet and foraging', 'Ecological role and niche', 'Symbiotic and other relationships', 'Movement, range and population history', 'Local names and beliefs', 'Diagrams and references'],
 'birds': ['How it got its name', 'Morphology (shape, plumage, bill, wings)', 'Biology and breeding', 'Behaviour and communication', 'Migration and movement', 'Ecological role and niche', 'Symbiotic and other relationships', 'Status and threats', 'Local names and beliefs', 'Diagrams and references'],
 'reptiles': ['How it got its name', 'Identification and anatomy', 'Biology, temperature and the dry season', 'Diet, hunting and defence', 'Ecological role and niche', 'Symbiotic and other relationships', 'Myths and local beliefs', 'Diagrams and references'],
 'amphibians': ['How it got its name', 'Identification and call', 'Biology and life cycle', 'Rain, breeding and the dry season', 'Ecological role and niche', 'Symbiotic and other relationships', 'Local names and beliefs', 'Diagrams and references'],
 'fish': ['How it got its name', 'Identification and anatomy', 'Biology and breeding', 'Feeding and place in the food web', 'Ecological role and niche', 'Symbiotic and other relationships', 'Status, introductions and threats', 'Diagrams and references'],
 'arthropods': ['How it got its name', 'Identification and body plan', 'Life cycle and biology', 'Behaviour and communication', 'Ecological role and niche', 'Symbiotic and other relationships', 'Medical, farming or ecological importance', 'Local names and beliefs', 'Diagrams and references'],
 'invertebrates': ['How it got its name', 'Identification and body plan', 'Life cycle and biology', 'Behaviour and feeding', 'Ecological role and niche', 'Symbiotic and other relationships', 'Uses, harvesting and threats', 'Diagrams and references'],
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

def shell(title, depth, body, desc='', about='', wide=False, script=''):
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
<link rel="stylesheet" href="{r}assets/css/site.css?v={VER}">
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
  <main id="main"><div class="wrap{' wide' if wide else ''}">
{body}
  </div></main>
</div>
<button class="ask-btn fab" data-ask="" data-about="{E(about)}" type="button">Ask a question</button>
<dialog id="ask-dlg" aria-labelledby="ask-h">
  <form method="dialog" onsubmit="return false">
    <h2 id="ask-h">Ask a research question</h2>
    <p class="small" id="ask-note"></p>
    <label for="ask-q" id="ask-q-l">Your question</label>
    <textarea id="ask-q" placeholder="For example: why do hippos make their distinct call, and how?"></textarea>
    <div class="fix-only"><label for="ask-src">A source that disagrees (optional)</label><input id="ask-src" placeholder="Link, book or paper"></div>
    <label for="ask-about">Where it belongs</label>
    <input id="ask-about" list="ask-list" placeholder="e.g. Birds › Vultures, or a species name">
    <datalist id="ask-list"></datalist>
    <div class="row">
      <button type="button" class="btn ghost" id="ask-cancel">Cancel</button>
      <button type="button" class="btn ghost" id="ask-copy">Copy text</button>
      <button type="button" class="btn primary" id="ask-send">Send as GitHub issue</button>
    </div>
  </form>
</dialog>
<script src="{r}assets/js/config.js"></script>
<script src="{r}assets/js/data.js?v={DVER}"></script>
<script src="{r}assets/js/qa-data.js?v={DVER}"></script>
<script src="{r}assets/js/site.js?v={VER}"></script>{script}
</body>
</html>
'''

def write(path, s):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)

def fix_root(s, depth): return s.replace('{{ROOT}}', '../' * depth or './')

# ------------------------------------------------------------------ common names and subspecies (data/names, data/subspecies)
def lines(p): return [ln.rstrip('\n') for ln in open(p, encoding='utf-8') if ln.strip() and ln[0] != '#'] if os.path.exists(p) else []
NAMES = {c['id']: {a: (b, x) for a, b, x in (ln.split('|') for ln in lines(f'data/names/{c["id"]}.txt'))} for c in TAX}
GROUPS = {a: (b, x) for a, b, x in (ln.split('|') for ln in lines('data/names/groups.txt'))}
SUBS = {}
for c in TAX:
    SUBS[c['id']] = {}
    for ln in lines(f'data/subspecies/{c["id"]}.txt'):
        sp, tri, nm, st, note, src = ln.split('|'); assert tri.startswith(sp + ' '), ln; SUBS[c['id']].setdefault(sp, []).append([tri, nm, st, note, src])
SUBUSED = set()
def add_subs(cat, root):
    """Hangs the subspecies of data/subspecies/<category>.txt on their species, as node['b']."""
    for t in tips(root):
        if t['i'] in SUBS[cat] and t.get('r') != 'subspecies': t['b'] = SUBS[cat][t['i']]; SUBUSED.add((cat, t['i']))
def one_of(w):
    """Jumping spiders -> Jumping spider."""
    w = re.sub(r' *\(.*?\)', '', w); irr = {'mice': 'mouse', 'wolves': 'wolf', 'cowries': 'cowrie', 'geese': 'goose', 'lice': 'louse', 'krill': 'krill', 'species': 'species'}; a, _, z = w.rpartition(' '); k = z.lower()
    if k in irr: z = irr[k].capitalize() if not a else irr[k]
    elif re.search(r'(ss|x|ch|sh|pus)es$', z): z = z[:-2]
    elif z.endswith('ies'): z = z[:-3] + 'y'
    elif z.endswith('s') and not z.endswith('ss'): z = z[:-1]
    return (a + ' ' + z).strip()
def many(w): return ' '.join(w.split(' ')[:-1] + [plural(w.split(' ')[-1])])
def low(w): return w if re.match(r"(African|Indo|[A-Z]{2})", w) else w[0].lower() + w[1:]
def describe(cat, root):
    """Common words for what has no common name. A branch known only by its scientific name is called after its group (Entypesid
    spiders, Evarcha jumping spiders). A species gets node['gp'], one of its group (Jumping spider), which the tree shows in grey."""
    def walk(n, one, base=''):
        """one: what a member is called; base: the same without the family's own word, for genus labels."""
        if 's' in n:
            if not n['n'] and one: n['gp'] = one
            return
        pl, sg = GROUPS.get(n['n'], ('', ''))
        if pl: n['c'] = pl
        if sg: one = sg
        elif n['c'] != n['n']:
            if n['r'] == 'genus' and base == 'butterfly': one = one_of(n['c']) + ' butterfly'; n['c'] = many(one)
            elif n['r'] == 'genus' and n['c'] in BROAD: n['c'] = f'{n["n"]} {low(n["c"])}'
            elif not re.search(r' and |, | or |/|All other', n['c']): one = one_of(n['c'])
        elif one and n['r'] == 'genus': n['c'] = f'{n["n"]} {low(many(one if base == "butterfly" else base or one))}'
        elif one and n['r'] == 'family' and n['n'].endswith('idae'):
            b = one; one = f'{n["n"][:-2]} {low(one)}'; n['c'] = many(one)
            for k in n['k']: walk(k, one, b)
            return
        if re.search(r'butterfly$', one): base = 'butterfly'
        for k in n['k']: walk(k, one, base if base == 'butterfly' else '')
    walk(root, '')
BROAD = set('Snakes Frogs Toads Lizards Bats Whales Dolphins Antelopes Crabs Geckos Skinks Spiders Shrimps Prawns Birds Corals Squids Snails Hawks'.split())
def label(t): return t['n'] or t.get('gp') or t['i']

# ------------------------------------------------------------------ trees (data/tree/<category>.txt)
RANKS = 'domain kingdom phylum subphylum class subclass infraclass magnorder superorder order suborder infraorder parvorder superfamily family subfamily tribe genus species subspecies'.split()
LOOSE = ('clade', 'group', 'informal group', 'unsettled')
def ranked(n, i='em'):
    """'order Rodentia': the rank, then the scientific name."""
    nm = n['i'] if 's' in n else n['n']
    return (f'{n["r"]} ' if n.get('r') in RANKS or n.get('r') == 'clade' else '') + f'<{i}>{E(nm)}</{i}>'
def read_tree(cat):
    """One node per line, one space of indent per level: `Scientific name|plain name|rank`; a tip is
    `@slug|scientific name`, with `|rank` only when it stands for a group rather than one species
    (`@?slug` marks a placement that still has to be confirmed). Ranks must nest: a family inside an order, and so on."""
    bysl = {x['slug']: x for x in flat if x['_cat']['id'] == cat}; stack = []; root = None; seen = set()
    for ln in open(f'data/tree/{cat}.txt', encoding='utf-8'):
        if not ln.strip(): continue
        d = len(ln) - len(ln.lstrip(' ')); a, b, rk = (ln.strip().split('|') + [''])[:3]
        if a[0] == '@':
            u = a[1] == '?'; sl = a[2:] if u else a[1:]; sp = bysl[sl]; assert sl not in seen, f'{cat}: {sl} twice in tree'; seen.add(sl)
            node = {'s': sl, 'n': sp['name'], 'i': b}
            if sp['_art']: node['p'] = 1
            if rk: node['r'] = rk; node['i'] = re.sub(r' sp\.$', '', b)
            sp['_line'] = [x for _, x in stack[:d]]; sp['_sci'] = b; sp['_unsure'] = u
        else:
            assert rk in RANKS or rk in LOOSE, f'{cat}: {a} needs a rank'
            node = {'n': a, 'c': b, 'r': rk, 'k': []}
        del stack[d:]
        above = [x['r'] for _, x in stack if x['r'] in RANKS]
        if rk in RANKS and above: assert RANKS.index(rk) > RANKS.index(above[-1]) or ('s' in node and rk == above[-1]), f'{cat}: {rk} {a} inside {above[-1]}'
        if stack: stack[-1][1]['k'].append(node)
        else: root = node
        if a[0] != '@': stack.append((d, node))
    assert seen == set(bysl), f'{cat}: missing from tree {set(bysl) - seen}'
    return root
def tips(n): return [n] if 's' in n else [t for k in n['k'] for t in tips(k)]
TREES = {c['id']: read_tree(c['id']) for c in TAX}
for c in TAX: add_subs(c['id'], TREES[c['id']])
# plants: the corrected spelling of the tree, not the one on the list as supplied
for sp in flat:
    if sp['_cat']['id'] == 'plants' and sp.get('sci') and not sp['_unsure']: sp['sci'] = sp['_sci']

# ------------------------------------------------------------------ the rest of South Africa's animals (data/south-africa/<category>.txt)
STATUS = {'LC': 'Least Concern', 'NT': 'Near Threatened', 'VU': 'Vulnerable', 'EN': 'Endangered', 'CR': 'Critically Endangered', 'CR (PE)': 'Critically Endangered, possibly extinct',
          'EX': 'Extinct', 'RE': 'Regionally Extinct', 'DD': 'Data Deficient', 'NE': 'Not Evaluated', 'Rare': 'Rare', 'Critically Rare': 'Critically Rare'}
def taxslug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
def plural(w): return w[:-5] + 'mice' if w.endswith('mouse') else w[:-3] + 'men' if w.endswith('man') else w + 's' if w.endswith('branch') else w if re.search(r'(fish|sheep|grouse|[^s]s)$|^(bass|kob)$', w) else w[:-1] + 'ies' if re.search(r'[^aeiou]y$', w) else w + 'es' if re.search(r'(s|x|ch|sh)$', w) else w + 's'
def shared(names):
    """The ending that all these names have in common, as a plural: Grant's Golden Mole and Cape Golden Mole give Golden moles."""
    w = [re.sub(r' *\(.*?\)', '', n).lower().split() for n in names]; out = []
    if not all(w): return ''
    while min(map(len, w)) > len(out) and len({x[-1 - len(out)] for x in w}) == 1: out.insert(0, w[0][-1 - len(out)])
    return (' '.join(out[:-1] + [plural(out[-1])])).capitalize() if out else ''
NAMED = set()
def full_tree(cat):
    """The list's own tree with every other species of the national lists added. Lines in data/south-africa/<category>.txt:
      `+ Name|plain name|rank|parent`                                        a branch the list's tree does not have
      `@slug|name in the national list|status|year|flags|source|other name|subspecies`   facts for an entry already on the list
      `Scientific name|common name|parent|status|year|flags|source|other name|subspecies`  one more species
    flags: e endemic, v vagrant, i introduced, x extinct. source: S SANBI, F FishBase, L SeaLifeBase.
    Species that share a genus are then put on a genus branch."""
    p = f'data/south-africa/{cat}.txt'
    if not os.path.exists(p): return None
    root = json.loads(json.dumps(TREES[cat])); by = {}; tip = {}; slugs = {x['slug']: x for x in flat if x['_cat']['id'] == cat}
    def index(n):
        if 's' in n: tip[n['s']] = n
        else:
            assert n['n'] not in by or n['r'] == 'unsettled', f'{cat}: two branches called {n["n"]}'; by[n['n']] = n
            for k in n['k']: index(k)
    index(root)
    def facts(n, st, yr, fl, src, also, sub):
        for k, v in (('t', st), ('y', yr), ('f', fl), ('a', src), ('o', also), ('u', sub)):
            if v: n[k] = v
        assert not st or st in STATUS, st
    for ln in open(p, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln: continue
        if ln[0] == '+':
            n, c, r, up = ln[2:].split('|'); assert r in RANKS or r in LOOSE, ln
            assert n not in by, f'{cat}: branch {n} given twice'; by[n] = {'n': n, 'c': c, 'r': r, 'k': []}; by[up]['k'].append(by[n])
        elif ln[0] == '@':
            f = ln[1:].split('|'); facts(tip[f[0]], *f[2:]); slugs[f[0]]['_sa'] = tip[f[0]]
        else:
            f = ln.split('|'); sl = taxslug(f[0]); assert sl not in tip, f'{cat}: {sl} twice'
            nm, by_ = (f[1], '') if f[1] else NAMES[cat].get(f[0], ('', '')); NAMED.add((cat, f[0]))
            tip[sl] = n = {'s': sl, 'n': nm, 'i': f[0], 'z': 1, **({'m': by_} if by_ else {})}; facts(n, *f[3:]); by[f[2]]['k'].append(n)
            if os.path.exists(f'content/{cat}/{sl}.html'): n['p'] = 1
    def tidy(n, above):
        """Genus branches, no empty branches, added species in alphabetical order, ranks that nest."""
        if n['r'] in RANKS:
            assert not above or RANKS.index(n['r']) > RANKS.index(above), f'{cat}: {n["r"]} {n["n"]} inside {above}'; above = n['r']
        if any(k.get('z') for k in n['k']) and n['r'] != 'genus':
            gen = {}; rest = []
            for k in n['k']:
                g = k['i'].split(' ')[0] if 's' in k and k.get('r', 'genus') == 'genus' else ''
                if g and re.fullmatch(r'[A-Z][a-z]+', g) and k['i'] != 'To be confirmed': gen.setdefault(g, []).append(k)
                else: rest.append(k)
            new = []
            for g in sorted(gen):
                v = sorted(gen[g], key=lambda k: ('r' not in k, k['i']))
                if len(v) == 1: new += v; continue
                nn = [k['n'] for k in v if 'r' not in k and k['n']]; head = (shared(nn) if nn and (len(nn) > 1 or len(nn) == len(v)) else '') or g
                assert g not in by, f'{cat}: genus {g} in two places'; by[g] = {'n': g, 'c': head, 'r': 'genus', 'k': v}; new.append(by[g])
            n['k'] = rest + new
        for k in n['k']:
            if 's' not in k: tidy(k, above)
        n['k'] = [k for k in n['k'] if 's' in k or k['k']]
    tidy(root, ''); add_subs(cat, root); describe(cat, root)
    return root
FULL = {c['id']: full_tree(c['id']) for c in TAX}
for c in TAX:
    assert {(c['id'], x) for x in NAMES[c['id']]} <= NAMED, f'data/names/{c["id"]}.txt names species that are not on the tree: {[x for x in NAMES[c["id"]] if (c["id"], x) not in NAMED][:5]}'
    assert {(c['id'], x) for x in SUBS[c['id']]} <= SUBUSED, f'data/subspecies/{c["id"]}.txt: no such species on the tree: {[x for x in SUBS[c["id"]] if (c["id"], x) not in SUBUSED][:5]}'
# species that are not on the Sabi Sand list but do have an article
EXTRA = []
def path_to(n, sl, up=()):
    if 's' in n: return list(up) if n['s'] == sl else None
    return next((r for k in n['k'] for r in [path_to(k, sl, (*up, n))] if r is not None), None)
for c in TAX:
    c['sa'] = len({t['i'].split(' (listed')[0] for t in tips(FULL[c['id']]) if t.get('r', 'subspecies') == 'subspecies' and re.match(r'[A-Z][a-z]+ [a-z]', t['i']) and not re.match('To be|Name on|Probably|Oncorhynchus or', t['i'])}) if FULL[c['id']] else 0
    for t in tips(FULL[c['id']]) if FULL[c['id']] else []:
        if t.get('z') and t.get('p'):
            sp = {'slug': t['s'], 'name': t['n'] or t['i'], 'sci': t['i'], '_cat': c, '_sub': {'id': 'tree-h', 'name': 'Elsewhere in South Africa'}, '_art': read_article(c['id'], t['s']), '_sci': t['i'], '_unsure': False, '_sa': t, '_line': path_to(FULL[c['id']], t['s']), '_x': 1}
            EXTRA.append(sp); c['done'] += 1
sx0 = [t for c in TAX if FULL[c['id']] for t in tips(FULL[c['id']]) if t.get('z')]
DONE += len(EXTRA); SATOTAL = sum(c['sa'] for c in TAX)
def tree_list(n):
    if 's' in n: return f'<li><a href="{n["s"]}.html">{E(n["n"])}</a>' + (f' {ranked(n)}' if n['i'] else '') + '</li>'
    return f'<li>{E(n["c"])} {"" if n["r"] in LOOSE[1:] else ranked(n)}<ul>' + ''.join(tree_list(k) for k in n['k']) + '</ul></li>'

def lineage(sp):
    """'On the tree' strip on a species page, with its nearest relatives on the list."""
    path = sp['_line']; cid = sp['_cat']['id']
    chain = [n for i, n in enumerate(path) if i == 0 or len(tips(n)) != len(tips(path[i-1])) or n['r'] in ('order', 'family')]
    near = next((n for n in reversed(path) if len(tips(n)) > 1), None)
    kin = [t for t in tips(near) if t['s'] != sp['slug']][:6] if near else []
    more = len(tips(near)) - 1 - len(kin) if near else 0
    h = f'<div class="lineage"><strong>{"By cause" if cid == "diseases" else "On the tree"}</strong> ' + ' &rsaquo; '.join(E(n['c'].split(' (')[0]) + ('' if n['r'] in LOOSE[1:] else f' <span class="rk">({ranked(n)})</span>') for n in chain) + f' &rsaquo; <b>{E(sp["name"])}</b>. <a href="index.html?focus={sp["slug"]}">See it on the tree</a>'
    if kin: h += f'<br><span class="small">Nearest on the list: ' + ', '.join(f'<a href="{t["s"]}.html">{E(t["n"])}</a>' for t in kin) + (f' and {more} more' if more > 0 else '') + '.</span>'
    sa = sp.get('_sa')
    if sa and (sa.get('t') or sa.get('u')): h += f'<br><span class="small">Red List status in SANBI&rsquo;s 2025 list: <b>{STATUS[sa["t"]] if sa.get("t") else "given by subspecies (" + E(sa["u"]) + ")"}</b>{" (assessed " + sa["y"] + ")" if sa.get("y") else ""}{", found only in South Africa" if "e" in sa.get("f", "") else ""}{", a vagrant here" if "v" in sa.get("f", "") else ""}.</span>'
    if sp['_unsure']: h += '<br><span class="small">Its place on the tree still has to be confirmed.</span>'
    return h + '</div>'

SUBSRC = {'K': 'Klopper et al. (2020), a review of the aloes of KwaZulu-Natal, PhytoKeys 142', 'S': 'SANBI, National Biodiversity Assessment 2025 species list', 'V': 'AviList 2025 (the range is for the whole subspecies)', 'A': 'African Snakebite Institute checklist, 2025', 'E': 'Endangered Wildlife Trust, Mammal Red List 2025', 'Y': 'the form named on the Sabi Sand list', 'T': 'Tölken (1979), a re-evaluation of the Cotyledon orbiculata complex, Bothalia 12', 'B': 'SANBI Biodiversity Advisor species pages', 'L': 'Liengme (1981), plants used by the Tsonga people of Gazankulu, Bothalia 13 (specimens from near Giyani and Malamulele)'}
def subs_html(sp):
    """The subspecies known from South Africa, on the page of a species."""
    b = next((t['b'] for t in tips(FULL[sp['_cat']['id']] or TREES[sp['_cat']['id']]) if t['s'] == sp['slug'] and t.get('b')), None)
    if not b: return ''
    kind = 'variety' if all(' var. ' in x[0] for x in b) else 'subspecies'; n = f'{len(b)} {"varieties" if kind == "variety" and len(b) > 1 else kind}'
    li = ''.join(f'<li><b>{E(x[1] or sp["name"] + " (" + x[0].split(" ")[-1] + ")")}</b> <em>{E(x[0])}</em>{" &middot; " + STATUS[x[2]] if x[2] else ""}{"<br><span class=small>" + E(x[3]) + "</span>" if x[3] else ""}</li>' for x in b)
    return f'<details class="subsp" id="subspecies"{" open" if len(b) < 4 else ""}><summary>{n} recorded in South Africa</summary><ul>{li}</ul><p class="small">Source: {E("; ".join(SUBSRC[k] for k in dict.fromkeys("".join(x[4] for x in b))))}. There may be others.</p></details>'

# ------------------------------------------------------------------ article sections, each with a question and a query button
def slugify(t): return re.sub(r'[^a-z0-9]+', '-', re.sub(r'<[^>]+>|&[a-z]+;', ' ', t).lower()).strip('-')[:48]
def tools(sp, sid, title):
    ab = E(f'{sp["_cat"]["name"].split(":")[0]} › {sp["name"]} › {title}'); rf = E(f'{sp["_cat"]["id"]}/{sp["slug"]}#{sid}')
    return (f'<span class="sec-tools"><button type="button" class="sec-btn" data-ask="" data-about="{ab}" data-ref="{rf}" title="Ask a follow-up question about this section" aria-label="Ask a follow-up question about: {E(title)}">?</button>'
            f'<button type="button" class="sec-btn fix" data-ask="" data-mode="correction" data-about="{ab}" data-ref="{rf}" title="Query something here that looks wrong" aria-label="Query something in: {E(title)}">Query</button></span>')
def plain(t): return html.unescape(re.sub(r'<[^>]+>', '', t)).strip()
OUTCOME = {'confirmed': 'Article was wrong: corrected', 'partly': 'Partly right: clarified', 'not-supported': 'Checked: article stands', 'open': 'Checked: still uncertain'}
def followups(sp, sid, depth=2):
    h = ''
    for e in QA:
        r = e.get('ref') or {}
        if r.get('cat') != sp['_cat']['id'] or r.get('slug') != sp['slug'] or r.get('section') != sid: continue
        fix = e.get('kind') == 'correction'
        h += f'<details class="followup{" fix" if fix else ""}" id="{E(e["id"])}" open><summary><span class="k">{OUTCOME.get(e.get("outcome"), "Query checked") if fix else "Follow-up question"}</span> {E(e["question"])} <span class="small">{E(e.get("date", ""))}</span></summary><div>{fix_root(e.get("answer_html", ""), depth)}'
        if e.get('sources'): h += '<p class="small">Sources: ' + '; '.join(f'<a href="{E(x["url"])}">{E(x["title"])}</a>' for x in e['sources']) + '</p>'
        h += '</div></details>'
    return h
def sections(sp, body):
    """Wraps every <h2> part of an article in a section with its own buttons, and appends answered questions to it."""
    parts = re.split(r'(?=<h2[ >])', body); out = []; ids = {'name'}
    head = parts[0]
    m = re.search(r'<h3>(How it got its name)</h3>', head)
    if m:
        head = head.replace(m.group(0), f'<div class="sec-head"><h3 id="name">{m.group(1)}</h3>{tools(sp, "name", m.group(1))}</div>')
        fu = followups(sp, 'name'); i = head.rindex('</div>'); head = head[:i] + fu + head[i:]
    out.append(head)
    for p in parts[1:]:
        m = re.match(r'<h2(?: id="([^"]+)")?[^>]*>(.*?)</h2>', p, re.S); t = plain(m.group(2)); sid = m.group(1) or slugify(t)
        assert sid not in ids, f'{sp["slug"]}: two sections called {sid}'; ids.add(sid)
        tl = '' if t == 'References' else tools(sp, sid, t)
        out.append(f'<section class="sec"><div class="sec-head"><h2 id="{sid}">{m.group(2)}</h2>{tl}</div>{p[m.end():]}{followups(sp, sid)}</section>')
    for e in QA:
        r = e.get('ref') or {}
        if r.get('slug') == sp['slug'] and r.get('cat') == sp['_cat']['id']: assert r.get('section') in ids, f'{e["id"]}: no section {r.get("section")} in {sp["slug"]}'
    return ''.join(out)

# ------------------------------------------------------------------ research button
def research(about, ref, label, sci=''):
    """Asks for the full article. No dialog: specific questions belong to the Ask buttons."""
    return f'<button type="button" class="btn primary research" data-research="" data-about="{E(about)}" data-ref="{E(ref)}" data-sci="{E(sci)}">{E(label)}</button>'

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
    return f'<div class="crumbs"><a href="{r}index.html">Home</a> &rsaquo; <a href="{r}species/{c["id"]}/index.html">{E(c["name"].split(":")[0])}</a> &rsaquo; <a href="{r}species/{c["id"]}/index.html#{s["id"]}">{E(s["name"])}</a></div>'

catflat = {}
for c in TAX:
    catflat[c['id']] = [sp for s in c['subcats'] for sp in s['species']]

def pager(sp):
    if sp.get('_x'): return ''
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
    sci = (art['meta'].get('sci') if art else '') or sp.get('sci')
    if sci: body += f'<p class="sci">{E(sci)}</p>'
    ab = f'{c["name"].split(":")[0]} › {sp["name"]}'; rf = f'{c["id"]}/{sp["slug"]}'; sci = sci or ('' if sp['_unsure'] or c['id'] == 'diseases' else sp['_sci'])
    body += tags_html(sp)
    if art:
        m = art['meta']
        body += '<div class="meta-row"><span class="status done">Article published</span>'
        if m.get('updated'): body += f'<span>Updated {E(m["updated"])}</span>'
        if m.get('read'): body += f'<span>{int(m["read"])} min read</span>'
        body += '</div>'
        if m.get('summary'): body += f'<p class="lede">{E(m["summary"])}</p>'
        body += lineage(sp) + subs_html(sp)
        body += '<p class="research-row">' + research(ab, rf, 'Research this ' + ('topic' if c['id'] == 'diseases' else 'species') + ' again', sci) + ' <span class="small">Asks for the whole article to be researched again and brought up to date. For one specific question, use a <b>?</b> button.</span></p>'
        body += '<p class="small tools-note">Every section has two buttons. <b>?</b> asks a follow-up question, and the answer is added to that section. <b>Query</b> reports something that looks wrong, so it can be checked.</p>'
        body += '<div class="article">' + sections(sp, fix_root(art['body'], 2)) + '</div>'
    else:
        body += '<p><span class="status todo">Article not written yet</span></p>'
        body += '<div class="research-box"><p><strong>Want this one next?</strong> Claude researches a full article covering every section below. There is nothing to fill in.<span class="if-not"> Press the button, then <b>Create</b> on GitHub.</span></p>' + research(ab, rf, 'Research this ' + ('topic' if c['id'] == 'diseases' else 'species'), sci) + '</div>' + lineage(sp) + subs_html(sp)
        facts = {}
        if sp.get('listed_as'): facts['As written in your list'] = sp['listed_as']
        facts['Group'] = f'{c["name"].split(":")[0]} › {s["name"]}'
        for k, v in sp.get('facts', {}).items(): facts[k] = v
        body += '<div class="card"><h2 style="margin-top:0;border:0">From your species list</h2><dl class="facts">' + ''.join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in facts.items()) + '</dl>'
        if sp.get('note'): body += f'<p class="small" style="margin-bottom:0">Note: {E(sp["note"])}</p>'
        body += '</div>'
        body += '<h2>What this article will cover</h2><ol class="outline">' + ''.join(f'<li>{E(x)} <button type="button" class="sec-btn" data-ask="" data-about="{E(c["name"].split(":")[0] + " › " + sp["name"] + " › " + x)}" data-ref="{c["id"]}/{sp["slug"]}#{slugify(x)}" title="Ask a question for this section" aria-label="Ask a question about: {E(x)}">?</button></li>' for x in OUTLINE[c['id']] if x != 'Diagrams and references') + '</ol>'
        rs = 'topic' if c['id'] == 'diseases' else 'species'
        body += f'<div class="notice"><strong>This article has not been written yet.</strong> Each article is researched from peer-reviewed papers and official sources, with diagrams, and added one at a time. Press <b>Research this {rs}</b> to ask for it, or use a <b>?</b> button to ask a specific question.</div>'
    body += f'<h2>Questions about this {"topic" if c["id"]=="diseases" else "species"}</h2><div data-qa="{sp["slug"]}" data-label="{E(sp["name"])}" data-about="{E(c["name"].split(":")[0])} › {E(sp["name"])}"></div>'
    body += pager(sp)
    desc = (art['meta'].get('summary') if art else '') or f'{sp["name"]}: {c["name"].split(":")[0].lower()} of the Greater Kruger and Sabi Sand. Article not written yet.'
    write(f'species/{c["id"]}/{sp["slug"]}.html', shell(f'{sp["name"]} | {SITE["title"]}', 2, body, desc, about=f'{c["name"].split(":")[0]} › {sp["name"]}'))

for sp in flat + EXTRA: species_page(sp)

# ------------------------------------------------------------------ category pages
def A(u, t): return f'<a href="{u}">{t}</a>'
L_ASI = A('https://www.africansnakebiteinstitute.com/', 'African Snakebite Institute')
L_INAT = A('https://www.inaturalist.org/', 'iNaturalist')
L_ATS = A('https://www.npmjs.com/package/all-the-species', 'GBIF and UniProt name lists')
SIMPLE = ' The tree shows who is related to whom, not when they split. Single-branch steps are folded together. Scientific names are checked again when each article is written.'
SA_NOTE = ' <strong>South African species</strong> were added from '
L_SANBI = A('https://github.com/SANBI-NBA/nba-website', 'SANBI&rsquo;s National Biodiversity Assessment 2025 species list')
L_AVI = A('https://www.avilist.org/', 'AviList 2025')
L_FB = A('https://www.fishbase.se/', 'FishBase')
L_SLB = A('https://www.sealifebase.ca/', 'SeaLifeBase')
RANK_NOTE = '<p class="small"><strong>The ranks, from wide to narrow:</strong> class, order, family, genus, species. Each can be split further, for example suborder, superfamily, subfamily and tribe. A <strong>clade</strong> is an ancestor and all its descendants; here the word marks a natural branch that has no formal rank. Experts do not always give a branch the same rank, so another book may differ.</p>'
TREE_NOTES = {
 'mammals': 'Main branches follow ' + A('https://pmc.ncbi.nlm.nih.gov/articles/PMC6892540', 'Upham et al. (2019)') + '. Names and families were checked against the ' + A('https://www.mammaldiversity.org/', 'Mammal Diversity Database') + '.' + SIMPLE,
 'birds': 'Main branches follow the genome tree of ' + A('https://pmc.ncbi.nlm.nih.gov/articles/PMC11111414/', 'Stiller et al. (2024)') + ', whose authors say some deep branches remain hard to resolve. The order of families among songbirds is simplified.' + SIMPLE,
 'reptiles': 'Lizard and snake branches follow ' + A('https://pmc.ncbi.nlm.nih.gov/articles/PMC5627172', 'Streicher and Wiens (2017)') + ', who place snakes beside agamas, chameleons and monitors. Birds belong beside crocodiles but have their own page.' + SIMPLE,
 'amphibians': 'Families follow ' + A('https://amphibiansoftheworld.amnh.org/', 'Amphibian Species of the World') + '. Branches above the family level are simplified and still need a reference.' + SIMPLE,
 'fish': 'A simplified tree. Orders and families follow FishBase. The larger groups follow ' + A('https://pmc.ncbi.nlm.nih.gov/articles/PMC5501477', 'Betancur-R et al. (2017)') + ' where they could be checked; only part of that paper was read, so some branches still need checking. Land vertebrates belong beside the lungfishes but have their own pages.' + SIMPLE,
 'arthropods': 'Insect orders follow ' + A('https://pubmed.ncbi.nlm.nih.gov/25378627/', 'Misof et al. (2014)') + ' and ' + A('https://pmc.ncbi.nlm.nih.gov/articles/PMC4000048', 'Peters et al. (2014)') + '. The main spider branches (Synspermiata, Araneoidea and the RTA clade) follow ' + A('https://peerj.com/articles/1719', 'Garrison et al. (2016)') + ' and ' + A('https://repository.naturalis.nl/pub/801250', 'Wheeler et al. (2017)') + ', read as abstracts. The scorpion, tick and crustacean branches are simplified and still need references. Many entries are groups, so the tip shows a family.' + SIMPLE,
 'invertebrates': 'A simplified tree of the animal phyla. Classes, orders and families follow SeaLifeBase, with some older order names replaced.' + SIMPLE,
 'plants': 'Orders and families follow ' + A('https://doi.org/10.1111/boj.12385', 'APG IV (2016)') + ', with each genus looked up in the ' + A('https://github.com/traitecoevo/taxonlookup', 'taxonlookup') + ' list. Obvious misspellings on the original list are corrected here.' + SIMPLE,
 'diseases': 'This is not an evolutionary tree. It groups each disease by what causes it: a virus, a prion, a bacterium or a parasite.',
}
SAJ = {k: json.dumps(v, ensure_ascii=False, separators=(',', ':')) for k, v in FULL.items() if v}
SAVER = {k: hashlib.md5(v.encode()).hexdigest()[:8] for k, v in SAJ.items()}
COVER = {
 'mammals': f'The tree holds {{n}} South African mammals, on land and at sea, from {L_SANBI}.',
 'birds': f'The tree holds {{n}} birds recorded in South Africa, including {{v}} vagrants (rare visitors), from {L_SANBI}. Genera follow {L_AVI}.',
 'reptiles': f'The tree holds {{n}} South African reptiles from {L_SANBI}. Common names follow the {L_ASI} checklist of June 2025.',
 'amphibians': f'The tree holds {{n}} South African frogs and toads from {L_SANBI}, with common names from the {L_ASI} checklist of May 2025.',
 'fish': f'The tree holds {{n}} fishes recorded in South Africa. Sharks, rays and indigenous freshwater fishes come from {L_SANBI}; sea fishes and introduced fishes come from {L_FB} (2021 release).',
 'arthropods': f'The tree holds {{n}} species. Spiders, butterflies, dragonflies, freshwater crabs and fairy shrimps come from {L_SANBI}, and {{l}} sea crustaceans and sea spiders from {L_SLB} (2021 release). <strong>It is not complete.</strong> No open national list was found for beetles, flies, bees, wasps, ants, moths, bugs, grasshoppers, scorpions, ticks, mites, millipedes or centipedes, so those branches show only what is on the Sabi Sand list.',
 'invertebrates': f'The tree holds {{n}} South African corals, molluscs, worms, starfishes, sea squirts and other animals without a backbone, mostly from {L_SLB} (2021 release), with reef corals from {L_SANBI}. <strong>It is not complete.</strong> Many sea creatures, and nearly all land snails, earthworms and microscopic animals, are missing.',
}
for c in TAX:
    if c['sa']:
        t = tips(FULL[c['id']]); COVER[c['id']] = COVER[c['id']].format(n=f'{c["sa"]:,}'.replace(',', '&nbsp;'), v=sum('v' in x.get('f', '') for x in t), l=sum(x.get('a') == 'L' for x in t))
os.makedirs('assets/data', exist_ok=True)
for c in TAX:
    pct = round(100 * c['done'] / c['n']) if c['n'] else 0
    b = f'<div class="crumbs"><a href="../../index.html">Home</a> &rsaquo; {E(c["name"])}</div><h1>{E(c["name"])}</h1><p class="lede">{E(c["blurb"])}</p>'
    b += f'<p><span class="status {"done" if c["done"] else "todo"}">{c["done"]} of {c["n"]} articles published</span></p><div class="bar" style="max-width:340px"><i style="width:{pct}%"></i></div>' if c['n'] else f'<p><span class="status todo">{c["done"]} articles published</span></p>'
    dis = c['id'] == 'diseases'; nm0 = c['name'].split(':')[0]
    if c['sa']:
        t = tips(FULL[c['id']]); bare = sum(not x['n'] for x in t); ns = sum(len(x.get('b', [])) for x in t); by_ = {k for _, k in NAMES[c['id']].values()}; sc_ = {y for v in SUBS[c['id']].values() for x in v for y in x[4]}
        x = ''
        if bare: x += f' <strong>Common names:</strong> {bare:,} species have none that could be found, so they carry the name of their group in grey, with the scientific name below.'.replace(f'{bare:,}', f'{bare:,}'.replace(',', '&nbsp;'))
        extra = [y for k, y in (('B', 'SANBI Biodiversity Series 16 (butterflies)'), ('N', L_INAT + ', where names are entered by its community'), ('G', L_ATS)) if k in by_ and c['id'] not in ('reptiles', 'amphibians')]
        if extra: x += ' Some common names come from ' + '; '.join(extra) + '.'
        if ns: x += f' <strong>Subspecies:</strong> {ns} are shown under their species, from {"; ".join(E(SUBSRC[k]) for k in "SVAEKTB" if k in sc_)}. Others certainly exist, because a subspecies was added only where a source places it in South Africa.'
        b += f'<p class="small cover">{COVER[c["id"]]}{x}</p>'
    b += '<p class="small">For a full article, open a page from the tree or the groups and press <b>Research this ' + ('topic' if dis else 'species') + '</b>. For a specific question, press <b>Ask a question</b>.</p>'
    if c['id'] == 'plants': b += '<nav class="jump" aria-label="Groups on this page"><span>Go to:</span> ' + ' '.join(f'<a href="#{s["id"]}">{E(s["name"].split(" (")[0])} <i>{len(s["species"])}</i></a>' for s in c['subcats']) + '</nav>'
    b += f'<h2 id="tree-h">{"What causes them" if dis else "Evolutionary tree"}</h2>'
    sa = f' data-sa="../../assets/data/tree-{c["id"]}.json?v={SAVER[c["id"]]}" data-n="{c["n"]}" data-nsa="{c["sa"]}"' if c['sa'] else ''
    b += f'<div id="tree" class="tree"{"" if dis else " data-ranks='1'"}{sa}{" data-sub='1'" if SUBS[c["id"]] else ""}></div><script type="application/json" id="tree-data">{json.dumps(TREES[c["id"]] if c["n"] else None, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>'
    b += f'<details class="tree-list"><summary>About this tree, and a plain list</summary><p class="small">{TREE_NOTES[c["id"]]}</p>{"" if dis else RANK_NOTE}{'<ul>' + tree_list(TREES[c["id"]]) + '</ul>' if c["n"] else ''}</details>'
    if c['n']: b += f'<h2 id="groups">Browse the Sabi Sand list by group</h2><p class="small">These groups are reading aids for field use, not a formal classification. A filled dot means the article is published.</p><div class="groups">'
    for s in c['subcats']:
        done = sum(1 for x in s['species'] if x['_art'])
        b += f'<details class="group" id="{s["id"]}"><summary>{E(s["name"])}<span class="count">{f"{done} of " if done else ""}{len(s["species"])}</span></summary><ul class="splist">'
        for sp in s['species']:
            sc = sp.get('sci') or ''
            b += f'<li><a href="{sp["slug"]}.html"><span>{E(sp["name"])}' + (f'<br><span class="small">{E(sc)}</span>' if sc else '') + f'</span><span class="dot{" on" if sp["_art"] else ""}" title="{"article published" if sp["_art"] else "article in preparation"}"></span></a></li>'
        b += '</ul></details>'
    if c['n']: b += '</div>'
    b += f'<h2>Questions about {E(c["name"].split(":")[0].lower())}</h2><div data-qa="" data-qa-cat="{c["id"]}" data-label="{E(c["name"].split(":")[0].lower())}" data-about="{E(c["name"].split(":")[0])}"></div>'
    if c['sa']: write(f'assets/data/tree-{c["id"]}.json', SAJ[c['id']])
    write(f'species/{c["id"]}/index.html', shell(f'{c["name"]} | {SITE["title"]}', 2, b, c['blurb'], about=c['name'].split(':')[0], wide=True, script=f'<script src="../../assets/js/tree.js?v={VER}"></script>'))

# ------------------------------------------------------------------ Q&A pages
def qa_preview(e):
    t = re.sub(r'<[^>]+>', ' ', e.get('answer_html', '')); t = re.sub(r'\s+', ' ', t).strip()
    return t[:220] + ('…' if len(t) > 220 else '')
slug2sp = {sp['slug']: sp for sp in flat + EXTRA}
qa_js = []
for e in QA:
    sps = [slug2sp[s] for s in e.get('species', []) if s in slug2sp]
    cats = sorted(set(e.get('cats', []) + [x['_cat']['id'] for x in sps]))
    labels = [x['name'] for x in sps] + [next(c['name'].split(':')[0] for c in TAX if c['id'] == k) for k in e.get('cats', [])]
    qa_js.append({'id': e['id'], 'q': e['question'], 'species': e.get('species', []), 'cats': cats, 'date': e.get('date', ''), 'preview': qa_preview(e), 'labels': labels})
    b = f'<div class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="index.html">Questions and answers</a></div><h1>{E(e["question"])}</h1>'
    b += '<div class="tags">' + ''.join(f'<a class="tag" href="../species/{x["_cat"]["id"]}/{x["slug"]}.html">{E(x["name"])}</a>' for x in sps) + f'<span class="tag">{E(e.get("date",""))}</span></div>'
    r = e.get('ref') or {}
    if e.get('kind') == 'correction': b += f'<p><span class="status done">{OUTCOME.get(e.get("outcome"), "Query checked")}</span></p>'
    if r.get('section'): b += f'<p class="small">This belongs to a section of <a href="../species/{r["cat"]}/{r["slug"]}.html#{r["section"]}">{E(slug2sp[r["slug"]]["name"])}</a>.</p>'
    b += '<div class="article">' + fix_root(e.get('answer_html', ''), 1) + '</div>'
    if e.get('sources'):
        b += '<h2>Sources</h2><ol class="refs">' + ''.join(f'<li><a href="{E(s["url"])}">{E(s["title"])}</a></li>' for s in e['sources']) + '</ol>'
    write(f'qa/{e["id"]}.html', shell(f'{e["question"]} | {SITE["title"]}', 1, b, qa_preview(e)))

b = '<h1>Questions and answers</h1><p class="lede">Questions from readers, researched and answered in the same way as the articles. Each answer is attached to the species or group it belongs to.</p>'
b += '<p><button class="btn primary" data-ask="" type="button">Ask a question</button></p>'
b += '<div class="filters"><select id="qa-cat" aria-label="Filter by category"></select><input id="qa-text" type="search" placeholder="Filter questions…" aria-label="Filter questions"></div><div id="qa-list"></div>'
write('qa/index.html', shell(f'Questions and answers | {SITE["title"]}', 1, b, 'Researched answers to reader questions.'))

# ------------------------------------------------------------------ astronomy
b = '''<h1>Astronomy from the Lowveld</h1>
<p class="lede">The stars, planets and Moon as seen from the Greater Kruger, with the local names and beliefs that go with them.</p>
<div class="notice"><strong>No astronomy articles yet.</strong> Use the button below to ask for a subject, such as a constellation or a planet.</div>
<p><button class="btn primary" data-ask="" data-about="Astronomy" type="button">Ask about astronomy</button></p>
<h2>What this section will cover</h2>
<ul>
<li>What can be seen from the area and when, with times worked out for Skukuza and the method stated.</li>
<li>The planets, Moon phases, moonrise and moonset, and dark-sky windows.</li>
<li>Constellations, stars and deep-sky objects, one subject at a time, with sky maps.</li>
<li>Tsonga names and beliefs, with the source for each and a note where a name is uncertain.</li>
</ul>
<h2>Questions about astronomy</h2><div data-qa="" data-qa-cat="sky" data-label="astronomy" data-about="Astronomy"></div>'''
write('astronomy/index.html', shell(f'Astronomy | {SITE["title"]}', 1, b, 'The stars, planets and Moon from the Lowveld.', about='Astronomy'))
# the old address of this section
write('sky/index.html', '<!doctype html><html lang="en-ZA"><head><meta charset="utf-8"><title>Astronomy</title><meta name="robots" content="noindex"><link rel="canonical" href="../astronomy/index.html"><meta http-equiv="refresh" content="0;url=../astronomy/index.html"></head><body><p>This page is now called <a href="../astronomy/index.html">Astronomy</a>.</p></body></html>\n')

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
<p>Every section of an article has a <b>?</b> button for a follow-up question, and <em>Ask a question</em> is on every page. A question opens as a GitHub issue in this site&rsquo;s repository. Claude researches it, and the answer is added to the section it came from and to the Q&amp;A.</p>
<h2>Asking for an article</h2>
<p>Every species page has a <b>Research this species</b> button. It always asks for a full article, so there is nothing to fill in. Unless the device is connected, a GitHub page opens, where you press <b>Create</b>. Claude then researches every section of the article and publishes it on that page. Requests are done one at a time. For one specific question, use <b>Ask a question</b> instead.</p>
<h2>For the owner: sending without GitHub</h2>
<p>The owner of this site can <a href="../connect/index.html">connect a device once</a>. After that, requests, questions and queries from that device are sent straight from the page.</p>
<h2>Querying an article</h2>
<p>If something looks wrong, press <b>Query</b> in that section. Claude checks the claim against the sources, goes into more detail, and adds the result to the section. It says whether the article was wrong, partly right, still right, or whether the evidence is unclear. Nothing is removed silently.</p>
<h2>Where the list comes from</h2>
<p>The categories and species follow a field-guide species list for the Sabi Sand area of the Greater Kruger. Spellings follow that list and are checked when each article is researched. Groupings inside a category are reading aids chosen for this site. In the list as supplied, bird number 344 is missing, so 346 birds appear.</p>
<h2>The other South African animals</h2>
<p>The trees also hold {len(sx0):,} animals that are not on that list, so that each Lowveld species can be seen among its relatives. They come from {L_SANBI} (licence CC BY-NC-SA 4.0), {L_FB} and {L_SLB} (2021 releases, CC BY-NC). Bird genera and families follow {L_AVI}, and mammal names follow the {A("https://www.mammaldiversity.org/", "Mammal Diversity Database")}. These records were taken over as they stand and have not been checked one by one.</p>
<p><strong>Common names</strong> missing from those lists were added from the {L_ASI} checklists of 2025 (reptiles and frogs), SANBI Biodiversity Series 16 (butterflies), {L_INAT} (mostly spiders and butterflies; its community enters the names) and {L_ATS} (CC BY 4.0). A species without any is shown under the name of its group, in grey. <strong>Subspecies</strong> come from the SANBI list, AviList 2025, the African Snakebite Institute and the Endangered Wildlife Trust&rsquo;s Mammal Red List.</p>
<p><strong>It is not every animal in the country.</strong> Mammals, birds, reptiles, frogs, sharks, freshwater fishes, butterflies, dragonflies and spiders are close to complete in the source. Most other insects, mites, land snails, worms and many sea creatures are missing, because no open national list of them was found.</p>
<p class="small">{TOTAL:,} entries on the list and {SATOTAL:,} South African animal species on the trees; {DONE} articles published. Built {TODAY}.</p>'''
write('connect/index.html', shell(f'Connect this device | {SITE["title"]}', 1, '''<h1>Connect this device</h1>
<p class="lede">For the owner of this site. Do this once on each phone or computer, and your requests are sent straight from the page, without opening GitHub.</p>
<div id="key-on" class="notice" hidden><p><strong>This device is connected.</strong> The Research, <b>?</b> and Query buttons send straight away.</p><p><button type="button" class="btn ghost" id="key-del">Disconnect this device</button></p></div>
<div id="key-off">
<ol class="steps">
<li><p><strong>Make a key on GitHub.</strong> The button opens the form with the name, the one-year limit and the Issues permission already filled in.</p><p><a class="btn primary" id="key-make" href="https://github.com/settings/personal-access-tokens/new" target="_blank" rel="noopener noreferrer">Make the key on GitHub</a></p></li>
<li><p><strong>Limit it to this site.</strong> Under <em>Repository access</em>, choose <em>Only select repositories</em> and pick <b>kruger-library</b>. Check that <em>Issues</em> says <em>Read and write</em>, then press <em>Generate token</em> and copy the key.</p></li>
<li><p><strong>Paste it here.</strong></p>
<form id="key-form" class="key-form"><label for="key">Key</label><input id="key" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="github_pat_…"><button class="btn primary">Connect</button></form></li>
</ol>
</div>
<p id="key-out" class="key-out" role="status"></p>
<h2>What the key can do</h2>
<ul>
<li>Limited as in step 2, it can read and write requests (issues) in this one repository. It cannot change the site, its files or your other repositories.</li>
<li>It is kept in this browser only and sent only to GitHub. It is never added to the site.</li>
<li>Anyone who can use this browser can send requests in your name, and Claude treats those as approved. Connect only your own devices.</li>
<li>If a device is lost, delete the key on GitHub under <a href="https://github.com/settings/personal-access-tokens" target="_blank" rel="noopener noreferrer">Settings, Developer settings, Fine-grained tokens</a>. It stops working at once.</li>
<li>Never paste the key into a chat, an email or a request.</li>
</ul>''', 'Send requests straight from the site.'))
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
    cards += f'<a class="catcard" href="species/{c["id"]}/index.html"><h3>{E(c["name"].split(":")[0])}</h3><p>{E(c["blurb"])}</p><div class="bar"><i style="width:{pct}%"></i></div><div class="small" style="margin-top:6px">{str(c["done"]) + " of " + str(c["n"]) + " articles published" if c["n"] else str(c["done"]) + " articles published"}{"<br>" + f"{c['sa']:,}".replace(",", "&nbsp;") + " South African species on the tree" if c["sa"] else ""}</div></a>'
cards += '<a class="catcard" href="astronomy/index.html"><h3>Astronomy</h3><p>The stars, planets and Moon from the Lowveld, with Tsonga names and beliefs.</p><div class="small">No articles yet</div></a>'
pub = [sp for sp in flat + EXTRA if sp['_art']]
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
 <div class="card"><h3 style="margin-top:0">Latest research</h3>{('<ul>' + pub_html + '</ul><p class="small">Published articles, newest listed first by category.</p>') if pub else '<p>No articles yet.</p>'}</div>
 <div class="card"><h3 style="margin-top:0">Questions and answers</h3><p>Ask anything about the animals, plants, rocks and sky of the Greater Kruger. Questions are researched properly and the answers are kept here, attached to the right species.</p><p><a class="btn primary" href="qa/index.html">See the Q&amp;A</a></p></div>
 <div class="card"><h3 style="margin-top:0">How the articles are made</h3><p>Technical enough for a guide, clear enough for anyone: sources are named, evidence is graded, and every article explains where the name came from.</p><p><a href="about/index.html">About and method &rarr;</a></p></div>
</div>
<p class="small" style="margin-top:22px">{TOTAL:,} species and topics on the Sabi Sand list, and {SATOTAL:,} South African animal species on the trees; {DONE} article{'' if DONE == 1 else 's'} published so far. New articles are added one section at a time.</p>'''
write('index.html', shell(SITE['title'], 0, b, SITE['tagline']))

# ------------------------------------------------------------------ data files for the browser
cats_js = []
idx = []
for c in TAX:
    subs = []
    for s in c['subcats']:
        subs.append({'id': s['id'], 'name': s['name'], 'n': len(s['species'])})
        for x in s['species']:
            text = ' '.join([x.get('listed_as', ''), ' '.join(x.get('tags', [])), x.get('note', ''), ' '.join(str(v) for v in x.get('facts', {}).values())])
            if x['_art']:
                text += ' ' + x['_art']['meta'].get('summary', '') + ' ' + ' '.join(re.findall(r'<h[23][^>]*>(.*?)</h[23]>', x['_art']['body']))
            idx.append([x['name'], slug_url(c['id'], x['slug']), c['name'].split(':')[0], s['name'], x.get('sci') or (x['_sci'] if c['id'] != 'diseases' and not x['_unsure'] else ''), 1 if x['_art'] else 0, re.sub(r'<[^>]+>', '', text), 'sp'])
    cats_js.append({'id': c['id'], 'name': c['name'], 'blurb': c['blurb'], 'sa': c['sa'], 'n': c['n'], 'done': c['done'], 'subs': subs})
for x in EXTRA:
    idx.append([x['name'], slug_url(x['_cat']['id'], x['slug']), x['_cat']['name'].split(':')[0], 'Elsewhere in South Africa', x['sci'], 1, x['_art']['meta'].get('summary', ''), 'sp'])
for e in qa_js:
    idx.append([e['q'], f'qa/{e["id"]}.html', 'Q&A', '', '', 1, e['preview'], 'qa'])
idx.append(['Astronomy', 'astronomy/index.html', 'Astronomy', '', '', 1, 'night sky planets moon stars constellations Tsonga', 'page'])
# every South African animal that is not on the list, loaded only when someone searches
fam = {}
def walk(n, f, c, out):
    if 's' in n:
        if n.get('z') and not n.get('p'): out.append([n['n'] or n.get('gp', ''), n['i'], c, n['s'], f])
        return
    for k in n['k']: walk(k, n['n'] if n['r'] == 'family' else f, c, out)
sx = []
for i, c in enumerate(TAX):
    if FULL[c['id']]: walk(FULL[c['id']], '', i, sx)
SXJ = json.dumps(sx, ensure_ascii=False, separators=(',', ':')); write('assets/data/sa-index.json', SXJ)

# ------------------------------------------------------------------ one page that shows any species without a page of its own
b = '<div id="record"><noscript><div class="notice">This page needs JavaScript. The species are also named on the trees of the category pages.</div></noscript><p class="small">Loading…</p></div><div hidden id="status-names">' + E(json.dumps({'status': STATUS, 'outline': {k: [x for x in v if x != 'Diagrams and references'] for k, v in OUTLINE.items()}, 'ver': SAVER})) + '</div>'
write('species/record.html', shell(f'Species record | {SITE["title"]}', 1, b, 'A South African species without an article yet.', script=f'<script src="../assets/js/record.js?v={VER}"></script>'))

write('assets/js/data.js', 'window.SITE=' + json.dumps({'title': SITE['title'], 'sa': hashlib.md5(SXJ.encode()).hexdigest()[:8], 'cats': cats_js, 'idx': idx}, ensure_ascii=False, separators=(',', ':')) + ';\n')
write('assets/js/qa-data.js', 'window.QA=' + json.dumps(qa_js, ensure_ascii=False, separators=(',', ':')) + ';\n')

# sitemap-style list for checking
print(f'{SATOTAL} South African animals on the trees, {len(sx)} of them not on the list')
print(f'built {TOTAL} species pages ({DONE} published), {len(QA)} Q&A')
