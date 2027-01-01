/* Interactive tree for a category page. Data: <script type="application/json" id="tree-data">. No dependencies. */
(function () {
  'use strict';
  var host = document.getElementById('tree'), src = document.getElementById('tree-data');
  if (!host || !src) return;
  var NS = 'http://www.w3.org/2000/svg', D = JSON.parse(src.textContent), all = [], tips = [];
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u2019']/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }

  /* ---- prepare: merge single-child chains so every fork on screen is a real fork ---- */
  function prep(n, up, depth) {
    while (!n.s && n.k.length === 1) { var c = n.k[0]; c.via = (n.via || []).concat(n); n = c; }
    n.id = all.length; n.up = up; n.d = depth; all.push(n);
    if (n.s) { tips.push(n); n.count = 1; } else { n.k = n.k.map(function (c) { return prep(c, n, depth + 1); }); n.count = n.k.reduce(function (a, c) { return a + c.count; }, 0); }
    return n;
  }
  var root = prep(D, null, 0), view = root, sel = null, query = '';
  /* colour the main lineages */
  (function () {
    var g = root.k.slice();
    while (g.length < 5) { var b = g.filter(function (x) { return !x.s && x.k.length < 7; }).sort(function (a, c) { return c.count - a.count; })[0]; if (!b) break; g.splice.apply(g, [g.indexOf(b), 1].concat(b.k)); if (g.length > 8) break; }
    g.forEach(function (x, i) { (function paint(y) { y.col = i % 8; if (y.k) y.k.forEach(paint); })(x); });
  })();
  function openTo(limit) {
    all.forEach(function (n) { n.open = false; }); view.open = true;
    var vis = view.k.length, q = view.k.slice();
    for (;;) {
      var c = q.filter(function (n) { return !n.s && !n.open && vis + n.k.length - 1 <= limit; }).sort(function (a, b) { return a.d - b.d || b.count - a.count; })[0];
      if (!c) break; c.open = true; vis += c.k.length - 1; q = q.concat(c.k);
    }
  }
  function reveal(n) { for (var p = n.up; p; p = p.up) p.open = true; }

  /* ---- furniture ---- */
  host.innerHTML = '<div class="tree-bar"><input type="search" id="tree-q" placeholder="Find in this tree\u2026" aria-label="Find in this tree">' +
    '<button type="button" class="tbtn" data-t="all">Open all</button><button type="button" class="tbtn" data-t="less">Close up</button></div>' +
    '<div class="tree-info" aria-live="polite"></div><div class="tree-scroll" tabindex="0" role="group" aria-label="Tree. Scroll sideways to see more."><svg class="tree-svg"></svg></div>';
  var svg = host.querySelector('svg'), info = host.querySelector('.tree-info'), box = host.querySelector('.tree-scroll'), inp = host.querySelector('#tree-q');
  var cx = document.createElement('canvas').getContext('2d'), fam = getComputedStyle(document.body).fontFamily;
  function tw(t, size, w) { cx.font = (w || 400) + ' ' + size + 'px ' + fam; return cx.measureText(t).width; }
  function wrap(t, size, max) {
    var out = [''], ws = t.split(' ');
    ws.forEach(function (w) { var l = out[out.length - 1], n = l ? l + ' ' + w : w; if (tw(n, size, 600) > max && l) out.push(w); else out[out.length - 1] = n; });
    if (out.length > 2) { out = out.slice(0, 2); out[1] = out[1].replace(/[ ,]+\S*$/, '') + '\u2026'; } return out;
  }

  /* ---- layout ---- */
  var small, W, H;
  function layout() {
    small = box.clientWidth < 720;
    var vis = [], rows = 0;
    if (small) {
      var rh = 38, st = Math.min(20, Math.max(13, (box.clientWidth - 230) / 7));
      (function walk(n, lv) { n.x = 12 + lv * st; n.y = rows++ * rh + 22; vis.push(n); if (!n.s && n.open) n.k.forEach(function (c) { walk(c, lv + 1); }); })(view, 0);
      H = rows * rh + 8; W = vis.reduce(function (m, n) { return Math.max(m, n.x + 16 + labelW(n)); }, 0);
    } else {
      var rh2 = 30, colw = [];
      (function walk(n, lv) { n.lv = lv; vis.push(n); if (!n.s && n.open) { n.k.forEach(function (c) { walk(c, lv + 1); }); n.y = (n.k[0].y + n.k[n.k.length - 1].y) / 2; if (lv) colw[lv] = Math.max(colw[lv] || 0, Math.min(176, Math.max(tw(rn(n), 11, 600), Math.max.apply(0, wrap(n.c, 12.5, 138).map(function (s) { return tw(s, 12.5, 600); })))) + 22); } else n.y = rows++ * rh2 + 34; })(view, 0);
      var xs = [14]; for (var i = 1; i < 16; i++) xs[i] = xs[i - 1] + (colw[i] || 46);
      vis.forEach(function (n) { n.x = xs[n.lv]; });
      H = rows * rh2 + 30; W = vis.reduce(function (m, n) { return Math.max(m, n.x + 20 + (n.s || !n.open ? labelW(n) : 0)); }, 0);
    }
    return vis;
  }
  /* rank in words; loose groups have none */
  function rk(n) { return !n.r || /group|unsettled/.test(n.r) ? '' : n.r; }
  function rn(n) { return (rk(n) ? rk(n) + ' ' : '') + (n.s ? n.i : n.n); }
  /* a lone tip also names the order or family folded into it */
  function folded(n) { var v = (n.via || []).filter(function (x) { return rk(x) && x.n !== n.i; }), by = function (r) { return v.filter(function (x) { return x.r === r; })[0]; }; return v.length ? rn(by('order') || by('family') || v[0]) : ''; }
  function tipFold(n) { var t = n.s && tipSci(n) ? folded(n) : ''; return small && t && n.x + 66 + tw(n.n, 14, 600) + tw(rn(n), 12.5) + tw(t, 12.5) > box.clientWidth - 6 ? '' : t; }
  function tipSci(n) { var t = n.i || ''; return small && t && n.x + 50 + tw(n.n, 14, 600) + tw(rn(n), 12.5) > box.clientWidth - 6 ? '' : t; }
  function labelW(n) { return n.s ? tw(n.n, 14, 600) + 10 + (tipSci(n) ? tw(rn(n), 12.5) : 0) + (tipFold(n) ? tw(tipFold(n), 12.5) + 18 : 0) + 24 : tw(n.c, 14, 600) + tw(small ? rk(n) : rn(n), 12.5, 600) + 62; }

  /* ---- draw ---- */
  var old = {}, raf = 0;
  function curve(p, n, px, py, x, y) {
    if (small) return 'M' + px + ' ' + py + 'V' + (y - 9) + 'Q' + px + ' ' + y + ' ' + (px + 9) + ' ' + y + 'H' + x;
    var r = Math.min(9, Math.abs(y - py)), s = y > py ? 1 : -1;
    return Math.abs(y - py) < 1 ? 'M' + px + ' ' + py + 'H' + x : 'M' + px + ' ' + py + 'V' + (y - s * r) + 'Q' + px + ' ' + y + ' ' + (px + r) + ' ' + y + 'H' + x;
  }
  function hit(n) { return query && norm((n.s ? n.n + ' ' + n.i : n.n + ' ' + n.c)).indexOf(query) !== -1; }
  function draw(keep) {
    var vis = layout(), h = '', g = '', on = {};
    for (var p = sel; p; p = p.up) on[p.id] = 1;
    vis.forEach(function (n) {
      var cls = (n.col === undefined ? 'tcx' : 'tc' + n.col) + (on[n.id] ? ' on' : '') + (n === sel ? ' sel' : '') + (query && !hit(n) ? ' dim' : '');
      if (n !== view) h += '<path data-p="' + n.id + '" class="br ' + cls + '" style="stroke-width:' + (1.4 + Math.log(n.count + 1) * .75).toFixed(1) + '"/>';
      if (n.s) {
        g += '<a class="nd tip ' + cls + (hit(n) ? ' hit' : '') + '" data-n="' + n.id + '" href="' + n.s + '.html" aria-label="' + esc(n.n + (n.i ? ', ' + rn(n) : '') + (n.p ? '. Article published' : '. Article in preparation')) + '"><rect class="ht" x="-6" y="-15" height="30" width="' + (labelW(n) + 10) + '" rx="7"/><circle r="5" class="' + (n.p ? 'pub' : 'soon') + '"/><text x="13" y="5"><tspan class="nm">' + esc(n.n) + '</tspan>' + (tipSci(n) ? '<tspan class="' + (/^(To be|Name on|Abbrev|Probably|Overview|Prion)/.test(n.i) ? 'plain' : 'sc') + '" dx="8">' + (rk(n) ? '<tspan class="rk">' + rk(n) + ' </tspan>' : '') + esc(tipSci(n)) + '</tspan>' : '') + (tipFold(n) ? '<tspan class="rk fo" dx="8">\u00b7 ' + esc(tipFold(n)) + '</tspan>' : '') + '</text></a>';
      } else {
        var lab;
        if (small || !n.open) lab = '<rect class="ht" x="-10" y="-16" height="32" width="' + (labelW(n) + 14) + '" rx="8"/>' + (n.open ? '<circle r="6.5"/><path class="sg" d="M-3 0H3"/>' : '<path class="wd" d="M-5 0L9 -9V9Z"/>') + '<text x="' + (n.open ? 14 : 17) + '" y="5"><tspan class="nm">' + esc(n.c) + '</tspan><tspan class="ct" dx="7">' + n.count + '</tspan>' + (rk(n) ? '<tspan class="rk" dx="8">' + rk(n) + '</tspan>' : '') + (small || /group|unsettled/.test(n.r) ? '' : '<tspan class="sc" dx="4">' + esc(n.n) + '</tspan>') + '</text>';
        else {
          var px = n === view ? n.x : n.up.x, lw = n.x - px, ls = n === view ? [] : wrap(n.c, 12.5, 138);
          lab = '<rect class="ht" x="' + (n === view ? -10 : -lw + 8) + '" y="' + (-10 - ls.length * 14) + '" width="' + (n === view ? 20 : lw + 2) + '" height="' + (28 + ls.length * 14) + '" rx="8"/>' + ls.map(function (s, i) { return '<text class="nm2" x="' + (-lw + 13) + '" y="' + (-7 - (ls.length - 1 - i) * 14) + '">' + esc(s) + '</text>'; }).join('') + (n === view ? '' : '<text class="sc2" x="' + (-lw + 13) + '" y="14">' + (rk(n) ? '<tspan class="rk">' + rk(n) + ' </tspan>' : '') + esc(rk(n) ? n.n : '') + '</text>') + '<circle r="6.5"/><path class="sg" d="M-3 0H3"/>';
        }
        g += '<g class="nd cl ' + cls + (hit(n) ? ' hit' : '') + '" data-n="' + n.id + '" tabindex="0" role="button" aria-expanded="' + !!n.open + '" aria-label="' + esc(n.c + ', ' + rn(n) + ', ' + n.count + ' on the list') + '">' + lab + '</g>';
      }
    });
    svg.setAttribute('width', Math.ceil(W)); svg.setAttribute('height', Math.ceil(H)); svg.innerHTML = h + g;
    var P = {}, G = {}; svg.querySelectorAll('[data-p]').forEach(function (e) { P[e.getAttribute('data-p')] = e; }); svg.querySelectorAll('[data-n]').forEach(function (e) { G[e.getAttribute('data-n')] = e; });
    var from = {}; vis.forEach(function (n) { var q = n, o; while (q && !(o = old[q.id])) q = q.up; from[n.id] = o || { x: n.x, y: n.y }; });
    function frame(t) {
      var at = {}; vis.forEach(function (n) { var f = from[n.id]; at[n.id] = { x: f.x + (n.x - f.x) * t, y: f.y + (n.y - f.y) * t }; });
      vis.forEach(function (n) { var a = at[n.id]; G[n.id].setAttribute('transform', 'translate(' + a.x.toFixed(1) + ' ' + a.y.toFixed(1) + ')'); if (n !== view) { var u = at[n.up.id]; P[n.id].setAttribute('d', curve(n.up, n, u.x, u.y, a.x, a.y)); } });
    }
    cancelAnimationFrame(raf);
    var first = !Object.keys(old).length; old = {}; vis.forEach(function (n) { old[n.id] = { x: n.x, y: n.y }; });
    if (calm || first || vis.length > 220 || document.hidden) frame(1);
    else { var t0 = 0; frame(0); raf = requestAnimationFrame(function step(ts) { t0 = t0 || ts; var t = Math.min(1, (ts - t0) / 260); frame(1 - Math.pow(1 - t, 3)); if (t < 1) raf = requestAnimationFrame(step); }); }
    if (keep !== undefined && G[keep]) { try { G[keep].focus({ preventScroll: true }); } catch (e) { } }
    say();
  }
  function say() {
    var h = '', path = []; for (var p = view; p; p = p.up) path.unshift(p);
    if (view !== root) h += '<nav aria-label="Branch shown">' + path.map(function (n, i) { return i < path.length - 1 ? '<button type="button" class="lk" data-branch="' + n.id + '">' + esc(n.c) + '</button> \u203A ' : '<strong>' + esc(n.c) + '</strong>'; }).join('') + '</nav>';
    if (sel && sel.s) h += '<p><strong>' + esc(sel.n) + '</strong> is highlighted. <a href="' + sel.s + '.html">Open its page</a></p>';
    else if (sel) h += '<p><strong>' + esc(sel.c) + '</strong>' + (rk(sel) ? ' (' + esc(rn(sel)) + ')' : '') + ': ' + sel.count + ' on the list.' + (sel.via ? ' Folded into it: ' + esc(sel.via.slice().reverse().map(rn).join(', ')) + '.' : '') + (sel !== view && !sel.s ? ' <button type="button" class="lk" data-branch="' + sel.id + '">Show only this branch</button>' : '') + '</p>';
    if (query) { var c = tips.filter(hit).length; h += '<p>' + (c ? c + (c === 1 ? ' match' : ' matches') + ' highlighted.' : 'No match in this tree.') + '</p>'; }
    info.innerHTML = h || '<p>Tap a branch to open or close it. Tap a name at the tip to go to its page. A filled dot means the article is published.' + (host.getAttribute('data-ranks') ? ' <b>Clade</b> marks a natural branch with no formal rank.' : '') + '</p>';
  }
  function setRoot(n) { view = n; sel = null; old = {}; openTo(small ? 14 : 20); draw(); host.scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' }); }
  function toggle(n) { if (n === view && n.open && view === root) { sel = n; draw(n.id); return; } n.open = !n.open; sel = n; draw(n.id); }

  svg.addEventListener('click', function (e) { var c = e.target.closest('.cl'); if (c) toggle(all[+c.getAttribute('data-n')]); });
  svg.addEventListener('keydown', function (e) {
    var c = e.target.closest('.nd'); if (!c) return; var n = all[+c.getAttribute('data-n')];
    if (!n.s && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); toggle(n); }
    else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); var l = Array.prototype.slice.call(svg.querySelectorAll('.nd')), i = l.indexOf(c) + (e.key === 'ArrowDown' ? 1 : -1); if (l[i]) l[i].focus(); }
    else if (!n.s && ((e.key === 'ArrowRight' && !n.open) || (e.key === 'ArrowLeft' && n.open))) { e.preventDefault(); toggle(n); }
  });
  host.addEventListener('click', function (e) {
    var r = e.target.closest('[data-branch]'); if (r) { setRoot(all[+r.getAttribute('data-branch')]); return; }
    var t = e.target.closest('[data-t]'); if (!t) return;
    if (t.getAttribute('data-t') === 'all') all.forEach(function (n) { n.open = true; }); else { inp.value = query = ''; sel = null; if (view !== root) { view = root; old = {}; } openTo(small ? 9 : 12); }
    draw();
  });
  var tm; inp.addEventListener('input', function () {
    clearTimeout(tm); tm = setTimeout(function () {
      query = norm(inp.value); if (query.length < 2) query = ''; sel = null;
      if (query) { view = root; all.forEach(function (n) { n.open = false; }); root.open = true; var m = tips.filter(hit), g = all.filter(function (n) { return !n.s && hit(n); }); (m.length ? m : g).slice(0, 80).forEach(reveal); g.forEach(reveal); }
      else openTo(small ? 14 : 20);
      draw();
    }, 160);
  });
  var lastW = 0; window.addEventListener('resize', function () { if (Math.abs(box.clientWidth - lastW) > 20) { lastW = box.clientWidth; old = {}; draw(); } });

  small = box.clientWidth < 720; lastW = box.clientWidth; openTo(small ? 14 : 20);
  var f = new URLSearchParams(location.search).get('focus'), t = f && tips.filter(function (n) { return n.s === f; })[0];
  if (t) { reveal(t); sel = t; }
  draw();
  if (t) { box.scrollLeft = Math.max(0, t.x - box.clientWidth / 2); window.scrollTo({ top: box.getBoundingClientRect().top + window.scrollY + t.y - window.innerHeight / 2 }); }
  /* an address such as #big-cats opens that group */
  function hash() { var d = location.hash && document.getElementById(location.hash.slice(1)); if (d && d.tagName === 'DETAILS') { d.open = true; d.scrollIntoView(); } }
  window.addEventListener('hashchange', hash); hash();
})();
