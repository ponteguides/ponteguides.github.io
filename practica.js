// Juegos de práctica de Ponte Guides. Lee los datos de <script id="pdata">.
(function () {
  var D = JSON.parse(document.getElementById('pdata').textContent), U = D.ui;
  var $ = function (id) { return document.getElementById(id); };
  var g = 0, order = [], i = 0, score = 0, answered = false;
  function shuffle(a) { a = a.slice(); for (var k = a.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)); var t = a[k]; a[k] = a[j]; a[j] = t; } return a; }
  function best(v) { var key = 'pg-best-' + document.documentElement.lang + '-' + D.games[g].id; try { if (v != null) localStorage.setItem(key, v); return +(localStorage.getItem(key) || 0); } catch (e) { return v || 0; } }
  function start(n) {
    g = n; var G = D.games[g]; order = shuffle(G.items); i = 0; score = 0;
    $('gt').textContent = G.title; $('gs').textContent = G.sub; $('st').textContent = order.length;
    document.querySelectorAll('.tab').forEach(function (b) { b.setAttribute('aria-pressed', String(+b.dataset.g === g)); });
    $('end').hidden = true; show();
  }
  function show() {
    var G = D.games[g], it = order[i]; answered = false;
    $('sn').textContent = score; $('pb').style.width = (i / order.length * 100) + '%';
    $('ask').textContent = G.ask.replace('{q}', it.q); $('ask').hidden = false;
    $('fb').hidden = true; var box = $('opts'); box.hidden = false; box.replaceChildren();
    shuffle([it.ok, it.bad]).forEach(function (t) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'opt'; b.textContent = t;
      b.addEventListener('click', function () { pick(b, t === it.ok); }); box.appendChild(b);
    });
  }
  function pick(btn, ok) {
    if (answered) return; answered = true; var it = order[i];
    if (ok) score++;
    document.querySelectorAll('.opt').forEach(function (b) { b.disabled = true; if (b.textContent === it.ok) b.classList.add('ok'); else if (b === btn) b.classList.add('no'); });
    $('sn').textContent = score;
    $('fbt').textContent = (ok ? U.right : U.wrong) + ' ' + it.why;
    $('fb').className = 'fb ' + (ok ? 'good' : 'bad'); $('fb').hidden = false; $('nx').focus();
  }
  function next() {
    i++; if (i < order.length) return show();
    $('pb').style.width = '100%'; $('opts').hidden = true; $('ask').hidden = true; $('fb').hidden = true;
    var b = Math.max(best(), score); best(b);
    $('et').textContent = U.done + ': ' + score + ' ' + U.of + ' ' + order.length;
    $('eb').textContent = U.best + ': ' + b + ' ' + U.of + ' ' + order.length;
    $('end').hidden = false;
  }
  $('nx').addEventListener('click', next);
  $('ag').addEventListener('click', function () { start(g); });
  document.querySelectorAll('.tab').forEach(function (b) { b.addEventListener('click', function () { start(+b.dataset.g); }); });
  document.addEventListener('keydown', function (ev) {
    if (!answered && (ev.key === '1' || ev.key === '2')) { var o = document.querySelectorAll('.opt')[+ev.key - 1]; if (o) o.click(); }
  });
  start(0);
})();
