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
    if (!seg || /\.html$/.test(seg) || ['species', 'qa', 'digests', 'sky', 'search', 'about', 'connect', 'assets'].indexOf(seg) !== -1) return owner + '/' + owner + '.github.io';
    return owner + '/' + seg;
  }
  /* ---------- sending without leaving the site ----------
     The owner can store a GitHub key on his own device (connect/index.html). It may only read and write the issues of this
     one repository, stays in this browser, and is sent only to api.github.com. Without it, requests open on GitHub as before. */
  var KEY = 'gk-github-key';
  function key() { return store(KEY) || ''; }
  function setKey(v) { var ok = true; try { if (v) { localStorage.setItem(KEY, v); ok = localStorage.getItem(KEY) === v; } else localStorage.removeItem(KEY); } catch (e) { ok = false; } mark(); return ok; }
  function mark() { document.documentElement.classList.toggle('linked', !!(key() && repo())); }
  function post(k, data) {
    return fetch('https://api.github.com/repos/' + repo() + '/issues', { method: 'POST', credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer',
      headers: { 'Accept': 'application/vnd.github+json', 'Authorization': 'Bearer ' + k, 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { code: r.status, number: +j.number || 0 }; }); }, function () { return { code: 0 }; });
  }
  function why(c) {
    return c === 401 ? 'GitHub did not accept the key. It may have expired or been deleted.' : c === 403 || c === 404 ? 'The key works, but it may not write issues in this repository.' :
      c === 0 ? 'GitHub could not be reached. Check the connection and try again.' : 'GitHub answered with error ' + c + '.';
  }
  /* same headings as the GitHub forms, so tools/inbox.py reads both alike */
  function send(title, label, parts) {
    return post(key(), { title: title.slice(0, 200), labels: [label], body: parts.filter(function (p) { return p[1]; }).map(function (p) { return '### ' + p[0] + '\n\n' + String(p[1]).replace(/^###/gm, '\\###'); }).join('\n\n') });
  }
  function sentHTML(n) { return 'Sent as request <a href="https://github.com/' + esc(repo()) + '/issues/' + n + '" target="_blank" rel="noopener">number ' + n + '</a>.'; }
  function connectPage() {
    var f = $('#key-form'); if (!f) return;
    var inp = $('#key'), out = $('#key-out'), r = repo();
    function say(t, bad) { out.textContent = t; out.className = 'key-out' + (bad ? ' bad' : ''); }
    function draw() { $('#key-on').hidden = !key(); $('#key-off').hidden = !!key(); }
    draw();
    if (!r) { say('This copy of the site is not connected to a GitHub repository.', true); return; }
    $('#key-make').href = 'https://github.com/settings/personal-access-tokens/new?name=Field+library+requests&description=' + encodeURIComponent('Sends requests from the field library. Issues only, one repository.') + '&target_name=' + encodeURIComponent(r.split('/')[0]) + '&expires_in=366&issues=write';
    f.addEventListener('submit', function (e) {
      e.preventDefault(); var k = inp.value.trim();
      if (!/^github_pat_\w{20,}$/.test(k)) { say(/^gh[a-z]_/.test(k) ? 'This is a classic key, which opens far more than this site needs. Please delete it on GitHub and make a fine-grained one with the button above.' : 'That does not look like the key. It starts with github_pat_', true); return; }
      say('Checking the key\u2026');
      /* a request without a title: GitHub refuses it (422) if the key may write issues, so nothing is created */
      post(k, {}).then(function (x) {
        if (x.code !== 422) { say(why(x.code) + (x.code === 403 || x.code === 404 ? ' Check step 2.' : ''), true); return; }
        inp.value = ''; var ok = setKey(k); draw(); say(ok ? 'Connected. Requests from this device are now sent straight from the site.' : 'The key works, but this browser does not allow the site to keep it. Private browsing does this.', !ok);
      });
    });
    $('#key-del').addEventListener('click', function () { setKey(''); draw(); say('The key was removed from this device. Delete it on GitHub too if you no longer need it.'); });
  }

  var mode = 'question', ref = '';
  function openAsk(about, text, m, r0) {
    var d = $('#ask-dlg'); if (!d) return; mode = m || 'question'; ref = r0 || '';
    var fix = mode === 'correction', r = repo();
    d.classList.toggle('fix', fix);
    $('#ask-h').textContent = fix ? 'Query something in this article' : (ref ? 'Ask a follow-up question' : 'Ask a research question');
    $('#ask-q-l').textContent = fix ? 'What do you think is wrong, and why?' : 'Your question';
    $('#ask-q').placeholder = fix ? 'For example: the 2015 count looks too high, because\u2026' : 'For example: why do hippos make their distinct call, and how?';
    $('#ask-q').value = text || ''; $('#ask-src').value = ''; $('#ask-about').value = about || ''; $('#ask-about').readOnly = !!ref;
    $('#ask-copy').textContent = 'Copy text'; var on = r && key();
    $('#ask-send').textContent = on ? 'Send' : 'Send as GitHub issue'; $('#ask-send').disabled = false; $('#ask-cancel').textContent = 'Cancel';
    $('#ask-note').innerHTML = on ? (fix ? 'Claude checks the claim against the sources and adds the result, with more detail, to this section.' : 'Claude researches it and adds the answer ' + (ref ? 'to this section and ' : '') + 'to the Q&amp;A.') + ' It is sent straight from this device.' :
      r ? (fix ? 'Your query opens as a GitHub issue in <strong>' + esc(r) + '</strong>. Claude then checks the claim against the sources and adds the result, with more detail, to this section.' : 'Your question opens as a GitHub issue in <strong>' + esc(r) + '</strong>. Claude then researches it and adds the answer ' + (ref ? 'to this section and ' : '') + 'to the Q&amp;A.') + ' You need a free GitHub account to press the final button there.' :
      'This site is not connected to a GitHub repository here, so this cannot be sent. Use <em>Copy text</em> instead.';
    $('#ask-send').style.display = r ? '' : 'none';
    if (d.showModal) d.showModal(); else d.setAttribute('open', '');
    setTimeout(function () { $('#ask-q').focus(); }, 30);
  }
  /* "Research this species" always asks for the full article, so there is nothing to type: it goes straight to GitHub */
  function research(b) {
    var r = repo(), ab = b.getAttribute('data-about') || '', name = ab.split(' \u203A ').pop(), sci = b.getAttribute('data-sci') || '';
    if (!r) { b.textContent = 'Not connected to GitHub here'; return; }
    var title = 'Research: ' + name + (sci && sci !== name ? ' (' + sci + ')' : ''), page = location.href.split('#')[0];
    if (key()) {
      var was = b.textContent, out = b.nextElementSibling; if (!out || !out.classList.contains('sent')) { b.insertAdjacentHTML('afterend', '<span class="sent" role="status"></span>'); out = b.nextElementSibling; }
      b.disabled = true; b.textContent = 'Sending\u2026'; out.className = 'sent'; out.textContent = '';
      send(title, 'research', [['Species or topic', ab], ['Section code', b.getAttribute('data-ref')], ['Page you were on', page]]).then(function (x) {
        if (x.code === 201) { b.textContent = 'Request sent'; out.innerHTML = sentHTML(x.number) + ' It asks for the full article.'; return; }
        b.disabled = false; b.textContent = was; out.className = 'sent bad'; out.innerHTML = 'Not sent. ' + esc(why(x.code)) + ' <a href="' + ROOT + 'connect/index.html">Check the connection</a>';
      });
      return;
    }
    window.open('https://github.com/' + r + '/issues/new?template=research.yml&title=' + encodeURIComponent(title) +
      '&about=' + encodeURIComponent(ab) + '&ref=' + encodeURIComponent(b.getAttribute('data-ref')) + '&page=' + encodeURIComponent(page), '_blank', 'noopener');
  }
  function askSetup() {
    var d = $('#ask-dlg'); if (!d) return;
    var dl = $('#ask-list'); var names = [];
    SITE.cats.forEach(function (c) { names.push(c.name); c.subs.forEach(function (s) { names.push(c.name.split(':')[0] + ' \u203A ' + s.name); }); });
    dl.innerHTML = names.map(function (n) { return '<option value="' + esc(n) + '">'; }).join('');
    document.addEventListener('click', function (e) {
      var w = e.target.closest('[data-research]'); if (w) { research(w); return; }
      var b = e.target.closest('[data-ask]'); if (!b || b.classList.contains('ask-row')) return;
      e.preventDefault(); openAsk(b.getAttribute('data-about') || '', b.getAttribute('data-ask') || '', b.getAttribute('data-mode'), b.getAttribute('data-ref'));
    });
    $('#ask-cancel').addEventListener('click', function () { d.close ? d.close() : d.removeAttribute('open'); });
    $('#ask-copy').addEventListener('click', function () {
      var t = (mode === 'correction' ? 'Query: ' : 'Question: ') + $('#ask-q').value + ($('#ask-src').value ? '\nSource: ' + $('#ask-src').value : '') + '\nAbout: ' + $('#ask-about').value + (ref ? '\nSection: ' + ref : '') + '\nPage: ' + location.href;
      if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { $('#ask-copy').textContent = 'Copied'; }); else { $('#ask-q').select(); }
    });
    $('#ask-send').addEventListener('click', function () {
      var q = $('#ask-q').value.trim(); if (q.length < 8) { $('#ask-q').focus(); return; }
      var r = repo(); if (!r) return;
      var fix = mode === 'correction', ab = $('#ask-about').value, pg = location.href.split('#')[0] + (ref.split('#')[1] ? '#' + ref.split('#')[1] : '');
      var title = (fix ? 'Query: ' : 'Question: ') + (fix && ab ? ab.split(' \u203A ').slice(1).join(' \u203A ') || ab : q.slice(0, 80));
      if (key()) {
        var s = $('#ask-send'), note = $('#ask-note'); s.disabled = true; s.textContent = 'Sending\u2026';
        send(title, fix ? 'correction' : 'question', [[fix ? 'What do you think is wrong, and why?' : 'Your question', q], ['A source that disagrees', fix ? $('#ask-src').value.trim() : ''], ['Where it belongs', ab], ['Section code', ref], ['Page you were on', pg]]).then(function (x) {
          if (x.code === 201) { s.textContent = 'Sent'; note.innerHTML = '<strong>' + sentHTML(x.number) + '</strong>'; $('#ask-cancel').textContent = 'Close'; return; }
          s.disabled = false; s.textContent = 'Send'; note.innerHTML = '<strong>Not sent.</strong> ' + esc(why(x.code)) + ' Your text is still here. <a href="' + ROOT + 'connect/index.html" target="_blank">Check the connection</a>';
        });
        return;
      }
      var u = 'https://github.com/' + r + '/issues/new?template=' + (fix ? 'correction.yml' : encodeURIComponent(CFG.issueTemplate || 'question.yml')) +
        '&title=' + encodeURIComponent(title) +
        (fix ? '&claim=' : '&question=') + encodeURIComponent(q.slice(0, 3000)) + (fix ? '&source=' + encodeURIComponent($('#ask-src').value) : '') +
        '&about=' + encodeURIComponent(ab) + '&ref=' + encodeURIComponent(ref) + '&page=' + encodeURIComponent(pg);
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
    mark(); themeBtn(); buildSidebar(); menuToggle(); searchBox(); searchPage(); askSetup(); toc(); qaBlocks(); qaPage(); connectPage();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
