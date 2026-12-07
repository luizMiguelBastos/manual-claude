(function () {
  'use strict';
  var d = document;
  d.documentElement.classList.add('js');
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var views = $('.view'), links = $('.links a'), toastEl = d.getElementById('toast'), toastT;
  var menuBtn = d.getElementById('mb');

  // aviso curto: mostra o que aconteceu
  function toast(msg) {
    toastEl.textContent = msg; toastEl.classList.add('on');
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.classList.remove('on'); }, msg.length > 40 ? 3200 : 1800);
  }
  var mainEl = d.getElementById('conteudo');
  function setMenu(o) { d.body.classList.toggle('open', o); menuBtn.setAttribute('aria-expanded', o ? 'true' : 'false'); if (mainEl) mainEl.inert = o; }
  function closeMenu() { setMenu(false); }

  // uma tela por vez
  var current = null;
  function show(id, focus) {
    var el = id && d.getElementById(id), view = el && (el.classList.contains('view') ? el : el.closest('.view'));
    if (!view) { view = current || views[0]; el = view; try { history.replaceState(null, '', '#' + view.id); } catch (e) {} }
    var prev = current, changed = view !== current; current = view;
    if (changed && prev) $('.okc input', prev).forEach(function (c) { if (c.checked) { c.checked = false; c.dispatchEvent(new Event('change')); } });
    views.forEach(function (v) { v.classList.toggle('on', v === view); });
    links.forEach(function (a) { if (a.getAttribute('data-v') === view.id) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    d.title = view.getAttribute('data-title') + ' · Manual de uso do Claude';
    closeMenu();
    if (el === view) { if (changed) window.scrollTo(0, 0); }
    else { el.scrollIntoView(); el.classList.remove('hit'); void el.offsetWidth; el.classList.add('hit'); (function (x) { setTimeout(function () { x.classList.remove('hit'); }, 1900); })(el); }
    if (changed && el === view) { $('.tabs a', view).forEach(function (a, n) { a.classList.toggle('cur', n === 0); }); }
    if (focus) {
      var t = el === view ? (changed ? view.querySelector('h1') : null) : el;
      if (t) { if (!t.hasAttribute('tabindex') && !/^(A|BUTTON|INPUT)$/.test(t.tagName)) t.setAttribute('tabindex', '-1'); t.focus({ preventScroll: true }); }
    }
    try { if (view.id !== 'inicio' && view.id !== 'buscar') localStorage.setItem('manual-ultima', view.id); } catch (e) {}
    return view;
  }
  function dec(t) { try { return decodeURIComponent(t); } catch (e) { return ''; } }
  function route(focus) {
    var raw = location.hash.slice(1), parts = raw.split('?'), id = dec(parts[0]) || 'inicio';
    var view = show(id, focus);
    if (view.id === 'buscar') {
      var m = /(?:^|&)q=([^&]*)/.exec(parts[1] || '');
      if (m) setQ(dec(m[1].replace(/\+/g, ' ')), null);
    }
    if (view.id === 'prompts' && /(?:^|&)f=fav/.test(parts[1] || '')) filt('fav');
  }
  window.addEventListener('hashchange', function () { route(true); });

  // menu no celular
  menuBtn.addEventListener('click', function () { setMenu(!d.body.classList.contains('open')); });
  if (window.matchMedia) { var mq = window.matchMedia('(min-width: 1061px)'); if (mq.addEventListener) mq.addEventListener('change', closeMenu); }
  d.getElementById('ovl').addEventListener('click', closeMenu);
  links.forEach(function (a) { a.addEventListener('click', closeMenu); });
  d.querySelector('.skip').addEventListener('click', function (e) { e.preventDefault(); var h = current && current.querySelector('h1'); if (h) h.focus(); });
  d.getElementById('pr').addEventListener('click', function () { window.print(); });

  // copiar, com retorno visivel
  function copyText(text, btn) {
    function done() {
      toast(text.indexOf('Use só os arquivos, páginas e textos que eu enviar') === 0 ? 'Exemplo copiado. Adapte ao seu jeito antes de colar nas preferências.' : text.indexOf('[') >= 0 ? 'Exemplo copiado. Adapte ao seu caso antes de enviar: troque os [colchetes] e mude o que precisar.' : 'Exemplo copiado. Adapte ao seu caso antes de enviar.');
      if (!btn) return;
      var s = btn.querySelector('span'), old = s.getAttribute('data-t') || s.textContent;
      s.setAttribute('data-t', old); s.textContent = 'Copiado'; btn.classList.add('ok');
      setTimeout(function () { s.textContent = old; btn.classList.remove('ok'); }, 1600);
    }
    function fallback() {
      var t = d.createElement('textarea'); t.value = text; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0'; d.body.appendChild(t); t.select();
      var ok = false; try { ok = d.execCommand('copy'); } catch (e) {}
      d.body.removeChild(t); if (btn) btn.focus();
      if (ok) done(); else toast('Não deu para copiar. Selecione o texto e copie.');
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, fallback); else fallback();
  }
  $('.pcard .cp').forEach(function (b) { b.addEventListener('click', function () { copyText(b.closest('.pcard').querySelector('.pt').textContent.trim(), b); }); });

  // lista de conferencia
  $('.okc').forEach(function (box) {
    var cks = $('input', box), done = box.querySelector('.okd'), tag = box.querySelector('.okn'), clr = box.querySelector('.okr');
    if (!tag || !cks.length) return;
    function st() { var n = cks.filter(function (x) { return x.checked; }).length; tag.textContent = n + ' de ' + cks.length + ' conferidos'; tag.classList.toggle('all', n === cks.length); done.hidden = n < cks.length; if (clr) clr.hidden = n === 0;
      // identidade 10.2 (2): progresso para a barra (.okh::after). A comemoração é só CSS (.okd ao aparecer)
      box.style.setProperty('--p', cks.length ? n / cks.length : 0); }
    if (clr) clr.addEventListener('click', function () { cks.forEach(function (c) { c.checked = false; }); st(); cks[0].focus(); });
    cks.forEach(function (c) { c.addEventListener('change', st); }); st();
  });

  // legenda da tela: mostra a parte correspondente
  $('button.lg').forEach(function (b) {
    var k = b.getAttribute('data-k'), on = function () { $('.scr [data-k="' + k + '"]').forEach(function (e) { e.classList.add('hl'); }); }, off = function () { $('.scr .hl').forEach(function (e) { e.classList.remove('hl'); }); };
    b.addEventListener('mouseenter', on); b.addEventListener('focus', on); b.addEventListener('mouseleave', off); b.addEventListener('blur', off);
    b.addEventListener('click', function () {
      off(); on();
      // identidade 10.2 (5): se a parte acesa estiver fora da tela (celular, legenda embaixo do desenho), rola até o desenho
      var h = d.querySelector('.scr .hl'), r = h && h.getBoundingClientRect();
      if (h && (r.top < 72 || r.bottom > window.innerHeight - 16)) h.closest('.scr').scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
  });

  // filtro da biblioteca
  var lib = d.getElementById('lib'), cnt = d.getElementById('cnt'), lempty = d.getElementById('lempty'), curF = '0';
  function filt(g) {
    var n = 0;
    $('.pcard', lib).forEach(function (c) { var s = g === '0' || (g === 'fav' ? c.querySelector('.fav').getAttribute('aria-pressed') === 'true' : c.getAttribute('data-g') === g); c.style.display = s ? '' : 'none'; if (s) n++; });
    curF = g; lempty.querySelector('p').textContent = g === 'fav' ? 'Você ainda não guardou nenhum exemplo. Clique na estrela de um exemplo para guardar.' : 'Nenhum exemplo neste filtro.';
    $('.fc').forEach(function (b) { var on = b.getAttribute('data-g') === g; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    cnt.textContent = n + (n === 1 ? ' exemplo' : ' exemplos'); lempty.hidden = n > 0;
  }
  $('.fc').forEach(function (b) { b.addEventListener('click', function () { filt(b.getAttribute('data-g')); }); });
  // favoritos: ficam guardados neste navegador
  var favs = {};
  // a chave é o data-k fixo do card (não muda quando o texto muda)
  function favKey(c) { return c.getAttribute('data-k') || ''; }
  try {
    var old = JSON.parse(localStorage.getItem('manual-fav') || '[]'), keys = {}, byText = {};
    $('.pcard[data-k]').forEach(function (c) { keys[c.getAttribute('data-k')] = 1; byText[c.querySelector('.pt').textContent.replace(/\s+/g, ' ').trim()] = c.getAttribute('data-k'); });
    // migração: favorito antigo guardado pelo texto vira a chave do card; se o texto não bater mais, é descartado
    (Array.isArray(old) ? old : []).forEach(function (k) { if (keys[k]) favs[k] = 1; else if (byText[k]) favs[byText[k]] = 1; });
    localStorage.setItem('manual-fav', JSON.stringify(Object.keys(favs)));
  } catch (e) {}
  function paintFav() { $('.pcard').forEach(function (c) { var b = c.querySelector('.fav'), on = !!favs[favKey(c)]; if (!b) return; b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.setAttribute('aria-label', on ? 'Tirar dos favoritos' : 'Guardar nos favoritos'); b.title = on ? 'Tirar dos favoritos' : 'Guardar nos favoritos'; });
    var n = $('.pcard', lib).filter(function (c) { return !!favs[favKey(c)]; }).length, fn = d.getElementById('favn'), fl = d.getElementById('favl');
    if (fn) fn.textContent = n ? n : '';
    if (fl) { fl.hidden = !n; fl.textContent = 'Meus favoritos (' + n + ')'; }
  }
  $('.pcard .fav').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = favKey(b.closest('.pcard'));
      if (favs[k]) { delete favs[k]; toast('Exemplo tirado dos favoritos.'); } else {
        favs[k] = 1; toast('Guardado. Veja em Exemplos de prompt, em Favoritos.');
        // estrela que estoura (a animação fica no CSS: .fav.pop svg)
        b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop'); setTimeout(function () { b.classList.remove('pop'); }, 600);
      }
      try { localStorage.setItem('manual-fav', JSON.stringify(Object.keys(favs))); } catch (e) {}
      paintFav(); if (curF === 'fav') { filt('fav'); if (!b.offsetParent) { var fb = d.querySelector('.fc[data-g="fav"]'); if (fb) fb.focus(); } }
    });
  });
  paintFav();
  filt('0');

  // atalhos do guia: marca a parte que esta na tela
  function spy() {
    var bar = current && current.querySelector('.tabs'); if (!bar) return;
    var tabs = $('a', bar), line = bar.getBoundingClientRect().bottom + 70, best = null, bestTop = -1e9;
    var atEnd = window.innerHeight + window.scrollY >= d.documentElement.scrollHeight - 2;
    tabs.forEach(function (a) {
      var e = d.getElementById(a.getAttribute('href').slice(1)); if (!e) return;
      var t = e.getBoundingClientRect().top, mine = a.getAttribute('href') === location.hash;
      if (t <= line || (atEnd && t < window.innerHeight)) {
        if (t > bestTop + 1 || (Math.abs(t - bestTop) <= 1 && mine) || (atEnd && mine)) {
          if (!(best && atEnd && best.getAttribute('href') === location.hash && !mine)) { best = a; bestTop = t; }
        }
      }
    });
    if (!best) best = tabs[0];
    tabs.forEach(function (a) { var on = a === best; a.classList.toggle('cur', on); if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    // identidade 10.2 (1): quando a barra rola (celular), centraliza a aba ativa
    if (best && best !== bar._cur) {
      bar._cur = best;
      if (bar.scrollWidth > bar.clientWidth) bar.scrollTo({ left: best.offsetLeft - (bar.clientWidth - best.offsetWidth) / 2, behavior: window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    }
  }
  window.addEventListener('scroll', spy, { passive: true }); window.addEventListener('resize', spy);
  window.addEventListener('hashchange', function () { setTimeout(spy, 0); });

  // continuar de onde parou
  function paintCont() {
    try {
      var last = localStorage.getItem('manual-ultima'), lv = last && d.getElementById(last), cont = d.getElementById('cont');
      if (lv && lv.classList.contains('view')) { cont.href = '#' + last; cont.textContent = 'Continuar de onde você parou: ' + lv.getAttribute('data-title'); cont.hidden = false; }
    } catch (e) {}
  }
  paintCont(); window.addEventListener('hashchange', paintCont);

  // ===== busca: uma lista so, usada na barra lateral e na tela Buscar =====
  var idx = [], Q = '', kind = '';
  var inp = d.getElementById('q'), res = d.getElementById('res'), rc = d.getElementById('rc'), rall = d.getElementById('rall');
  var bq = d.getElementById('bq'), bres = d.getElementById('bres'), bcount = d.getElementById('bcount'), bempty = d.getElementById('bempty'), bstart = d.getElementById('bstart'), bkinds = d.getElementById('bkinds'), bclear = d.getElementById('bclear'), hq = d.getElementById('hq');
  var ORDER = { 'Guia': 0, 'Prompt': 1, 'Passo': 2, 'Erro comum': 3, 'Seção': 4 };
  function normCh(c) { return c.toLowerCase().normalize('NFD').charAt(0); }
  function norm(s) { var o = ''; for (var i = 0; i < s.length; i++) o += normCh(s.charAt(i)); return o; }
  function txt(e) { return e ? e.textContent.replace(/\s+/g, ' ').trim() : ''; }
  var seenP = {};
  function add(id, k, title, body, where, extra) { if (!id || !title) return; if (k === 'Prompt') { var key = norm(title); if (seenP[key]) return; seenP[key] = 1; } idx.push({ id: id, kind: k, title: title, body: body, where: where, nt: norm(title), nb: norm(body + ' ' + where + ' ' + (extra || '')) }); }
  views.forEach(function (v) {
    var label = v.getAttribute('data-title'), g = v.id.indexOf('guia-') === 0;
    if (v.id === 'buscar') return;
    add(v.id, g ? 'Guia' : 'Seção', g ? txt(v.querySelector('.name')) : label, txt(v.querySelector('.obj, .shs, .hero p, .skhero p')), g ? label.split(' · ')[0] : '', $('.rule, .use, .fn, .gold h3, .gold p, .bubble, .xbox li, .altb .ct, .altb p', v).map(txt).join(' '));
    if (!g) $('.lbl[id]', v).forEach(function (l) { var nx = l.nextElementSibling; add(l.id, 'Seção', txt(l), nx && /lead2/.test(nx.className) ? txt(nx) : '', label, nx ? txt(nx) : ''); });
    $('.gloss > div', v).forEach(function (x) { add(x.id, 'Seção', txt(x.querySelector('dt')), txt(x.querySelector('dd')), 'Palavras'); });
    $('.okc[id]', v).forEach(function (x) { add(x.id, 'Seção', 'Como conferir', $('.ck span, li', x).map(txt).join(' '), label); });
    if (v.id === 'prompts') return;
    $('.pcard', v).forEach(function (c) { add(c.id, 'Prompt', txt(c.querySelector('.pt')), txt(c.querySelector('.pl')), label); });
    $('ol.tl.big li', v).forEach(function (li) { add(li.id, 'Passo', txt(li.querySelector('b')), txt(li.querySelector('span')), label); });
    $('.er', v).forEach(function (e) { add(e.id, 'Erro comum', txt(e.querySelector('b')), txt(e.querySelector('span')), label); });
  });
  var STOP = {}; 'o a os as um uma uns umas de do da dos das e em no na nos nas que eu me meu minha para pra por com como quero preciso posso fazer faco tem ter ao'.split(' ').forEach(function (w) { STOP[w] = 1; });
  function find(q) {
    var all = norm(q.trim()).split(/\s+/).filter(Boolean).map(function (w) { return w.replace(/^emails?$/, 'e-mail'); });
    if (!all.length || all.join('').length < 2) return null;
    var words = all.filter(function (w) { return !STOP[w] && (w.length > 1 || /\d/.test(w)); }); if (!words.length) words = all;
    function has(i, w) { return i.nt.indexOf(w) >= 0 || i.nb.indexOf(w) >= 0; }
    var loose = false, out = idx.filter(function (i) { return words.every(function (w) { return has(i, w); }); });
    if (!out.length) {
      // sem resultado exato: aceita parte das palavras e o comeco delas (crio = criar)
      var stems = words.filter(function (w) { return w.length > 2; }).map(function (w) { return w.length > 4 ? w.slice(0, w.length - 2) : w.length === 4 ? w.slice(0, 3) : w; });
      out = idx.filter(function (i) { return stems.some(function (w) { return has(i, w); }); });
      if (out.length) { loose = true; out.forEach(function (i) { var n = 0, t = 0; stems.forEach(function (w) { if (has(i, w)) n++; if (i.nt.indexOf(w) >= 0) t++; }); i.score = -n * 100 - t * 20 + ORDER[i.kind]; }); out.sort(function (a, b) { return a.score - b.score; }); return { words: stems, items: out.slice(0, 30), loose: true }; }
    }
    out.forEach(function (i) { i.score = (words.every(function (w) { return i.nt.indexOf(w) >= 0; }) ? 0 : 10) + ORDER[i.kind]; });
    out.sort(function (a, b) { return a.score - b.score; });
    return { words: words, items: out, loose: loose };
  }
  // marca o trecho encontrado, sem diferenciar acento
  function mark(text, words) {
    var n = norm(text), hit = [], i;
    words.forEach(function (w) { var p = n.indexOf(w); while (p >= 0) { for (i = p; i < p + w.length; i++) hit[i] = 1; p = n.indexOf(w, p + 1); } });
    var frag = d.createDocumentFragment(), buf = '', on = false;
    function flush() { if (!buf) return; if (on) { var m = d.createElement('mark'); m.textContent = buf; frag.appendChild(m); } else frag.appendChild(d.createTextNode(buf)); buf = ''; }
    for (i = 0; i < text.length; i++) { if (!!hit[i] !== on) { flush(); on = !!hit[i]; } buf += text.charAt(i); }
    flush(); return frag;
  }
  function plural(n, a, b) { return n + ' ' + (n === 1 ? a : b); }
  function go(id) { if (!id) return; if (location.hash === '#' + id) show(id, true); else location.hash = '#' + id; }
  function renderSide(r) {
    res.innerHTML = ''; rall.hidden = true;
    if (!r || (current && current.id === 'buscar')) { rc.textContent = ''; return; }
    rc.textContent = r.items.length ? plural(r.items.length, 'resultado', 'resultados') : 'Nada encontrado. Tente outra palavra.';
    r.items.slice(0, 5).forEach(function (h) {
      var a = d.createElement('a'), s = d.createElement('small'), t = d.createElement('span');
      a.href = '#' + h.id; s.textContent = h.kind + (h.where ? ' · ' + h.where : ''); t.appendChild(mark(h.title.length > 80 ? h.title.slice(0, 78) + '…' : h.title, r.words));
      a.appendChild(s); a.appendChild(t);
      a.addEventListener('click', function (e) { e.preventDefault(); go(h.id); });
      res.appendChild(a);
    });
    if (r.items.length) { rall.hidden = false; rall.textContent = r.items.length > 5 ? 'Ver os ' + r.items.length + ' resultados' : 'Abrir na tela de busca'; }
  }
  function renderPage(r) {
    bres.innerHTML = ''; bclear.hidden = !Q;
    var bmust = d.getElementById('bmust');
    if (!r) { bcount.textContent = ''; bempty.hidden = true; bstart.hidden = false; bkinds.hidden = true; if (bmust) bmust.hidden = true; return; }
    bstart.hidden = r.items.length > 0; if (bmust) bmust.hidden = !r.items.length;
    var counts = {}; r.items.forEach(function (i) { counts[i.kind] = (counts[i.kind] || 0) + 1; });
    if (kind && !counts[kind]) kind = '';
    $('.kf', bkinds).forEach(function (b) {
      var k = b.getAttribute('data-k'), n = k ? (counts[k] || 0) : r.items.length;
      b.querySelector('i').textContent = n; b.hidden = !!k && !n; b.classList.toggle('on', k === kind); b.setAttribute('aria-pressed', k === kind ? 'true' : 'false');
    });
    bkinds.hidden = !r.items.length;
    var list = r.items.filter(function (i) { return !kind || i.kind === kind; });
    bcount.textContent = r.items.length ? (r.loose ? 'Nenhum resultado com todas as palavras. Resultados parecidos: ' + list.length : plural(list.length, 'resultado', 'resultados') + ' para “' + Q.trim() + '”') : 'Nada encontrado para “' + Q.trim() + '”';
    bempty.hidden = r.items.length > 0;
    list.slice(0, 60).forEach(function (h) {
      var c = d.createElement('div'); c.className = 'rcard k-' + ORDER[h.kind];
      var top = d.createElement('div'); top.className = 'rtop';
      var k = d.createElement('span'); k.className = 'rk'; k.textContent = h.kind; top.appendChild(k);
      if (h.where) { var w = d.createElement('span'); w.className = 'rw'; w.textContent = h.where; top.appendChild(w); }
      var a = d.createElement('a'); a.className = 'rt' + (h.kind === 'Prompt' ? ' mono' : ''); a.href = '#' + h.id; a.appendChild(mark(h.title, r.words));
      a.addEventListener('click', function (e) { e.preventDefault(); go(h.id); });
      c.appendChild(top); c.appendChild(a);
      if (h.body && h.kind !== 'Prompt') { var p = d.createElement('p'); p.className = 'rsn'; p.appendChild(mark(h.body, r.words)); c.appendChild(p); }
      var act = d.createElement('div'); act.className = 'ract';
      if (h.kind === 'Prompt') {
        var b = d.createElement('button'); b.type = 'button'; b.className = 'cp'; b.innerHTML = '<svg class="i ci" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 9h10v11H9z M5 15V4h10"/></svg><span>Copiar</span>';
        b.addEventListener('click', function () { copyText(h.title, b); }); act.appendChild(b);
      }
      var o = d.createElement('a'); o.className = 'ropen'; o.href = '#' + h.id; o.textContent = h.kind === 'Guia' || h.kind === 'Seção' ? 'Abrir' : 'Ver no guia';
      o.addEventListener('click', function (e) { e.preventDefault(); go(h.id); }); act.appendChild(o);
      c.appendChild(act); bres.appendChild(c);
    });
    if (list.length > 60) { var more = d.createElement('p'); more.className = 'rsn'; more.textContent = 'Mostrando os 60 primeiros. Digite mais uma palavra para afinar.'; bres.appendChild(more); }
  }
  function setQ(v, src) {
    Q = v;
    [inp, bq, hq].forEach(function (i) { if (i && i !== src && i.value !== v) i.value = v; });
    var r = find(Q); renderSide(r); renderPage(r);
    if (current && current.id === 'buscar') { try { history.replaceState(null, '', Q.trim() ? '#buscar?q=' + encodeURIComponent(Q.trim()) : '#buscar'); } catch (e) {} }
  }
  function openSearch(focus) { if (!current || current.id !== 'buscar') location.hash = Q.trim() ? '#buscar?q=' + encodeURIComponent(Q.trim()) : '#buscar'; if (focus) setTimeout(function () { bq.focus(); bq.setSelectionRange(bq.value.length, bq.value.length); }, 60); }
  inp.addEventListener('input', function () { kind = ''; setQ(inp.value, inp); });
  bq.addEventListener('input', function () { kind = ''; setQ(bq.value, bq); });
  inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); openSearch(true); } });
  rall.addEventListener('click', function (e) { e.preventDefault(); openSearch(true); });
  bclear.addEventListener('click', function () { setQ('', null); bq.focus(); });
  d.getElementById('hs').addEventListener('submit', function (e) { e.preventDefault(); setQ(hq.value, hq); openSearch(true); });
  $('.sg').forEach(function (b) { b.addEventListener('click', function () { kind = ''; setQ(b.getAttribute('data-q'), null); bq.focus(); }); });
  $('.kf', bkinds).forEach(function (b) { b.addEventListener('click', function () { kind = b.getAttribute('data-k'); renderPage(find(Q)); }); });
  d.addEventListener('keydown', function (e) {
    var t = d.activeElement, typing = t && /INPUT|TEXTAREA|SELECT/.test(t.tagName);
    if (e.key === '/' && !typing && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); openSearch(true); }
    if (e.key === 'Escape') { if (d.body.classList.contains('open')) { closeMenu(); menuBtn.focus(); } else if (Q && (t === inp || t === bq || t === hq)) setQ('', null); }
  });

  // voltar ao topo
  var tt = d.getElementById('totop');
  var lastY = 0;
  // aparece so ao rolar para cima, para nao cobrir o que a pessoa esta lendo
  function onScroll() { var y = window.scrollY; tt.hidden = y < 700 || y > lastY; lastY = y; }
  window.addEventListener('scroll', onScroll, { passive: true });
  tt.addEventListener('click', function () { window.scrollTo(0, 0); var h = current && current.querySelector('h1'); if (h) h.focus({ preventScroll: true }); });

  route(false); onScroll(); spy();
  // tema: escuro por padrão; a escolha fica guardada neste navegador
  var thm = d.getElementById('thm'), root = d.documentElement, meta = d.querySelector('meta[name="theme-color"]');
  function paintTheme() {
    var dark = root.getAttribute('data-theme') !== 'light';
    if (thm) { thm.setAttribute('aria-pressed', dark ? 'true' : 'false'); thm.setAttribute('aria-label', dark ? 'Tema escuro ligado. Mudar para o tema claro' : 'Tema claro ligado. Mudar para o tema escuro'); }
    if (meta) meta.setAttribute('content', dark ? '#1B1A17' : '#FAF9F5');
  }
  if (thm) thm.addEventListener('click', function () {
    var next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('manual-tema', next); } catch (e) {}
    paintTheme(); toast(next === 'dark' ? 'Tema escuro ligado.' : 'Tema claro ligado.');
  });
  paintTheme();
  // "Qual prompt é melhor?": um clique por pergunta, mostra a certa e o porquê
  $('.qz').forEach(function (q) {
    var ok = q.getAttribute('data-ok'), w = q.querySelector('.qw');
    $('.qo', q).forEach(function (b) {
      b.addEventListener('click', function () {
        if (q.classList.contains('done')) return;
        var hit = b.getAttribute('data-i') === ok;
        q.classList.add('done');
        $('.qo', q).forEach(function (o) { o.disabled = true; if (o.getAttribute('data-i') === ok) o.classList.add('ok'); });
        if (!hit) b.classList.add('no');
        w.querySelector('b').textContent = hit ? 'Isso!' : 'O melhor é o ' + 'AB'.charAt(+ok) + '.';
        w.hidden = false;
      });
    });
  });
})();

/* revelar ao rolar (identidade, parte 9.3): seguro por padrão.
   Sem JS, sem IntersectionObserver ou com movimento reduzido, nada fica escondido.
   Os filhos diretos de cada container entram com fade + 12 px na primeira vez que ele aparece.
   Uma seção pode pedir o efeito para outro container pondo data-rv no HTML. */
(function () {
  var RM = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (RM || !('IntersectionObserver' in window)) return;
  var els = Array.prototype.slice.call(document.querySelectorAll('.goals, .path, .flow, .pgrid:not(#lib), .rules, .gloss, .skgrid, .more, .gflow, [data-rv]'));
  if (!els.length) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  els.forEach(function (el) { el.classList.add('rvx'); io.observe(el); });
  document.documentElement.classList.add('rv');
  // rede de segurança: o que já devia ter aparecido (na tela ou acima dela) aparece de vez
  function net() {
    els.forEach(function (el) {
      if (el.classList.contains('in')) return;
      var r = el.getBoundingClientRect();
      if (r.height && r.top < window.innerHeight) { el.classList.add('in'); io.unobserve(el); }
    });
  }
  setTimeout(net, 2500);
  window.addEventListener('hashchange', function () { setTimeout(net, 1500); });
  window.addEventListener('beforeprint', function () { els.forEach(function (el) { el.classList.add('in'); }); });
})();

/* Fio de luz (tema escuro): cada card recebe data-sh = canto mais vazio (br, tr, bl, tl).
   Mede onde há texto, botão, ícone ou caixa dentro do card e escolhe o canto com menos coisa. */
(function () {
  var SEL = '.hero,.band,.sh,.skhero,.gold,.mel-d,.vsb.good,.anat';
  var Q = 30, Q2 = 120, Q3 = 260, PAD = 0, ORDER = ['br', 'tr', 'bl', 'tl'];
  function boxes(el) {
    var out = [], w = document.createTreeWalker(el, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT), n, rg = document.createRange();
    while ((n = w.nextNode())) {
      if (n.nodeType === 3) {
        if (!n.nodeValue.trim()) continue;
        rg.selectNodeContents(n);
        Array.prototype.push.apply(out, rg.getClientRects());
      } else {
        var cs = getComputedStyle(n);
        if (cs.display === 'none' || cs.visibility === 'hidden') { continue; }
        var b = n.getBoundingClientRect();
        if (/^(IMG|SVG|svg|BUTTON|INPUT|TEXTAREA|VIDEO|CANVAS)$/.test(n.tagName) ||
            (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && cs.backgroundColor !== 'transparent') ||
            cs.backgroundImage !== 'none') {
          out.push(b);
        } else {
          /* só borda (ex.: linha divisória): conta só a linha, não a caixa inteira */
          var t = parseFloat(cs.borderTopWidth), bo = parseFloat(cs.borderBottomWidth), l = parseFloat(cs.borderLeftWidth), r = parseFloat(cs.borderRightWidth);
          if (t > 0 && bo > 0 && l > 0 && r > 0) out.push(b);
          else {
            if (t > 0) out.push({ left: b.left, right: b.right, top: b.top, bottom: b.top + t });
            if (bo > 0) out.push({ left: b.left, right: b.right, top: b.bottom - bo, bottom: b.bottom });
            if (l > 0) out.push({ left: b.left, right: b.left + l, top: b.top, bottom: b.bottom });
            if (r > 0) out.push({ left: b.right - r, right: b.right, top: b.top, bottom: b.bottom });
          }
        }
      }
    }
    /* setas e ícones feitos com ::before/::after (ex.: a seta dos cards "Mais") */
    [el].concat(Array.prototype.slice.call(el.querySelectorAll('*'))).forEach(function (n) {
      ['::before', '::after'].forEach(function (ps) {
        var c = getComputedStyle(n, ps);
        if (c.content === 'none' || c.display === 'none' || c.position !== 'absolute') return;
        var w = parseFloat(c.width), h = parseFloat(c.height);
        if (!(w > 0 && h > 0)) return;
        var b = n.getBoundingClientRect(), bl = parseFloat(getComputedStyle(n).borderLeftWidth) || 0, bt = parseFloat(getComputedStyle(n).borderTopWidth) || 0;
        var L = c.left !== 'auto' ? b.left + bl + parseFloat(c.left) : b.right - bl - parseFloat(c.right) - w;
        var T = c.top !== 'auto' ? b.top + bt + parseFloat(c.top) : b.bottom - bt - parseFloat(c.bottom) - h;
        if (isNaN(L) || isNaN(T)) return;
        var er = el.getBoundingClientRect();
        if (w * h > er.width * er.height * 0.4) return; /* fundo decorativo grande não conta */
        out.push({ left: L, top: T, right: L + w, bottom: T + h });
      });
    });
    return out;
  }
  function area(bx, k, q) {
    var x = k.charAt(1) === 'r' ? R.right - PAD - q : R.left + PAD, y = k.charAt(0) === 'b' ? R.bottom - PAD - q : R.top + PAD, s = 0;
    bx.forEach(function (b) {
      var ow = Math.min(x + q, b.right) - Math.max(x, b.left), oh = Math.min(y + q, b.bottom) - Math.max(y, b.top);
      if (ow > 0 && oh > 0) s += ow * oh;
    });
    return s;
  }
  var R;
  function pick(el) {
    var r = R = el.getBoundingClientRect();
    if (!r.width || !r.height) return;
    var bx = boxes(el), best = 'br', min = null;
    /* compara o canto de perto, depois uma área média e uma grande em volta (desempate) */
    ORDER.forEach(function (k) {
      var s = [area(bx, k, Q), area(bx, k, Q2), area(bx, k, Q3)];
      for (var i = 0; i < 3 && min; i++) { if (s[i] < min[i] - 1) break; if (s[i] > min[i] + 1) return; }
      if (min && i === 3) return;
      min = s; best = k;
    });
    /* nenhum canto livre: sem fio de luz, para não ficar em cima do conteúdo */
    el.setAttribute('data-sh', min && min[0] > 150 ? 'none' : best);
    /* raio do canto do card, para o fio acompanhar a curva */
    var rad = parseFloat(getComputedStyle(el).borderTopLeftRadius) || 16;
    el.setAttribute('data-shr', rad >= 28 ? '32' : rad >= 20 ? '24' : '16');
  }
  var t;
  function run() { clearTimeout(t); t = setTimeout(function () { document.querySelectorAll(SEL).forEach(pick); }, 80); }
  window.addEventListener('load', run);
  window.addEventListener('hashchange', run);
  window.addEventListener('resize', run);
  document.addEventListener('click', run);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(run);
  run();
})();
