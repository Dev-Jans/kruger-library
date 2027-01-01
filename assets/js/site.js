/* Greater Kruger Field Library: menu, search, question box, Q&A blocks. No dependencies. */
(function () {
  'use strict';
  var SITE = window.SITE || { cats: [], idx: [] };
  var QA = window.QA || [];
  var CFG = window.SITE_CONFIG || {};
  var ROOT = document.documentElement.getAttribute('data-root') || './';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[\u2019'`]/g, '').replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim(); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { } return null; }
  function here() { return location.pathname.replace(/index\.html$/, ''); }
  function same(href) { var a = document.createElement('a'); a.href = href; return a.pathname.replace(/index\.html$/, '') === here(); }

  /* ---------- theme ---------- */
  var theme = store('gk-theme');
  if (theme === 'light' || theme === 'dark') document.documentElement.setAttribute('data-theme', theme);
  function themeBtn() {
    var b = $('#theme-btn'); if (!b) return;
    function label() { var t = document.documentElement.getAttribute('data-theme'); b.textContent = t === 'dark' ? '\u263E' : (t === 'light' ? '\u2600' : '\u25D0'); b.title = 'Theme: ' + (t || 'automatic') + ' (click to change)'; }
    label();
    b.addEventListener('click', function () {
      var t = document.documentElement.getAttribute('data-theme');
      var n = t === 'light' ? 'dark' : (t === 'dark' ? null : 'light');
      if (n) document.documentElement.setAttribute('data-theme', n); else document.documentElement.removeAttribute('data-theme');
      store('gk-theme', n || 'auto'); label();
    });
  }

  /* ---------- sidebar ---------- */
  function buildSidebar() {
    var host = $('#sidebar'); if (!host) return;
    var h = '<nav aria-label="Site menu">';
    h += '<h2>Explore</h2><ul>';
    [['Home', 'index.html'], ['Digest archive', 'digests/index.html'], ['Night sky', 'sky/index.html'], ['Questions and answers', 'qa/index.html'], ['About and method', 'about/index.html']].forEach(function (p) {
      var href = ROOT + p[1]; h += '<li><a href="' + href + '"' + (same(href) ? ' aria-current="page"' : '') + '>' + p[0] + '</a></li>';
    });
    h += '</ul><h2>Species and topics</h2>';
    h += '<ul>';
    SITE.cats.forEach(function (c) {
      var chref = ROOT + 'species/' + c.id + '/index.html', inside = location.pathname.indexOf('/species/' + c.id + '/') !== -1;
      h += '<li><a class="cat' + (inside ? ' inside' : '') + '" href="' + chref + '"' + (same(chref) ? ' aria-current="page"' : '') + '>' + esc(c.name.split(':')[0]) + '<span class="count" title="' + (c.n ? 'articles published' : 'entries on the tree') + '">' + (c.n ? c.done + '/' + c.n : c.sa) + '</span></a></li>';
    });
    host.innerHTML = h + '</ul></nav>';
  }

  function menuToggle() {
    var b = $('#menu-btn'); if (!b) return;
    function set(o) { document.body.classList.toggle('menu-open', o); b.setAttribute('aria-expanded', o ? 'true' : 'false'); }
    b.addEventListener('click', function () { set(!document.body.classList.contains('menu-open')); });
    var sc = $('.scrim'); if (sc) sc.addEventListener('click', function () { set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
    var sb = $('#sidebar'); if (sb) sb.addEventListener('click', function (e) { if (e.target.closest('a[href]')) set(false); });
  }

  /* ---------- search ---------- */
  function search(q, limit) {
    var terms = norm(q).split(' ').filter(Boolean); if (!terms.length) return [];
    var out = [];
    SITE.idx.forEach(function (it) {
      var name = it._n || (it._n = norm(it[0])), sci = it._s || (it._s = norm(it[4])), grp = it._g || (it._g = norm(it[2] + ' ' + it[3])), txt = it._t || (it._t = norm(it[6]));
      var score = 0;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i], sc = 0;
        if (name.indexOf(t) === 0) sc = 12; else if (name.indexOf(' ' + t) !== -1) sc = 8; else if (name.indexOf(t) !== -1) sc = 6;
        else if (sci.indexOf(t) !== -1) sc = 5; else if (grp.indexOf(t) !== -1) sc = 3; else if (txt.indexOf(t) !== -1) sc = 1;
        if (!sc) return; score += sc;
      }
      if (it[5]) score += 1.5; if (it[7] === 'sa') score -= 1; if (it[7] === 'qa') score += 0.5;
      out.push([score, it]);
    });
    out.sort(function (a, b) { return b[0] - a[0] || (a[1][0] < b[1][0] ? -1 : 1); });
    return out.slice(0, limit || 10).map(function (x) { return x[1]; });
  }
  /* the other South African species: a bigger list, fetched the first time someone searches */
  var saAsked = false;
  function loadSA(done) {
    if (saAsked || !SITE.sa || !window.fetch) return; saAsked = true;
    fetch(ROOT + 'assets/data/sa-index.json?v=' + SITE.sa).then(function (r) { return r.ok ? r.json() : []; }).then(function (l) {
      l.forEach(function (x) { var c = SITE.cats[x[2]]; SITE.idx.push([x[0] || x[1], 'species/record.html?id=' + c.id + '/' + x[3], c.name.split(':')[0], x[4], x[0] ? x[1] : '', 0, '', 'sa']); });
      if (done) done();
    }).catch(function () { });
  }
  function resHTML(list, q) {
    var h = list.map(function (it, i) {
      return '<a role="option" href="' + ROOT + it[1] + '" data-i="' + i + '"><span>' + esc(it[0]) + (it[4] ? ' <em class="small">' + esc(it[4]) + '</em>' : '') + '</span><span class="meta">' + esc(it[7] === 'qa' ? 'Q&A' : it[2]) + (it[5] ? '' : it[7] === 'sa' ? ' \u00b7 elsewhere in SA' : ' \u00b7 no article yet') + '</span></a>';
    }).join('');
    if (!list.length) h = '<div class="none">Nothing matches &ldquo;' + esc(q) + '&rdquo; yet.</div>';
    h += '<a href="#ask" class="ask-row" data-ask="' + esc(q) + '"><span><strong>Ask this as a research question</strong></span><span class="meta">sent to be researched</span></a>';
    return h;
  }
  function searchBox() {
    var inp = $('#q'), box = $('#results'); if (!inp || !box) return;
    var sel = -1;
    function close() { box.classList.remove('open'); sel = -1; }
    function run() {
      var q = inp.value; if (norm(q).length < 2) { close(); return; }
      box.innerHTML = resHTML(search(q, 8), q); box.classList.add('open'); sel = -1;
    }
    inp.addEventListener('input', run);
    inp.addEventListener('focus', function () { loadSA(function () { if (document.activeElement === inp) run(); }); run(); });
    inp.addEventListener('keydown', function (e) {
      var items = $$('a', box);
      if (e.key === 'ArrowDown') { e.preventDefault(); sel = Math.min(items.length - 1, sel + 1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(-1, sel - 1); }
      else if (e.key === 'Enter') {
        e.preventDefault();
        if (sel >= 0 && items[sel]) { items[sel].click(); return; }
        if (norm(inp.value)) location.href = ROOT + 'search/index.html?q=' + encodeURIComponent(inp.value); return;
      } else if (e.key === 'Escape') { close(); inp.blur(); return; } else return;
      items.forEach(function (a, i) { a.setAttribute('aria-selected', i === sel ? 'true' : 'false'); });
    });
    box.addEventListener('click', function (e) {
      var a = e.target.closest('a.ask-row'); if (a) { e.preventDefault(); close(); openAsk('', a.getAttribute('data-ask')); }
    });
    document.addEventListener('click', function (e) { if (!e.target.closest('.searchbox')) close(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === '/' && !/input|textarea|select/i.test(document.activeElement.tagName)) { e.preventDefault(); inp.focus(); }
    });
  }
  function searchPage() {
    var host = $('#search-results'); if (!host) return;
    var q = new URLSearchParams(location.search).get('q') || '';
    var inp = $('#q'); if (inp) inp.value = q;
    function show() { var list = search(q, 200);
    host.innerHTML = '<p class="small">' + (list.length === 200 ? 'First 200' : list.length) + ' result' + (list.length === 1 ? '' : 's') + ' for &ldquo;' + esc(q) + '&rdquo;</p><ul class="splist">' + list.map(function (it) {
      return '<li><a href="' + ROOT + it[1] + '"><span>' + esc(it[0]) + '<br><span class="small">' + (it[4] ? '<em>' + esc(it[4]) + '</em> \u00b7 ' : '') + esc(it[7] === 'qa' ? 'Q&A' : it[2] + (it[3] ? ' \u00b7 ' + it[3] : '')) + '</span></span><span class="dot' + (it[5] ? ' on' : '') + '" title="' + (it[5] ? 'article published' : 'no article yet') + '"></span></a></li>';
    }).join('') + '</ul><p><button class="btn primary" data-ask="' + esc(q) + '">Ask &ldquo;' + esc(q) + '&rdquo; as a research question</button></p>'; }
    show(); loadSA(show);
  }

  /* ---------- ask a question ---------- */
  function repo() {
    if (CFG.repo) return CFG.repo;
    var h = location.hostname; if (!/\.github\.io$/.test(h)) return null;
    var owner = h.split('.')[0], seg = location.pathname.split('/')[1] || '';
    if (!seg || /\.html$/.test(seg) || ['species', 'qa', 'digests', 'sky', 'search', 'about', 'assets'].indexOf(seg) !== -1) return owner + '/' + owner + '.github.io';
    return owner + '/' + seg;
  }
  var mode = 'question', ref = '', sci = '';
  function openAsk(about, text, m, r0, s0) {
    var d = $('#ask-dlg'); if (!d) return; mode = m || 'question'; ref = r0 || ''; sci = s0 || '';
    var fix = mode === 'correction', res = mode === 'research', r = repo();
    d.classList.toggle('fix', fix);
    $('#ask-h').textContent = fix ? 'Query something in this article' : res ? 'Request research' : (ref ? 'Ask a follow-up question' : 'Ask a research question');
    $('#ask-q-l').textContent = fix ? 'What do you think is wrong, and why?' : res ? (ref ? 'Anything you especially want covered? (optional)' : 'What should be researched?') : 'Your question';
    $('#ask-q').placeholder = fix ? 'For example: the 2015 count looks too high, because\u2026' : res ? (ref ? 'For example: how it finds food in the dry season' : 'For example: how scorpions glow under ultraviolet light') : 'For example: why do hippos make their distinct call, and how?';
    $('#ask-q').value = text || ''; $('#ask-src').value = ''; $('#ask-about').value = about || ''; $('#ask-about').readOnly = !!ref;
    $('#ask-copy').textContent = 'Copy text';
    $('#ask-note').innerHTML = r ? (fix ? 'Your query opens as a GitHub issue in <strong>' + esc(r) + '</strong>. Claude then checks the claim against the sources and adds the result, with more detail, to this section.' : res ? 'Your request opens as a GitHub issue in <strong>' + esc(r) + '</strong>. Claude then researches it from published sources and ' + (ref ? 'writes or extends the article on its page.' : 'adds the result to the library.') : 'Your question opens as a GitHub issue in <strong>' + esc(r) + '</strong>. Claude then researches it and adds the answer ' + (ref ? 'to this section and ' : '') + 'to the Q&amp;A.') + ' You need a free GitHub account to press the final button there.' :
      'This site is not connected to a GitHub repository here, so this cannot be sent. Use <em>Copy text</em> instead.';
    $('#ask-send').style.display = r ? '' : 'none';
    if (d.showModal) d.showModal(); else d.setAttribute('open', '');
    setTimeout(function () { $('#ask-q').focus(); }, 30);
  }
  function askSetup() {
    var d = $('#ask-dlg'); if (!d) return;
    var dl = $('#ask-list'); var names = [];
    SITE.cats.forEach(function (c) { names.push(c.name); c.subs.forEach(function (s) { names.push(c.name.split(':')[0] + ' \u203A ' + s.name); }); });
    dl.innerHTML = names.map(function (n) { return '<option value="' + esc(n) + '">'; }).join('');
    document.addEventListener('click', function (e) {
      var b = e.target.closest('[data-ask]'); if (!b || b.classList.contains('ask-row')) return;
      e.preventDefault(); openAsk(b.getAttribute('data-about') || '', b.getAttribute('data-ask') || '', b.getAttribute('data-mode'), b.getAttribute('data-ref'), b.getAttribute('data-sci'));
    });
    $('#ask-cancel').addEventListener('click', function () { d.close ? d.close() : d.removeAttribute('open'); });
    $('#ask-copy').addEventListener('click', function () {
      var t = (mode === 'correction' ? 'Query: ' : mode === 'research' ? 'Research: ' : 'Question: ') + $('#ask-q').value + ($('#ask-src').value ? '\nSource: ' + $('#ask-src').value : '') + '\nAbout: ' + $('#ask-about').value + (ref ? '\nSection: ' + ref : '') + '\nPage: ' + location.href;
      if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { $('#ask-copy').textContent = 'Copied'; }); else { $('#ask-q').select(); }
    });
    $('#ask-send').addEventListener('click', function () {
      var res = mode === 'research', q = $('#ask-q').value.trim(); if (q.length < 8 && !(res && ref)) { $('#ask-q').focus(); return; }
      var r = repo(); if (!r) return;
      var fix = mode === 'correction', ab = $('#ask-about').value, pg = location.href.split('#')[0] + (ref.split('#')[1] ? '#' + ref.split('#')[1] : '');
      var u = 'https://github.com/' + r + '/issues/new?template=' + (fix ? 'correction.yml' : encodeURIComponent(CFG.issueTemplate || 'question.yml')) +
        '&title=' + encodeURIComponent((fix ? 'Query: ' : 'Question: ') + (fix && ab ? ab.split(' \u203A ').slice(1).join(' \u203A ') || ab : q.slice(0, 80))) +
        (fix ? '&claim=' : '&question=') + encodeURIComponent(q.slice(0, 3000)) + (fix ? '&source=' + encodeURIComponent($('#ask-src').value) : '') +
        '&about=' + encodeURIComponent(ab) + '&ref=' + encodeURIComponent(ref) + '&page=' + encodeURIComponent(pg);
      if (res) u = 'https://github.com/' + r + '/issues/new?template=research.yml&title=' + encodeURIComponent('Research: ' + (ref ? ab.split(' \u203A ').pop() + (sci && ab.indexOf(sci) === -1 ? ' (' + sci + ')' : '') : q.slice(0, 80))) +
        '&about=' + encodeURIComponent(ab) + '&focus=' + encodeURIComponent(q.slice(0, 3000)) + '&ref=' + encodeURIComponent(ref) + '&page=' + encodeURIComponent(pg);
      window.open(u, '_blank', 'noopener');
    });
  }

  /* ---------- article helpers ---------- */
  function toc() {
    var a = $('.article'); if (!a) return;
    var hs = $$('h2', a); if (hs.length < 3) return;
    var h = '<details class="toc" open><summary>On this page</summary><ol>';
    hs.forEach(function (x, i) { if (!x.id) x.id = 's' + i + '-' + norm(x.textContent).replace(/ /g, '-').slice(0, 40); h += '<li><a href="#' + x.id + '">' + esc(x.textContent) + '</a></li>'; });
    h += '</ol></details>'; (hs[0].closest('section') || hs[0]).insertAdjacentHTML('beforebegin', h);
  }
  function qaBlocks() {
    $$('[data-qa]').forEach(function (el) {
      var spec = el.getAttribute('data-qa'); var cat = el.getAttribute('data-qa-cat') || ''; var label = el.getAttribute('data-label') || 'this topic';
      var list = QA.filter(function (x) { return (spec && (x.species || []).indexOf(spec) !== -1) || (!spec && cat && (x.cats || []).indexOf(cat) !== -1); });
      var h = list.length ? '<ul class="splist" style="grid-template-columns:1fr">' + list.map(function (x) { return '<li><a href="' + ROOT + 'qa/' + x.id + '.html"><span>' + esc(x.q) + '</span></a></li>'; }).join('') + '</ul>' : '<p class="small">No questions answered about ' + esc(label) + ' yet.</p>';
      h += '<p><button class="btn primary" data-ask="" data-about="' + esc(el.getAttribute('data-about') || label) + '">Ask a question about ' + esc(label) + '</button></p>';
      el.innerHTML = h;
    });
  }
  function qaPage() {
    var host = $('#qa-list'); if (!host) return;
    var sel = $('#qa-cat'), tx = $('#qa-text');
    sel.innerHTML = '<option value="">All categories</option>' + SITE.cats.map(function (c) { return '<option value="' + c.id + '">' + esc(c.name) + '</option>'; }).join('');
    function draw() {
      var c = sel.value, t = norm(tx.value);
      var l = QA.filter(function (x) { return (!c || (x.cats || []).indexOf(c) !== -1) && (!t || norm(x.q + ' ' + (x.preview || '')).indexOf(t) !== -1); });
      host.innerHTML = l.length ? l.map(function (x) {
        return '<article class="qa-item"><h3><a href="' + ROOT + 'qa/' + x.id + '.html">' + esc(x.q) + '</a></h3><p>' + esc(x.preview || '') + '</p><div class="tags">' + (x.labels || []).map(function (n) { return '<span class="tag">' + esc(n) + '</span>'; }).join('') + '<span class="tag">' + esc(x.date || '') + '</span></div></article>';
      }).join('') : '<div class="notice">No answered questions match yet. Ask one with the button above; once it has been researched it appears here and on the page of the species or group it belongs to.</div>';
    }
    sel.addEventListener('change', draw); tx.addEventListener('input', draw); draw();
  }

  function init() {
    themeBtn(); buildSidebar(); menuToggle(); searchBox(); searchPage(); askSetup(); toc(); qaBlocks(); qaPage();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
