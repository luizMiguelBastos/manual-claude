/* Guia em video do manual: cenas animadas com o mascote do Claude. A narracao (assets/tour/N.mp3) e opcional. */
(function () {
  'use strict';
  var d = document, dlg = d.getElementById('tour'), open = d.getElementById('tourb');
  if (!dlg || !open || !dlg.showModal) { if (open) open.hidden = true; return; }
  var stage = dlg.querySelector('.tstage'), vis = dlg.querySelector('.tvis'), say = dlg.querySelector('.tsay p'), bar = dlg.querySelector('.tbar');
  var bPlay = dlg.querySelector('.tplay'), bPrev = dlg.querySelector('.tprev'), bNext = dlg.querySelector('.tnext'), bClose = dlg.querySelector('.tclose'), cnt = dlg.querySelector('.tcnt');
  var clawd = (d.querySelector('svg.clawd') || {}).outerHTML || '', spark = (d.querySelector('.brand svg') || {}).outerHTML || '';
  dlg.querySelector('.tmasc').innerHTML = clawd;
  function p(i, cls, html, g) { return '<div class="tp ' + cls + '" style="--i:' + i + '"' + (g ? ' data-g="' + g + '"' : '') + '>' + html + '</div>'; }
  /* só visual: as cenas reaproveitam os ícones da própria página (mesmo ícone e mesma cor dos guias, do Início e das abas) */
  function cp(el) { return el ? el.outerHTML : ''; }
  function gbd(i) { var g = d.querySelectorAll('#inicio .goals .goal')[i]; return cp(g && g.querySelector('.bd')); }
  function mbd(h) { var a = d.querySelector('#inicio .more a[href="#' + h + '"]'); return { bd: cp(a && a.querySelector('.bd')), g: (a && a.getAttribute('data-g')) || { skills: 'sk', aprender: 'ap' }[h] || '' }; }
  function obd(k) { var s = d.querySelectorAll('#regra-de-ouro .gs')[k]; return cp(s && s.querySelector('.bd')); }
  function tico(h) { return cp(d.querySelector('#guia-1 .tabs a[href="#' + h + '-1"] svg')); }
  var CUR = '<span class="tcur"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5.5 3.2v15.6l4.1-3.9 2.7 6.1 2.9-1.3-2.7-6h5.8z"/></svg></span>';
  var G = ['Planilhas', 'Comparar planilhas', 'PDF e imagem', 'Modelo Word', 'E-mail', 'Cowork', 'Claude in Chrome'];
  var S = [
    { say: 'Oi! Eu sou o Claude. Em menos de dois minutos, eu mostro como usar este manual.',
      html: '<div class="t1">' + p(0, 'tspark', spark) + p(1, 'teye', 'Remo Polímeros · Manual interno') + p(2, 'th1', 'Manual de uso do Claude') + p(3, 'tsub', 'Regras, passos e exemplos de prompt para as tarefas do dia a dia.') + '</div>' },
    { say: 'O manual ajuda você a usar o Claude no trabalho. São sete guias, de planilhas e PDFs a e-mails, pastas de arquivos e sites.',
      html: '<div class="t2">' + G.map(function (g, i) { return p(i, 'tg', gbd(i) + '<i>' + (i + 1) + '</i><b>' + g + '</b>', i + 1); }).join('') + '</div>' },
    { say: 'Antes de tudo, a regra de ouro. O Claude prepara. Você confere, e você decide. Sempre.',
      html: '<div class="t3">' + p(0, 'tgt', 'Regra de ouro') + '<div class="tgf">' + p(1, 'tgs', obd(0) + '<small>O Claude</small><b>prepara</b>') + p(2, 'tar', '→') + p(3, 'tgs on', obd(1) + '<em>Obrigatório</em><small>Você</small><b>confere</b>') + p(4, 'tar', '→') + p(5, 'tgs on', obd(2) + '<em>Obrigatório</em><small>Você</small><b>decide</b>') + '</div></div>' },
    { say: 'Comece pelo Início. Escolha o que você quer fazer, e o manual abre o guia daquela tarefa.',
      html: '<div class="t4"><div class="tcol">' + p(0, 'tgoal hot', gbd(0) + '<i>1</i><b>Tenho uma planilha</b>', 1) + p(1, 'tgoal', gbd(2) + '<i>3</i><b>Tenho um PDF ou uma foto</b>', 3) + p(2, 'tgoal', gbd(4) + '<i>5</i><b>Preciso escrever um e-mail</b>', 5) + CUR + '</div>' + p(5, 'tar big', '→') + p(6, 'tband', gbd(0) + '<small>Guia 1</small><b>Planilhas: analisar, criar fórmula e gerar .xlsx</b>', 1) + '</div>' },
    { say: 'Todo guia segue a mesma ordem: como funciona, passo a passo, exemplos de prompt, como conferir e erros comuns.',
      html: '<div class="t5">' + ['Como funciona', 'Passo a passo', 'Exemplos de prompt', 'Conferir', 'Erros comuns'].map(function (t, i) { return p(i * 2, 'ttab' + (i === 3 ? ' ck' : ''), tico(['funciona', 'passos', 'prompts', 'conferir', 'erros'][i]) + t); }).join('') + '</div>' },
    { say: 'Cada guia traz exemplos de prompt. Clique em Copiar, cole no Claude, troque o que está entre colchetes e ajuste ao seu caso. A estrela guarda o exemplo nos seus favoritos.',
      html: '<div class="t6">' + p(0, 'tcard', '<small>Escrever</small><p>Escreva um e-mail <u>[formal]</u> para <u>[quem]</u> informando <u>[o quê]</u>, em até <u>[6]</u> linhas.</p><div class="tact"><span class="tcp"><span class="a">Copiar</span><span class="b">Copiado</span></span><span class="tstar">★</span></div>', 5) + p(9, 'ttoast', 'Exemplo copiado. Troque os [colchetes] e ajuste ao seu caso antes de enviar.') + '</div>' },
    { say: 'Não achou o que precisa? Use a busca. Digite uma palavra, como planilha.',
      html: '<div class="t7">' + p(0, 'tfield', '<span class="ttype">planilha</span>') + p(6, 'tres', '<small>Guia</small>Planilhas: analisar, criar fórmula e gerar .xlsx') + p(7, 'tres', '<small>Prompt</small>Explique o que tem nesta planilha.') + p(8, 'tres', '<small>Passo</small>Anexe a planilha') + '</div>' },
    { say: 'Tem mais: os Primeiros passos, para quem nunca abriu o Claude. As Skills, para tarefas que se repetem. E o Aprender sozinho.',
      html: '<div class="t8">' + [['primeiros', '<b>Primeiros passos</b>A tela, o prompt e o ajuste da resposta.'], ['skills', '<b>Skills</b>Instruções prontas para tarefas que se repetem.'], ['aprender', '<b>Aprender sozinho</b>Perguntas para fazer ao próprio Claude.']].map(function (t, i) { var m = mbd(t[0]); return p(i * 3, 'ttile', m.bd + t[1], m.g); }).join('') + '</div>' },
    { say: 'E lembre: confira sempre o resultado. Agora é com você. Escolha uma tarefa e comece!',
      html: '<div class="t9">' + p(0, 'tbig', clawd) + p(1, 'th1', 'Confira sempre o resultado.') + p(3, 'tgo', '<button type="button" class="tstart">Escolher uma tarefa</button>') + '</div>' }
  ];
  S.forEach(function (s, i) { s.dur = Math.max(5, s.say.split(/\s+/).length * 0.42 + 1.6) * 1000; var b = d.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', 'Ir para a parte ' + (i + 1)); b.innerHTML = '<i></i>'; b.addEventListener('click', function () { go(i, true); }); bar.appendChild(b); });
  var cur = -1, playing = false, timer = null, audio = null, t0 = 0, left = 0;
  function fit() { stage.style.fontSize = (innerWidth <= 700 ? Math.min(stage.clientWidth / 30, stage.clientHeight / 42) : stage.clientWidth / 64) + 'px'; }
  function stop() { clearTimeout(timer); timer = null; if (audio) { audio.onended = audio.onerror = null; audio.pause(); audio = null; } }
  function paint() {
    bPlay.textContent = playing ? 'Pausar' : (cur === S.length - 1 ? 'Ver de novo' : 'Continuar');
    stage.classList.toggle('paused', !playing);
    cnt.textContent = (cur + 1) + ' de ' + S.length;
    Array.prototype.forEach.call(bar.children, function (b, i) { b.className = i < cur ? 'done' : i === cur ? 'now' : ''; b.firstChild.style.animationDuration = S[i].dur + 'ms'; });
  }
  function run(ms) {
    stop(); left = ms; t0 = Date.now();
    var s = S[cur], fresh = ms === s.dur, fell = false;
    function timed() { if (fell) return; fell = true; timer = setTimeout(end, left); }
    if (fresh) {
      try {
        audio = new Audio('assets/tour/' + (cur + 1) + '.mp3');
        audio.onended = function () { timer = setTimeout(end, 500); };
        audio.onloadedmetadata = function () { if (isFinite(audio.duration)) bar.children[cur].firstChild.style.animationDuration = (audio.duration * 1000 + 500) + 'ms'; };
        audio.onerror = timed;
        var pr = audio.play(); if (pr && pr.catch) pr.catch(timed);
      } catch (e) { timed(); }
    } else timed();
  }
  function end() { if (cur < S.length - 1) go(cur + 1, true); else { playing = false; paint(); } }
  function go(i, play) {
    stop(); cur = Math.max(0, Math.min(S.length - 1, i)); playing = play;
    vis.innerHTML = S[cur].html; say.textContent = S[cur].say;
    stage.classList.toggle('last', cur === S.length - 1);
    stage.classList.remove('go'); void stage.offsetWidth; stage.classList.add('go');
    var st = vis.querySelector('.tstart'); if (st) st.addEventListener('click', function () { dlg.close(); location.hash = '#guias'; });
    paint(); if (play) run(S[cur].dur);
  }
  bPlay.addEventListener('click', function () {
    if (playing) { playing = false; left = Math.max(800, left - (Date.now() - t0)); if (audio) audio.pause(); clearTimeout(timer); paint(); }
    else if (cur === S.length - 1 && !timer && !audio) go(0, true);
    else { playing = true; paint(); if (audio) { audio.play(); } else { t0 = Date.now(); timer = setTimeout(end, left || S[cur].dur); } }
  });
  bPrev.addEventListener('click', function () { go(cur - 1, true); });
  bNext.addEventListener('click', function () { go(cur + 1, true); });
  bClose.addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('close', function () { stop(); playing = false; open.focus(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') go(cur + 1, true); if (e.key === 'ArrowLeft') go(cur - 1, true); });
  window.addEventListener('resize', fit);
  open.addEventListener('click', function () { dlg.showModal(); fit(); go(0, true); bPlay.focus(); });
})();
