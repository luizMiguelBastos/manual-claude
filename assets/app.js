(function () {
  'use strict';
  var d = document;
  d.documentElement.classList.add('js');
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var views = $('.view'), links = $('.links a'), toastEl = d.getElementById('toast'), toastT;

  // aviso curto: mostra o que aconteceu
  function toast(msg) {
    toastEl.textContent = msg; toastEl.classList.add('on');
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.classList.remove('on'); }, 1800);
  }

  // uma tela por vez
  function show(id, focus) {
    var el = d.getElementById(id), view = el && (el.classList.contains('view') ? el : el.closest('.view'));
    if (!view) { view = views[0]; el = view; }
    views.forEach(function (v) { v.classList.toggle('on', v === view); });
    links.forEach(function (a) { if (a.getAttribute('data-v') === view.id) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    d.title = view.getAttribute('data-title') + ' · Manual de uso do Claude';
    d.body.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false');
    if (el === view) { window.scrollTo(0, 0); } else { el.scrollIntoView(); el.classList.remove('hit'); void el.offsetWidth; el.classList.add('hit'); }
    if (focus) { var h = view.querySelector('h1'); if (h) h.focus({ preventScroll: true }); }
  }
  function route(focus) { show(location.hash.slice(1) || 'inicio', focus); }
  window.addEventListener('hashchange', function () { route(true); });

  // menu no celular
  var menuBtn = d.getElementById('mb');
  menuBtn.addEventListener('click', function () { var o = d.body.classList.toggle('open'); menuBtn.setAttribute('aria-expanded', o ? 'true' : 'false'); });
  d.getElementById('ovl').addEventListener('click', function () { d.body.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); });
  d.getElementById('pr').addEventListener('click', function () { window.print(); });

  // copiar, com retorno visivel
  function copyText(text, btn) {
    function done() {
      toast('Prompt copiado. Cole no Claude.');
      if (!btn) return;
      var s = btn.querySelector('span'), old = s.textContent; s.textContent = 'Copiado'; btn.classList.add('ok');
      setTimeout(function () { s.textContent = old; btn.classList.remove('ok'); }, 1600);
    }
    function fallback() {
      var t = d.createElement('textarea'); t.value = text; t.style.position = 'fixed'; t.style.opacity = '0'; d.body.appendChild(t); t.select();
      try { d.execCommand('copy'); done(); } catch (e) { toast('Não deu para copiar. Selecione o texto e copie.'); }
      d.body.removeChild(t);
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, fallback); else fallback();
  }
  $('.pcard .cp').forEach(function (b) { b.addEventListener('click', function () { copyText(b.parentNode.querySelector('.pt').textContent.trim(), b); }); });

  // montador de prompt
  $('.bld').forEach(function (bld) {
    var slots = $('.sl', bld), inputs = $('input', bld), out = bld.querySelector('.bp');
    function upd() {
      slots.forEach(function (s) {
        var v = inputs[+s.getAttribute('data-i')].value.trim();
        s.textContent = v || s.getAttribute('data-ex'); s.classList.toggle('ex', !v);
      });
    }
    inputs.forEach(function (i) { i.addEventListener('input', upd); });
    bld.querySelector('.cp').addEventListener('click', function () { copyText(out.textContent.replace(/\s+/g, ' ').trim(), this); });
    bld.querySelector('.rs').addEventListener('click', function () { inputs.forEach(function (i) { i.value = ''; }); upd(); inputs[0].focus(); toast('Campos limpos.'); });
    upd();
  });

  // lista de conferencia
  $('.okc').forEach(function (box) {
    var cks = $('input', box), done = box.querySelector('.okd');
    cks.forEach(function (c) { c.addEventListener('change', function () { done.hidden = !cks.every(function (x) { return x.checked; }); }); });
  });

  // legenda da tela: mostra a parte correspondente
  $('button.lg').forEach(function (b) {
    var k = b.getAttribute('data-k'), on = function () { $('.rs [data-k="' + k + '"]').forEach(function (e) { e.classList.add('hl'); }); }, off = function () { $('.rs .hl').forEach(function (e) { e.classList.remove('hl'); }); };
    b.addEventListener('mouseenter', on); b.addEventListener('focus', on); b.addEventListener('mouseleave', off); b.addEventListener('blur', off);
    b.addEventListener('click', function () { off(); on(); });
  });

  // filtro da biblioteca
  var lib = d.getElementById('lib'), cnt = d.getElementById('cnt'), lempty = d.getElementById('lempty');
  function filt(g) {
    var n = 0;
    $('.pcard', lib).forEach(function (c) { var s = g === '0' || c.getAttribute('data-g') === g; c.style.display = s ? '' : 'none'; if (s) n++; });
    $('.fc').forEach(function (b) { var on = b.getAttribute('data-g') === g; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    cnt.textContent = n + (n === 1 ? ' prompt' : ' prompts'); lempty.hidden = n > 0;
  }
  $('.fc').forEach(function (b) { b.addEventListener('click', function () { filt(b.getAttribute('data-g')); }); });
  filt('0');

  // busca
  var idx = [], inp = d.getElementById('q'), res = d.getElementById('res'), rc = d.getElementById('rc');
  function norm(s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  views.forEach(function (v) { idx.push({ id: v.id, kind: v.id.indexOf('guia-') === 0 ? 'Guia' : 'Seção', title: v.getAttribute('data-title'), text: norm(v.getAttribute('data-title') + ' ' + v.textContent) }); });
  $('.view:not(#prompts) .pcard').forEach(function (c) { idx.push({ id: c.id, kind: 'Prompt', title: c.querySelector('.pt').textContent, text: norm(c.textContent) }); });
  function search() {
    var v = norm(inp.value.trim()); res.innerHTML = '';
    if (v.length < 2) { rc.textContent = ''; return; }
    var words = v.split(/\s+/), all = idx.filter(function (i) { return words.every(function (w) { return i.text.indexOf(w) >= 0; }); }), hits = all.slice(0, 8);
    rc.textContent = all.length ? all.length + (all.length === 1 ? ' resultado' : ' resultados') + (all.length > 8 ? '. Mostrando 8.' : '') : 'Nada encontrado. Tente outra palavra.';
    hits.forEach(function (h) {
      var a = d.createElement('a'); a.href = '#' + h.id; a.innerHTML = '<small></small><span></span>';
      a.firstChild.textContent = h.kind; a.lastChild.textContent = h.title.length > 90 ? h.title.slice(0, 88) + '…' : h.title;
      a.addEventListener('click', function () { if (location.hash === '#' + h.id) show(h.id, true); });
      res.appendChild(a);
    });
  }
  inp.addEventListener('input', search);
  inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { var f = res.querySelector('a'); if (f) { e.preventDefault(); f.click(); location.hash = f.getAttribute('href'); } } });
  d.addEventListener('keydown', function (e) {
    if (e.key === '/' && !/INPUT|TEXTAREA/.test(d.activeElement.tagName)) { e.preventDefault(); d.body.classList.add('open'); inp.focus(); }
    if (e.key === 'Escape') { if (inp.value) { inp.value = ''; search(); } d.body.classList.remove('open'); }
  });

  // voltar ao topo
  var tt = d.getElementById('totop');
  window.addEventListener('scroll', function () { tt.hidden = window.scrollY < 700; }, { passive: true });
  tt.addEventListener('click', function () { window.scrollTo(0, 0); });

  route(false);
})();
