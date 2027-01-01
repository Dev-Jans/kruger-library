/* species/record.html?id=<category>/<species>: a page for any South African species without an article. */
(function () {
  'use strict';
  var host = document.getElementById('record'); if (!host) return;
  var SITE = window.SITE || { cats: [] }, X = JSON.parse(document.getElementById('status-names').textContent);
  var m = /^([a-z]+)\/([a-z0-9-]+)$/.exec(new URLSearchParams(location.search).get('id') || ''), cat = m && SITE.cats.filter(function (c) { return c.id === m[1] && c.sa; })[0];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function none(t) { host.innerHTML = '<h1>Species not found</h1><p>' + t + ' Try the search box above, or go to the <a href="../index.html">home page</a>.</p>'; }
  if (!cat) { none('This address does not name a species on the trees.'); return; }
  var SRC = {
    S: '<a href="https://github.com/SANBI-NBA/nba-website">SANBI, National Biodiversity Assessment 2025 species list</a>',
    F: '<a href="https://www.fishbase.se/">FishBase</a> (2021 release), which lists it for South Africa',
    L: '<a href="https://www.sealifebase.ca/">SeaLifeBase</a> (2021 release), which lists it for South Africa'
  };
  function link(t) { return t.z && !t.p ? 'record.html?id=' + cat.id + '/' + t.s : cat.id + '/' + t.s + '.html'; }
  function label(t) { return t.n ? esc(t.n) + ' <em class="small">' + esc(t.i) + '</em>' : '<em>' + esc(t.i) + '</em>'; }
  function rank(n) { return /group|unsettled/.test(n.r) ? '' : n.r; }
  function slugify(t) { return t.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 48); }
  fetch('../assets/data/tree-' + cat.id + '.json?v=' + X.ver[cat.id]).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (root) {
    var path = [], me = (function walk(n) { if (n.s) return n.s === m[2] ? n : null; for (var i = 0; i < n.k.length; i++) { var r = walk(n.k[i]); if (r) { path.unshift(n); return r; } } return null; })(root);
    if (!me) { none('There is no species with this address on the ' + esc(cat.name.split(':')[0].toLowerCase()) + ' tree.'); return; }
    if (!me.z || me.p) { location.replace(cat.id + '/' + me.s + '.html'); return; }
    var cn = cat.name.split(':')[0], title = me.n || me.i, about = cn + ' \u203A ' + title, f = me.f || '', sp = / sp\. nov\./.test(me.i), ref = cat.id + '/' + me.s;
    document.title = title + ' | ' + SITE.title;
    var kin = [], up = path.length; while (up-- > 0 && kin.length < 2) kin = (function tips(n) { return n.s ? [n] : [].concat.apply([], n.k.map(tips)); })(path[up]).filter(function (t) { return t !== me && !t.r; });
    var facts = [['Scientific name', '<em>' + esc(me.i) + '</em>' + (sp ? ' (not yet formally described)' : '')]];
    if (me.o) facts.push(['Name in SANBI\u2019s list', '<em>' + esc(me.o) + '</em>']);
    if (me.t) facts.push(['Red List status', esc(X.status[me.t]) + (me.y ? ' (assessed ' + me.y + ')' : '')]);
    if (me.u) facts.push(['Red List status', 'Given for each subspecies: ' + esc(me.u)]);
    if (!me.t && !me.u && me.a !== 'S') facts.push(['Red List status', 'Not in the list used here']);
    facts.push(['In South Africa', /x/.test(f) ? 'Extinct' : /i/.test(f) ? 'Introduced by people' : /v/.test(f) ? 'Vagrant (a rare visitor)' : /e/.test(f) ? 'Endemic (found naturally nowhere else), according to the source' : 'Recorded']);
    facts.push(['On the Sabi Sand list', 'Not listed (this does not prove it is absent there)']); facts.push(['Source', SRC[me.a] || '']);
    host.innerHTML = '<div class="crumbs"><a href="../index.html">Home</a> \u203A <a href="' + cat.id + '/index.html">' + esc(cn) + '</a> \u203A Elsewhere in South Africa</div><h1>' + (me.n ? esc(me.n) : '<em>' + esc(me.i) + '</em>') + '</h1>' + (me.n ? '<p class="sci">' + esc(me.i) + '</p>' : '') +
      '<p><span class="status todo">Article not written yet</span></p>' +
      '<div class="research-box"><p><strong>Want this one next?</strong> Claude researches a full article covering every section below. There is nothing to fill in.<span class="if-not"> Press the button, then <b>Create</b> on GitHub.</span></p><button type="button" class="btn primary research" data-research="" data-about="' + esc(about) + '" data-ref="' + ref + '" data-sci="' + esc(me.i) + '">Research this species</button></div>' +
      '<div class="lineage"><strong>Its biological groups</strong><table class="ranks">' + path.map(function (n) { return '<tr><th scope="row">' + (rank(n) || '') + '</th><td>' + (rank(n) ? '<em>' + esc(n.n) + '</em>' : '') + '</td><td>' + (n.c === n.n ? '' : esc(n.c)) + '</td></tr>'; }).join('') + '<tr><th scope="row">species</th><td><em>' + esc(me.i) + '</em></td><td>' + esc(me.n) + '</td></tr></table><a href="' + cat.id + '/index.html?focus=' + me.s + '">See it on the tree</a></div>' +
      '<div class="card"><h2 style="margin-top:0;border:0">What the lists say</h2><dl class="facts">' + facts.map(function (x) { return '<dt>' + x[0] + '</dt><dd>' + x[1] + '</dd>'; }).join('') + '</dl><p class="small" style="margin-bottom:0">Statuses change. Check the current one on <a href="https://speciesstatus.sanbi.org/">SANBI\u2019s species status site</a> or the <a href="https://www.iucnredlist.org/">IUCN Red List</a> before you rely on it.</p></div>' +
      (kin.length ? '<h2>Closest relatives on the tree</h2><ul class="splist">' + kin.slice(0, 12).map(function (t) { return '<li><a href="' + link(t) + '"><span>' + label(t) + '</span></a></li>'; }).join('') + '</ul>' + (kin.length > 12 ? '<p class="small">and ' + (kin.length - 12) + ' more on the tree.</p>' : '') : '') +
      '<h2>What the article will cover</h2><ol class="outline">' + X.outline[cat.id].map(function (t) { return '<li>' + esc(t) + ' <button type="button" class="sec-btn" data-ask="" data-about="' + esc(about + ' \u203A ' + t) + '" data-ref="' + ref + '#' + slugify(t) + '" title="Ask a question for this section" aria-label="Ask a question about: ' + esc(t) + '">?</button></li>'; }).join('') + '</ol>';
    document.querySelectorAll('.ask-btn').forEach(function (b) { b.setAttribute('data-about', about); });
  }).catch(function () { host.innerHTML = '<h1>Could not load this species</h1><p>Check the connection and load the page again.</p>'; });
})();
