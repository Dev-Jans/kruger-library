/* Interactive tree for a category page. Data: <script type="application/json" id="tree-data"> holds the Sabi Sand list;
   data-sa on #tree points to the tree with every other South African species. No dependencies. */
(function () {
  'use strict';
  var host = document.getElementById('tree'), src = document.getElementById('tree-data');
  if (!host || !src) return;
  var LIST = JSON.parse(src.textContent), SAURL = host.getAttribute('data-sa') || '', CAT = (/\/species\/([a-z]+)\//.exec(location.pathname) || [])[1] || '';
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ORDER = 'domain kingdom phylum subphylum class subclass infraclass magnorder superorder order suborder infraorder parvorder superfamily family subfamily tribe genus species subspecies'.split(' ');
  var CAP = 700, all, tips, root, view, sel, query = '', old = {}, raf = 0, small = false, W = 0, H = 0, scope = 'list', note = '';
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u2019']/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { } return null; }

  /* ---- prepare: merge single-child chains so every fork on screen is a real fork ---- */
  function prep(n, up, depth) {
    while (!n.s && n.k.length === 1) { var c = n.k[0]; c.via = (n.via || []).concat({ n: n.n, r: n.r, c: n.c }); n = c; }
    n.id = all.length; n.up = up; n.d = depth; all.push(n);
    if (n.s) {
      tips.push(n); n.count = 1;
      /* subspecies: small entries under their species; they open with the species' own button and are not counted as species */
      if (n.b) n.b = n.b.map(function (b) { var x = { s: n.s, sb: 1, z: n.z, p: n.p, i: b[0], n: b[1], t: b[2], g: b[3], r: / var\. /.test(b[0]) ? 'variety' : 'subspecies', up: n, d: depth + 1, id: all.length, count: 1 }; all.push(x); return x; });
    } else { n.k = n.k.map(function (c) { return prep(c, n, depth + 1); }); n.count = n.k.reduce(function (a, c) { return a + c.count; }, 0); }
    return n;
  }
  function setData(d) {
    all = []; tips = []; old = {}; sel = null; note = '';
    root = prep(JSON.parse(JSON.stringify(d)), null, 0); view = root;
    /* the highest-to-lowest formal ranks found somewhere below a node, for "Open to" */
    (function below(n) { n.has = {}; if (n.k) n.k.forEach(function (c) { below(c); for (var r in c.has) n.has[r] = 1; (c.via || []).concat(c.s ? [] : c).forEach(function (x) { n.has[x.r] = 1; }); }); })(root);
    var g = root.k.slice();
    while (g.length < 5) { var b = g.filter(function (x) { return !x.s && x.k.length < 7; }).sort(function (a, c) { return c.count - a.count; })[0]; if (!b) break; g.splice.apply(g, [g.indexOf(b), 1].concat(b.k)); if (g.length > 8) break; }
    g.forEach(function (x, i) { (function paint(y) { y.col = i % 8; (y.k || y.b || []).forEach(paint); })(x); });
  }
  function openTo(limit) {
    all.forEach(function (n) { n.open = false; }); view.open = true;
    var vis = view.k.length, q = view.k.slice();
    for (;;) {
      var c = q.filter(function (n) { return !n.s && !n.open && vis + n.k.length - 1 <= limit; }).sort(function (a, b) { return a.d - b.d || b.count - a.count; })[0];
      if (!c) break; c.open = true; vis += c.k.length - 1; q = q.concat(c.k);
    }
  }
  function rows() { var c = 0; (function w(n) { if (n.s) c += 1 + (n.b && n.open ? n.b.length : 0); else if (!n.open) c++; else n.k.forEach(w); })(view); return c; }
  function hasSub(n) { return n.s ? !!n.b : n.k.some(hasSub); }
  /* opens every branch that still has a group of this rank somewhere inside it */
  function openLevel(r) {
    (function w(n) { if (n.s) { if (n.b) n.open = r === 'subspecies'; return; } n.open = n === view || r === 'species' || (r === 'subspecies' ? hasSub(n) : !!n.has[r]); n.k.forEach(w); })(view);
    if (rows() > CAP) { openTo(CAP); note = 'That is too much to draw at once, so only part of it is open. Tap a branch, then choose \u201cShow only this branch\u201d.'; }
  }
  /* open as much as fits across the screen */
  function start() { var l = small ? 14 : 20; openTo(l); if (!small) while (l > 7) { layout(); if (W <= box.clientWidth) break; l -= 3; openTo(l); } }
  function reveal(n) { for (var p = n.up; p; p = p.up) p.open = true; }

  /* ---- furniture ---- */
  var SEG = LIST && SAURL;
  host.innerHTML = '<div class="tree-bar"><input type="search" id="tree-q" placeholder="Find in this tree\u2026" aria-label="Find in this tree">' +
    (host.getAttribute('data-ranks') ? '<label class="lvl">Open to <select id="tree-l"><option value="">choose\u2026</option><option value="order">orders</option><option value="family">families</option><option value="genus">genera</option><option value="species">species</option>' + (host.getAttribute('data-sub') ? '<option value="subspecies">subspecies</option>' : '') + '</select></label>' : '<button type="button" class="tbtn" data-t="all">Open all</button>') +
    '<button type="button" class="tbtn" data-t="less">Close up</button></div>' +
    (SEG ? '<div class="tree-seg" role="group" aria-label="Which species to show"><button type="button" data-scope="sa">All South Africa <span>' + Number(host.getAttribute('data-nsa')).toLocaleString('en-ZA') + '</span></button><button type="button" data-scope="list">Sabi Sand list <span>' + host.getAttribute('data-n') + '</span></button></div>' : '') +
    '<div class="tree-info" aria-live="polite"></div><div class="tree-scroll" tabindex="0" role="group" aria-label="Tree. Scroll sideways to see more."><svg class="tree-svg"></svg></div>';
  var svg = host.querySelector('svg'), info = host.querySelector('.tree-info'), box = host.querySelector('.tree-scroll'), inp = host.querySelector('#tree-q'), lvl = host.querySelector('#tree-l');
  var cx = document.createElement('canvas').getContext('2d'), fam = getComputedStyle(document.body).fontFamily, memo = {};
  function tw(t, size, w) { var k = size + '|' + (w || 400) + '|' + t; if (memo[k] === undefined) { cx.font = (w || 400) + ' ' + size + 'px ' + fam; memo[k] = cx.measureText(t).width; } return memo[k]; }
  function wrap(t, size, max) {
    var out = [''], ws = t.split(' ');
    ws.forEach(function (w) { var l = out[out.length - 1], n = l ? l + ' ' + w : w; if (tw(n, size, 600) > max && l) out.push(w); else out[out.length - 1] = n; });
    if (out.length > 2) { out = out.slice(0, 2); out[1] = out[1].replace(/[ ,]+\S*$/, '') + '\u2026'; } return out;
  }

  /* ---- words: every label has a name line and a line with its biological groups ---- */
  var PLAIN = /^(To be|Name on|Abbrev|Probably|Overview|Prion)/;
  function rk(n) { return !n.r || /group|unsettled/.test(n.r) ? '' : n.r; }
  function rn(n) { return (rk(n) ? rk(n) + ' ' : '') + (n.s ? n.i : n.n); }
  /* a species without a common name of its own goes by its group (n.gp); a subspecies without one by its species, with its own last name added */
  function name(n) { return n.sb && !n.n ? (n.up.n || n.up.gp || n.up.i) + ' (' + n.i.split(' ').pop() + ')' : n.s ? n.n || n.gp || n.i : n.c; }
  function own(n) { return !!n.n || !!n.sb && !!n.up.n; }
  function subText(n) { return n.b.length + (small ? ' subsp.' : n.b[0].r === 'variety' ? n.b.length === 1 ? ' variety' : ' varieties' : ' subspecies'); }
  /* on a phone a long branch name is shortened to fit; the full one shows when it is tapped */
  function fit(n) {
    var t = name(n), max = box.clientWidth - n.x - 56 - tw(String(n.count), 12.5); if (!small || n.s || tw(t, 14, 600) <= max) return t;
    while (t.length > 12 && tw(t + '\u2026', 14, 600) > max) t = t.replace(/[ ,]*[^ ]*$/, '') || t.slice(0, -1); return t + '\u2026';
  }
  /* [rank, scientific name] pairs: groups folded into this one, then the group itself */
  function groups(n) {
    var v = (n.via || []).filter(function (x) { return rk(x) && x.r !== 'clade' && x.n !== n.i; }), pick = v.filter(function (x) { return x.r === 'order' || x.r === 'family' || x.r === 'genus'; });
    if (!pick.length) pick = v.slice(-1);
    if (small && pick.length > 1) pick = pick.slice(-1);
    var out = pick.map(function (x) { return [x.r, x.n]; });
    if (!n.s) out.push([rk(n), rk(n) ? n.n : '']);
    return out.filter(function (x) { return x[0]; });
  }
  function flags(n) {
    var f = n.f || '', o = []; if (/^(NT|VU|EN|CR|EX|RE|Rare|Crit)/.test(n.t || '')) o.push(n.t);
    if (f.indexOf('e') !== -1) o.push('endemic'); if (f.indexOf('v') !== -1) o.push('vagrant'); if (f.indexOf('i') !== -1) o.push('introduced'); return o.join(' \u00b7 ');
  }
  function line2(n) {
    var h = '', w = 0, L = groups(n);
    function add(cls, t, dx, size, wt) { h += '<tspan class="' + cls + '"' + (h ? ' dx="' + dx + '"' : '') + '>' + esc(t) + '</tspan>'; w += (w ? dx : 0) + tw(t, size, wt); }
    if (n.s) {
      if (PLAIN.test(n.i || '')) add('plain', n.i, 0, 12.5); else if (n.i && name(n) !== n.i) { if (rk(n)) add('rk', rk(n), 0, 12.5, 600); add('sc', n.i, 4, 12.5); }
      var extra = L.reduce(function (t, x) { return t + 13 + tw(x[0], 12.5, 600) + tw(x[1], 12.5); }, flags(n) ? 9 + tw(flags(n), 12, 600) : 0);
      if (!small || n.x + 34 + w + extra <= box.clientWidth) L.forEach(function (x) { add('fo', x[0], 9, 12.5, 600); add('fs', x[1], 4, 12.5); });
      if (flags(n)) add('fl', flags(n), 9, 12, 600);
      if (n.g && !small) add('rg', n.g.length > 90 ? n.g.slice(0, 88).replace(/[ ,;]*\S*$/, '') + '\u2026' : n.g, 9, 12.5);
    } else L.forEach(function (x) { add('rk', x[0], 9, 12.5, 600); add('sc', x[1], 4, 12.5); });
    return { h: h, w: w };
  }
  function labelW(n) { return Math.max(tw(fit(n), 14, 600) + (n.b ? 41 + tw(subText(n), 12, 600) : n.s ? 0 : 14 + tw(String(n.count), 12.5)), line2(n).w) + 30; }

  /* ---- layout ---- */
  function layout() {
    small = box.clientWidth < 720;
    var vis = [], r = 0, rh = small ? 46 : 42;
    if (small) {
      var st = Math.min(18, Math.max(10, (box.clientWidth - 250) / 8));
      (function walk(n, lv) { n.x = 12 + lv * st; n.y = r++ * rh + 24; vis.push(n); if (n.open) (n.b || n.k || []).forEach(function (c) { walk(c, lv + 1); }); })(view, 0);
      H = r * rh + 8; W = vis.reduce(function (m, n) { return Math.max(m, n.x + 16 + labelW(n)); }, 0);
    } else {
      var colw = [];
      (function walk(n, lv) {
        n.lv = lv; vis.push(n);
        if (!n.s && n.open) { n.k.forEach(function (c) { walk(c, lv + 1); }); n.y = (n.k[0].y + n.k[n.k.length - 1].y) / 2; colw[lv] = Math.max(colw[lv] || 0, Math.min(260, Math.max(line2(n).w, Math.max.apply(0, wrap(n.c, 13, 150).map(function (s) { return tw(s, 13, 600); })))) + 24); } else { n.y = r++ * rh + 36; if (n.b && n.open) n.b.forEach(function (c) { c.lv = lv; c.y = r++ * rh + 36; vis.push(c); }); }
      })(view, 0);
      var xs = [8 + (colw[0] || 6)]; for (var i = 1; i < 40; i++) xs[i] = xs[i - 1] + (colw[i] || 46);
      vis.forEach(function (n) { n.x = xs[n.lv] + (n.sb ? 24 : 0); });
      H = r * rh + 24; W = vis.reduce(function (m, n) { return Math.max(m, n.x + 20 + (n.s || !n.open ? labelW(n) : 0)); }, 0);
    }
    return vis;
  }

  /* ---- draw ---- */
  function curve(px, py, x, y, below) {
    if (small || below) return 'M' + px + ' ' + py + 'V' + (y - 9) + 'Q' + px + ' ' + y + ' ' + (px + 9) + ' ' + y + 'H' + x;
    var r = Math.min(9, Math.abs(y - py)), s = y > py ? 1 : -1;
    return Math.abs(y - py) < 1 ? 'M' + px + ' ' + py + 'H' + x : 'M' + px + ' ' + py + 'V' + (y - s * r) + 'Q' + px + ' ' + y + ' ' + (px + r) + ' ' + y + 'H' + x;
  }
  function hit(n) { if (!query) return false; if (n._q === undefined) n._q = norm(n.sb ? n.i + ' ' + n.n : n.s ? n.n + ' ' + (n.gp || '') + ' ' + n.i + ' ' + (n.o || '') + (n.b ? ' ' + n.b.map(function (x) { return x.i + ' ' + x.n; }).join(' ') : '') : n.n + ' ' + n.c + ' ' + (n.via || []).map(function (x) { return x.n + ' ' + x.c; }).join(' ')); return n._q.indexOf(query) !== -1; }
  function href(n) { return n.z && !n.p ? '../record.html?id=' + CAT + '/' + n.s : n.s + '.html'; }
  /* where the view has to be so that a branch and everything just opened under it can be seen */
  function aim(n, oldTop, oldY) {
    var b = box.getBoundingClientRect(), v = svg.getBoundingClientRect(), dx = v.left - b.left + box.scrollLeft, cw = box.clientWidth, kids = []; if (n.open) (n.b || n.k || []).forEach(function w(c) { kids.push(c); if (c.open) (c.b || c.k || []).forEach(w); });
    var left = (small || n === view ? n.x - 14 : n.up.x) + dx, right = n.x + 16 + dx + (small || n.s || !n.open ? labelW(n) : 0), top = n.y - 30, bottom = n.y + 26;
    kids.forEach(function (c) { right = Math.max(right, c.x + dx + (small || c.s || !c.open ? labelW(c) : 0) + 12); top = Math.min(top, c.y - 30); bottom = Math.max(bottom, c.y + 26); });
    var x = box.scrollLeft; if (right > x + cw) x = right - cw; if (left < x) x = left;
    if (right > x + cw) x = Math.min(right - cw, kids.length ? kids[0].x + dx - 40 : left);
    x = Math.max(0, Math.min(x, v.width + dx + 8 - cw));
    var hd = document.querySelector('.site-header'), fab = document.querySelector('.fab'), up = (hd ? hd.offsetHeight : 0) + 8, dn = window.innerHeight - (fab && fab.offsetHeight ? fab.offsetHeight + 24 : 12), vt = v.top + window.scrollY;
    var s0 = window.scrollY + (oldTop === undefined ? 0 : v.top - oldTop), y = oldY === undefined ? s0 : s0 + n.y - oldY;
    if (bottom - top > dn - up) y = small ? vt + n.y - 30 - up : vt + n.y - (up + dn) / 2;
    else { if (vt + bottom - y > dn) y = vt + bottom - dn; if (vt + top - y < up) y = vt + top - up; }
    return { x0: box.scrollLeft, x: x, y0: s0, y: Math.max(0, y) };
  }
  /* sideways only: brings the label of one entry into view */
  function across(n) { if (!n) return; var a = aim(n); box.scrollLeft = a.x; }
  function firstShown(test) { var f = null; (function w(n) { if (f) return; if (test ? test(n) : n.s || !n.open) { f = n; return; } if (!n.s && n.open) n.k.forEach(w); })(view); return f; }
  function draw(keep, follow) {
    var was = svg.getBoundingClientRect().top, wasY = follow && old[follow.id] ? old[follow.id].y : undefined, vis = layout(), h = '', g = '', on = {};
    for (var p = sel; p; p = p.up) on[p.id] = 1;
    vis.forEach(function (n) {
      var cls = (n.col === undefined ? 'tcx' : 'tc' + n.col) + (on[n.id] ? ' on' : '') + (n === sel ? ' sel' : '') + (query && !hit(n) ? ' dim' : ''), l2 = line2(n), lw = labelW(n);
      if (n !== view) h += '<path data-p="' + n.id + '" class="br ' + cls + '" style="stroke-width:' + (1.4 + Math.log(n.count + 1) * .6).toFixed(1) + '"/>';
      if (n.s) {
        if (n.b) g += '<g data-n="' + n.id + '">';
        g += '<a class="nd tip ' + (n.sb ? 'sub ' : '') + cls + (hit(n) ? ' hit' : '') + '" data-' + (n.b ? 'i' : 'n') + '="' + n.id + '" href="' + href(n) + '" aria-label="' + esc(name(n) + (name(n) !== n.i ? ', ' + rn(n) : '') + groups(n).map(function (x) { return ', ' + x.join(' '); }).join('') + (flags(n) ? ', ' + flags(n) : '') + (n.p ? '. Article published' : '. No article yet')) + '"><rect class="ht" x="-8" y="-19" height="39" width="' + (lw - (n.b ? 33 + tw(subText(n), 12, 600) : 0)) + '" rx="7"/><circle r="' + (n.sb ? 2.5 : n.z && !n.p ? 3.5 : 5) + '" class="' + (n.p ? 'pub' : n.z ? 'far' : 'soon') + '"/><text x="13" y="' + (l2.h ? -2 : 5) + '" class="nm' + (own(n) ? '' : n.gp || n.sb ? ' gen' : ' it') + '">' + esc(name(n)) + '</text>' + (l2.h ? '<text x="13" y="14">' + l2.h + '</text>' : '') + '</a>';
        if (n.b) {
          var sx = 13 + tw(name(n), 14, 600) + 8, sw = tw(subText(n), 12, 600) + 31;
          g += '<g class="nd subs' + (n.open ? ' open' : '') + '" data-sub="' + n.id + '" transform="translate(' + sx.toFixed(1) + ' -7)" tabindex="0" role="button" aria-expanded="' + !!n.open + '" aria-label="' + esc(subText(n) + ' of ' + name(n)) + '"><rect class="ht2" x="0" y="-15" width="' + sw.toFixed(1) + '" height="26"/><rect class="pill" x="0" y="-9" width="' + sw.toFixed(1) + '" height="18" rx="9"/><text x="9" y="4">' + esc(subText(n)) + '</text><path d="' + (n.open ? 'M0 1.5L3.5 -2.5L7 1.5' : 'M0 -1.5L3.5 2.5L7 -1.5') + '" transform="translate(' + (sw - 17).toFixed(1) + ' 0)"/></g></g>';
        }
      } else {
        var lab, its = n.c === n.n && n.r === 'genus' ? ' it' : '';
        if (small || !n.open) lab = '<rect class="ht" x="-10" y="-20" height="41" width="' + (lw + 4) + '" rx="8"/>' + (n.open ? '<circle r="6.5"/><path class="sg" d="M-3 0H3"/>' : '<path class="wd" d="M-5 0L9 -9V9Z"/>') + '<text x="' + (n.open ? 14 : 17) + '" y="' + (l2.h ? -2 : 5) + '"><tspan class="nm' + its + '">' + esc(fit(n)) + '</tspan><tspan class="ct" dx="7">' + n.count + '</tspan></text>' + (l2.h ? '<text x="' + (n.open ? 14 : 17) + '" y="14">' + l2.h + '</text>' : '');
        else {
          var px = n === view ? 2 : n.up.x, bw = n.x - px, ls = wrap(n.c, 13, 150);
          lab = (n === view ? '<path class="br ' + cls + '" style="stroke-width:3" d="M' + (8 - bw) + ' 0H-6"/>' : '') + '<rect class="ht" x="' + (-bw + 8) + '" y="' + (-10 - ls.length * 15) + '" width="' + (bw + 2) + '" height="' + (30 + ls.length * 15) + '" rx="8"/>' + ls.map(function (s, i) { return '<text class="nm2' + its + '" x="' + (-bw + 13) + '" y="' + (-7 - (ls.length - 1 - i) * 15) + '">' + esc(s) + '</text>'; }).join('') + (!l2.h ? '' : '<text x="' + (-bw + 13) + '" y="15">' + l2.h + '</text>') + '<circle r="6.5"/><path class="sg" d="M-3 0H3"/>';
        }
        g += '<g class="nd cl ' + cls + (hit(n) ? ' hit' : '') + '" data-n="' + n.id + '" tabindex="0" role="button" aria-expanded="' + !!n.open + '" aria-label="' + esc(n.c + groups(n).map(function (x) { return ', ' + x.join(' '); }).join('') + ', ' + n.count + (n.count === 1 ? ' entry' : ' entries')) + '">' + lab + '</g>';
      }
    });
    svg.setAttribute('width', Math.ceil(W)); svg.setAttribute('height', Math.ceil(H)); svg.innerHTML = h + g;
    var P = {}, G = {}; svg.querySelectorAll('[data-p]').forEach(function (e) { P[e.getAttribute('data-p')] = e; }); svg.querySelectorAll('[data-n]').forEach(function (e) { G[e.getAttribute('data-n')] = e; });
    var from = {}; vis.forEach(function (n) { var q = n, o; while (q && !(o = old[q.id])) q = q.up; from[n.id] = o || { x: n.x, y: n.y }; });
    say();
    var go = follow ? aim(follow, was, wasY) : null;
    function frame(t) {
      if (go) { box.scrollLeft = go.x0 + (go.x - go.x0) * t; window.scrollTo({ top: go.y0 + (go.y - go.y0) * t, behavior: 'instant' }); }
      var at = {}; vis.forEach(function (n) { var f = from[n.id]; at[n.id] = { x: f.x + (n.x - f.x) * t, y: f.y + (n.y - f.y) * t }; });
      vis.forEach(function (n) { var a = at[n.id]; G[n.id].setAttribute('transform', 'translate(' + a.x.toFixed(1) + ' ' + a.y.toFixed(1) + ')'); if (n !== view) { var u = at[n.up.id]; P[n.id].setAttribute('d', curve(u.x, u.y, a.x, a.y, n.sb)); } });
    }
    cancelAnimationFrame(raf);
    var first = !Object.keys(old).length; old = {}; vis.forEach(function (n) { old[n.id] = { x: n.x, y: n.y }; });
    if (calm || first || vis.length > 220 || document.hidden) frame(1);
    else { var t0 = 0; frame(0); raf = requestAnimationFrame(function step(ts) { t0 = t0 || ts; var t = Math.min(1, (ts - t0) / 260); frame(1 - Math.pow(1 - t, 3)); if (t < 1) raf = requestAnimationFrame(step); }); }
    if (keep !== undefined && G[keep]) { try { G[keep].focus({ preventScroll: true }); } catch (e) { } }
  }
  function say() {
    var h = '', path = []; for (var p = view; p; p = p.up) path.unshift(p);
    if (view !== root) h += '<nav aria-label="Branch shown">' + path.map(function (n, i) { return i < path.length - 1 ? '<button type="button" class="lk" data-branch="' + n.id + '">' + esc(n.c) + '</button> \u203A ' : '<strong>' + esc(n.c) + '</strong>'; }).join('') + '</nav>';
    if (sel && sel.s) h += '<p>' + (sel.b && sel.open ? 'Showing ' + esc(subText(sel)) + ' of <strong>' + esc(name(sel)) + '</strong>.' : '<strong>' + esc(name(sel)) + '</strong> is highlighted.') + ' <a href="' + href(sel) + '">Open its page</a></p>';
    else if (sel) h += '<p><strong>' + esc(sel.c) + '</strong>' + (rk(sel) ? ' (' + esc(rn(sel)) + ')' : '') + ': ' + sel.count + (sel.count === 1 ? ' entry.' : ' entries.') + (sel.via ? ' It is the only branch shown of: ' + esc(sel.via.slice().reverse().map(rn).join(', ')) + '.' : '') + (sel !== view ? ' <button type="button" class="lk" data-branch="' + sel.id + '">Show only this branch</button>' : '') + '</p>';
    if (query) { var c = tips.filter(hit).length, b = all.filter(function (n) { return !n.s && hit(n); }).length; h += '<p>' + (c || b ? (c ? c + (c === 1 ? ' entry' : ' entries') : '') + (c && b ? ' and ' : '') + (b ? b + (b === 1 ? ' group' : ' groups') : '') + ' highlighted' + (c > 80 ? ' (the first 80 are opened)' : '') + '.' : 'No match in this tree.') + '</p>'; }
    if (note) h += '<p>' + esc(note) + '</p>';
    info.innerHTML = h || '<p>Tap a branch to open or close it. Tap a name at the tip for its page.</p><p class="key"><span><i class="d pub"></i>article published</span><span><i class="d soon"></i>' + (SEG ? 'on the Sabi Sand list' : 'no article yet') + '</span>' + (scope === 'sa' ? '<span><i class="d far"></i>elsewhere in South Africa</span><span><b class="fl">NT VU EN CR</b>Red List status</span>' + (tips.some(function (n) { return !n.n; }) ? '<span><b class="gen">Grey name</b>no common name of its own, so its group is given</span>' : '') : '') + '</p>';
  }
  function setRoot(n) { view = n; sel = null; note = ''; old = {}; if (lvl) lvl.value = ''; start(); draw(); box.scrollLeft = 0; host.scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' }); }
  function toggle(n) { note = ''; if (n === view && n.open) { sel = n; draw(n.id); return; } n.open = !n.open; sel = n; draw(n.id, n); }

  function toggleSub(n) { note = ''; n.open = !n.open; sel = n; draw(undefined, n); var b = svg.querySelector('[data-sub="' + n.id + '"]'); if (b) try { b.focus({ preventScroll: true }); } catch (e) { } }

  svg.addEventListener('click', function (e) { var b = e.target.closest('.subs'); if (b) { e.preventDefault(); toggleSub(all[+b.getAttribute('data-sub')]); return; } var c = e.target.closest('.cl'); if (c) toggle(all[+c.getAttribute('data-n')]); });
  svg.addEventListener('keydown', function (e) {
    var c = e.target.closest('.nd'); if (!c) return; var n = all[+(c.getAttribute('data-n') || c.getAttribute('data-i') || c.getAttribute('data-sub'))];
    if (c.classList.contains('subs')) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggleSub(n); return; } }
    if (!n.s && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); toggle(n); }
    else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); var l = Array.prototype.slice.call(svg.querySelectorAll('.nd')), i = l.indexOf(c) + (e.key === 'ArrowDown' ? 1 : -1); if (l[i]) l[i].focus(); }
    else if (!n.s && ((e.key === 'ArrowRight' && !n.open) || (e.key === 'ArrowLeft' && n.open))) { e.preventDefault(); toggle(n); }
  });
  host.addEventListener('click', function (e) {
    var s = e.target.closest('[data-scope]'); if (s) { choose(s.getAttribute('data-scope'), true); return; }
    var r = e.target.closest('[data-branch]'); if (r) { setRoot(all[+r.getAttribute('data-branch')]); return; }
    var t = e.target.closest('[data-t]'); if (!t) return; note = '';
    if (t.getAttribute('data-t') === 'all') openLevel('species'); else { inp.value = query = ''; sel = null; if (lvl) lvl.value = ''; if (view !== root) { view = root; old = {}; } openTo(small ? 9 : 12); }
    draw();
  });
  if (lvl) lvl.addEventListener('change', function () { if (!lvl.value) return; inp.value = query = ''; sel = null; note = ''; openLevel(lvl.value); draw(); across(firstShown()); });
  function find() {
    query = norm(inp.value); if (query.length < 2) query = ''; sel = null; note = ''; if (lvl) lvl.value = '';
    if (query) { view = root; all.forEach(function (n) { n.open = false; }); root.open = true; var m = tips.filter(hit), g = all.filter(function (n) { return !n.s && hit(n); }); g.slice(0, 80).forEach(reveal); if (!g.length || m.length <= 80) m.slice(0, 80).forEach(reveal); m.slice(0, 80).forEach(function (n) { if (n.b && !norm(n.n + ' ' + n.i + ' ' + (n.gp || '')).includes(query) && n.b.some(hit)) n.open = true; }); }
    else start();
    draw(); if (query) across(firstShown(hit)); else box.scrollLeft = 0;
  }
  var tm; inp.addEventListener('input', function () { clearTimeout(tm); tm = setTimeout(find, 180); });
  var lastW = 0; window.addEventListener('resize', function () { if (root && Math.abs(box.clientWidth - lastW) > 20) { lastW = box.clientWidth; old = {}; draw(); } });

  /* ---- which species: the whole country, or the list ---- */
  var SA = null, focus = new URLSearchParams(location.search).get('focus');
  function show(s, d) {
    scope = s; host.querySelectorAll('[data-scope]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-scope') === s ? 'true' : 'false'); });
    setData(d); small = box.clientWidth < 720; lastW = box.clientWidth; if (lvl) lvl.value = '';
    if (norm(inp.value).length > 1) { find(); return; }
    start();
    var t = focus && tips.filter(function (n) { return n.s === focus; })[0]; focus = null;
    if (t) { reveal(t); sel = t; }
    draw();
    if (t) { box.scrollLeft = Math.max(0, t.x - box.clientWidth / 2); window.scrollTo({ top: box.getBoundingClientRect().top + window.scrollY + t.y - window.innerHeight / 2 }); }
  }
  function choose(s, keep) {
    if (keep) store('gk-tree', s);
    if (s === 'list' || !SAURL) { if (LIST) show('list', LIST); return; }
    if (SA) { show('sa', SA); return; }
    info.innerHTML = '<p>Loading the South African species\u2026</p>';
    fetch(SAURL).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { SA = d; show('sa', d); }).catch(function () {
      if (LIST) { show('list', LIST); note = 'The full South African tree could not be loaded, so this is the Sabi Sand list only.'; say(); } else info.innerHTML = '<p>The tree could not be loaded. Check the connection and load the page again.</p>';
    });
  }
  choose(SAURL && (!LIST || store('gk-tree') !== 'list') ? 'sa' : 'list');

  /* an address such as #big-cats opens that group */
  function hash() { var d = location.hash && document.getElementById(location.hash.slice(1)); if (d && d.tagName === 'DETAILS') { d.open = true; d.scrollIntoView(); } }
  window.addEventListener('hashchange', hash); hash();
})();
