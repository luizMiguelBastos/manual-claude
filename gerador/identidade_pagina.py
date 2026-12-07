"""Gera identidade.html: a página de exemplos da identidade visual "Papel e Pixel".

Usa o mesmo assets/style.css do site. Os componentes são copiados do index.html já gerado,
então a página mostra sempre os componentes reais, com os textos do próprio manual.
As cores, tamanhos, espaços, raios e sombras são lidos de identidade-base.css (bloco :root).

Uso: python gerador/identidade_pagina.py .   (o site2.py já chama no fim)
"""
import html, os, re, sys

GD = os.path.dirname(os.path.abspath(__file__))


def grab(src, start_pat, pos=0):
    """Devolve o elemento HTML inteiro que começa no primeiro casamento de start_pat (a partir de pos)."""
    m = re.compile(start_pat).search(src, pos)
    if not m:
        return ''
    tag = re.match(r'<([a-z0-9]+)', m.group(0)).group(1)
    i, depth = m.start(), 0
    for t in re.finditer(r'<(/?)%s\b[^>]*?(/?)>' % tag, src[i:]):
        if t.group(2):
            continue
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return src[i:i + t.end()]
    return ''


def view(src, vid):
    """Trecho da tela vid e a tag de abertura dela (para manter o escopo do CSS: id e data-g)."""
    el = grab(src, r'<section class="view" id="%s"[^>]*>' % vid)
    return el, re.match(r'<section[^>]*>', el).group(0)


def tokens(css):
    """Lê o :root de identidade-base.css: lista de (grupo, nome, valor, comentário)."""
    root = re.search(r':root\{(.*?)\n\}', css, re.S).group(1)
    out, grupo = [], ''
    for line in root.split('\n'):
        g = re.match(r'\s*/\*\s*=+\s*(.*?)\s*=+\s*\*/', line) or re.match(r'\s*/\*\s*([^*]+?)\s*\*/\s*$', line)
        if g and '--' not in line:
            grupo = g.group(1).strip()
            continue
        for nome, valor, com in re.findall(r'(--[\w-]+)\s*:\s*([^;]+);\s*(?:/\*\s*(.*?)\s*\*/)?', line):
            out.append((grupo, nome, valor.strip(), com or ''))
    return out


def build(out_dir):
    src = open(os.path.join(out_dir, 'index.html'), encoding='utf-8').read()
    css = open(os.path.join(GD, 'identidade-base.css'), encoding='utf-8').read()
    ver = re.search(r'assets/style\.css\?v=(\d+)', src).group(1)
    fonts = re.search(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]+>', src).group(0)
    T = tokens(css)
    esc = html.escape

    ini, ini_tag = view(src, 'inicio')
    g1, g1_tag = view(src, 'guia-1')
    reg, reg_tag = view(src, 'regras')
    pri, pri_tag = view(src, 'primeiros')
    bus, bus_tag = view(src, 'buscar')
    clawd = re.search(r'<svg[^>]*class="clawd"[^>]*>.*?</svg>', src, re.S).group(0)

    def wrap(tag, inner):
        return '%s<div class="doc">%s</div></section>' % (tag, inner)

    # 1. paleta
    cores = [t for t in T if re.match(r'#[0-9A-Fa-f]{3,8}$', t[2])]
    grupos = []
    for g, n, v, c in cores:
        if not grupos or grupos[-1][0] != g:
            grupos.append((g, []))
        grupos[-1][1].append((n, v, c))
    paleta = ''.join('<h3 class="ig-h3">%s</h3><div class="ig-sw">%s</div>' % (esc(g[:1].upper() + g[1:]), ''.join(
        '<div class="ig-c"><span style="background:%s"></span><b>%s</b><code>%s</code><small>%s</small></div>' % (v, esc(n), v.upper(), esc(c)) for n, v, c in itens))
        for g, itens in grupos)

    # 3. tipografia
    tam = [t for t in T if t[1].startswith('--fs-')]
    tipo = ''.join('<div class="ig-t"><code>%s · %s</code><span style="font-size:var(%s);font-family:var(%s)">%s</span><small>%s</small></div>' % (
        esc(n), esc(v), n, '--font-display' if n in ('--fs-xl', '--fs-2xl', '--fs-3xl', '--fs-4xl', '--fs-5xl', '--fs-hero') else '--font-text',
        'Manual de uso do Claude', esc(c)) for g, n, v, c in tam)

    # 4. espaço, 5. forma
    esp = ''.join('<div class="ig-s"><code>%s</code><span style="width:var(%s)"></span><small>%s %s</small></div>' % (esc(n), n, esc(v), esc(c)) for g, n, v, c in T if re.match(r'--s-\d+$', n))
    raios = ''.join('<div class="ig-r" style="border-radius:var(%s)"><code>%s</code><small>%s</small></div>' % (n, esc(n), esc(v)) for g, n, v, c in T if n.startswith('--r-'))
    sombras = ''.join('<div class="ig-r ig-sh" style="box-shadow:var(%s)"><code>%s</code><small>%s</small></div>' % (n, esc(n), esc(c or 'sombra')) for g, n, v, c in T if n.startswith('--sh-'))

    # 7. mascote
    mascote = ''.join('<figure class="ig-m"><div style="width:%dpx">%s</div><figcaption>%d px</figcaption></figure>' % (w, clawd, w) for w in (36, 54, 72, 108, 144))

    # componentes reais
    goals = grab(ini, r'<div class="goals">')
    gold = grab(reg, r'<div class="gold"')   # o bloco grande fica só em Regras de uso (o Início tem só uma linha com link)
    path = grab(ini, r'<div class="path">')
    note = grab(pri, r'<p class="capt note"')
    hero = grab(ini, r'<div class="hero">')
    tabs = grab(g1, r'<div class="tabs"')
    flow = grab(g1, r'<div class="flow">')
    passos = grab(g1, r'<div class="passos">')
    p1 = grab(g1, r'<div class="pcard"')
    p2 = grab(g1, r'<div class="pcard"', g1.index(p1) + len(p1))
    okc = grab(g1, r'<div class="okc"')
    errc = grab(g1, r'<div class="errc"')
    pnav = grab(g1, r'<div class="pnav"')
    rules = grab(reg, r'<ol class="rules">')
    gloss = grab(pri, r'<dl class="gloss">')
    sug = grab(bus, r'<div class="sgs?[^"]*"') or grab(bus, r'<p class="sgs?[^"]*"')
    footer = grab(src, r'<footer>')

    secs = [
        ('principios', 'Nome e princípios', '''<p class="ig-lead">O manual se veste como um caderno de procedimentos bem impresso: marfim, serifa nos títulos, respiro e formas orgânicas. O Claude é o personagem em pixel que mora nele.</p>
<ol class="ig-pr">
<li><b>O manual é papel, o Claude é pixel.</b> O pixel só aparece onde o Claude fala, prepara ou comemora: o mascote, o balão da fala e os quadradinhos.</li>
<li><b>Cada cor tem um papel fixo.</b> Coral é ação e obrigação. Tinta (escuro) é “você confere” ou “texto pronto para usar”. As cores de guia servem só para reconhecer o guia.</li>
<li><b>Um destaque por bloco, uma ação principal por tela.</b></li>
<li><b>Caixa alta só no selo “Obrigatório”.</b> Todo o resto em caixa normal.</li>
<li><b>Primeiro o espaço, depois o enfeite.</b> No máximo uma decoração por card, e nunca atrás de texto de leitura.</li>
<li><b>Bloco de ícone tem três estados:</b> branco no cabeçalho da tela, tingido com a cor do guia no conteúdo, preenchido só no hover de algo clicável e no que é obrigatório.</li>
</ol>'''),
        ('cores', 'Cores', '<p class="ig-lead">Papel e tinta são a base. O coral aparece pouco, e por isso chama atenção: botão principal, item ativo, selo obrigatório. Texto coral sobre papel usa sempre o tom escuro (coral-700).</p>' + paleta),
        ('guias', 'Cor e ícone de cada guia', '<p class="ig-lead">Cada guia tem uma cor e um ícone. Eles se repetem no card de tarefa, no menu, no cabeçalho do guia e nos números dos passos.</p>' + wrap(ini_tag, goals)),
        ('tipografia', 'Tipografia', '<p class="ig-lead">Duas famílias: Source Serif 4 nos títulos e Inter no resto. Texto de leitura com 16 a 17 px e linha de no máximo 66 caracteres. Caixa alta só no selo “Obrigatório”.</p><div class="ig-ts">%s</div>' % tipo),
        ('espaco', 'Espaço', '<p class="ig-lead">Uma escala só de espaços. Entre seções: 56 a 96 px. Entre blocos: 24 a 40 px. Dentro dos cards: 20 a 28 px. Entre cards: 16 a 24 px.</p><div class="ig-ss">%s</div>' % esp),
        ('forma', 'Forma: raios e sombras', '<div class="ig-rs">%s</div><div class="ig-rs">%s</div>' % (raios, sombras)),
        ('decoracao', 'Decoração', '<p class="ig-lead">Grão de papel, grade de pontos, blob atrás do mascote, sublinhado à mão, estrela do Claude e borda de pixels no rodapé. Cada uma tem lugar fixo, e nunca fica atrás de texto de leitura.</p>' + wrap(ini_tag, hero) + '<div class="ig-gap"></div>' + footer),
        ('mascote', 'Mascote', '<p class="ig-lead">O mascote em pixel sempre em largura múltipla de 18 px, para os pixels ficarem nítidos. Ele aparece onde o Claude fala, prepara ou comemora.</p><div class="ig-ms">%s</div>' % mascote),
        ('regra', 'Regra de ouro', wrap(reg_tag, gold)),
        ('trilha', 'Trilha e nota', wrap(ini_tag, note + path)),
        ('abas', 'Abas, fluxo e passos', wrap(g1_tag, tabs + '<div class="ig-gap"></div>' + flow + '<div class="ig-gap"></div>' + passos)),
        ('prompt', 'Card de exemplo de prompt', '<p class="ig-lead">Sempre escuro, como uma mensagem pronta para usar. Os [colchetes] ficam marcados; o botão Copiar vira um check; a estrela guarda nos favoritos.</p>' + wrap(g1_tag, '<div class="pgrid">%s%s</div>' % (p1, p2))),
        ('conferir', 'Conferência e erros comuns', wrap(g1_tag, okc + '<div class="ig-gap"></div>' + errc)),
        ('regras', 'Cards de regra', wrap(reg_tag, rules)),
        ('glossario', 'Glossário', wrap(pri_tag, gloss)),
        ('chips', 'Chips de sugestão', wrap(bus_tag, sug) if sug else ''),
        ('navegacao', 'Anterior e Próximo', wrap(g1_tag, pnav)),
    ]
    secs = [s for s in secs if s[2]]
    toc = ''.join('<a href="#ig-%s">%s</a>' % (k, esc(t)) for k, t, _ in secs)
    body = ''.join('<section class="ig-sec" id="ig-%s"><h2 class="ig-h2">%s</h2>%s</section>' % (k, esc(t), c) for k, t, c in secs)

    page = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Identidade visual · Manual de uso do Claude</title>
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
%s
<link rel="stylesheet" href="assets/style.css?v=%s">
<style>
body.ig{background:var(--paper);color:var(--text-1);font-family:var(--font-text);margin:0}
.ig-top{background:var(--paper-2);border-bottom:1px solid var(--line);padding:var(--s-10, 64px) var(--gutter, 24px) var(--s-8, 40px)}
.ig-wrap{max-width:1120px;margin:0 auto}
.ig-top small{color:var(--coral-700);font-weight:600}
.ig-top h1{font:600 clamp(2.4rem,5vw,3.6rem)/1.05 var(--font-display);margin:.3em 0 .25em;letter-spacing:-.01em}
.ig-top p{color:var(--text-2);font-size:1.0625rem;max-width:60ch;margin:0}
.ig-toc{display:flex;flex-wrap:wrap;gap:8px;margin-top:var(--s-6, 24px)}
.ig-toc a{font-size:var(--fs-sm);color:var(--text-1);text-decoration:none;background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:6px 14px}
.ig-toc a:hover{border-color:var(--coral-300)}
.ig-main{max-width:1120px;margin:0 auto;padding:0 var(--gutter, 24px) 96px}
.ig-sec{padding-top:80px}
.ig-h2{font:600 2rem/1.15 var(--font-display);margin:0 0 16px;display:flex;align-items:center;gap:12px;border:0;padding:0;text-transform:none;letter-spacing:0}
.ig-h2::before{content:"";width:18px;height:18px;flex:none;background:var(--coral-500);-webkit-mask:var(--spark) center/contain no-repeat;mask:var(--spark) center/contain no-repeat}
.ig-h3{font:600 1rem/1.3 var(--font-text);margin:28px 0 12px;color:var(--text-2)}
.ig-lead{color:var(--text-2);font-size:1.0625rem;line-height:1.6;max-width:66ch;margin:0 0 24px}
.ig-pr{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;padding:0;margin:0;list-style:none;counter-reset:p}
.ig-pr li{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:20px 22px 20px 64px;position:relative;line-height:1.55;color:var(--text-2)}
.ig-pr li::before{counter-increment:p;content:counter(p);position:absolute;left:20px;top:18px;width:30px;height:30px;border-radius:50%%;background:var(--coral-50);color:var(--coral-700);font:600 .9rem/30px var(--font-text);text-align:center}
.ig-pr b{color:var(--text-1);display:block;margin-bottom:4px}
.ig-sw{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px}
.ig-c{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:10px 10px 14px;display:flex;flex-direction:column;gap:2px}
.ig-c span{height:64px;border-radius:9px;border:1px solid rgba(20,20,19,.08);margin-bottom:8px}
.ig-c b{font-size:.875rem}.ig-c code{font:500 .8125rem var(--font-code);color:var(--text-2)}
.ig-c small{font-size:.8125rem;color:var(--text-3);line-height:1.4;margin-top:4px}
.ig-ts{display:flex;flex-direction:column;gap:10px}
.ig-t{display:grid;grid-template-columns:170px 1fr;gap:4px 20px;align-items:baseline;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:14px 20px}
.ig-t code{font:500 .8125rem var(--font-code);color:var(--text-3)}.ig-t span{line-height:1.15;overflow-wrap:anywhere}
.ig-t small{grid-column:2;color:var(--text-3);font-size:.8125rem}
.ig-ss{display:flex;flex-direction:column;gap:8px}
.ig-s{display:grid;grid-template-columns:70px 1fr;align-items:center;gap:4px 16px}
.ig-s code{font:500 .8125rem var(--font-code);color:var(--text-2)}
.ig-s span{height:14px;border-radius:4px;background:var(--coral-300)}
.ig-s small{grid-column:2;font-size:.8125rem;color:var(--text-3)}
.ig-rs{display:flex;flex-wrap:wrap;gap:16px;margin-bottom:24px}
.ig-r{width:150px;height:110px;background:var(--surface);border:1px solid var(--line-2);display:flex;flex-direction:column;justify-content:flex-end;padding:12px}
.ig-r code{font:500 .8125rem var(--font-code)}.ig-r small{font-size:.75rem;color:var(--text-3);line-height:1.3}
.ig-sh{border-color:transparent;border-radius:16px}
.ig-ms{display:flex;flex-wrap:wrap;align-items:flex-end;gap:36px;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:32px}
.ig-m{margin:0;text-align:center}.ig-m svg{width:100%%;height:auto;display:block;fill:var(--coral-500)}
.ig-m figcaption{font:500 .8125rem var(--font-code);color:var(--text-3);margin-top:10px}
.ig-gap{height:32px}
body.ig .view{display:block}
body.ig .view .doc{padding:0;max-width:none}
body.ig .tabs{position:static}
body.ig footer{margin:0}
@media (max-width:700px){.ig-t{grid-template-columns:1fr}.ig-t small{grid-column:1}.ig-sec{padding-top:56px}}
</style>
</head>
<body class="ig">
<header class="ig-top"><div class="ig-wrap">
<small>Manual de uso do Claude · Remo Polímeros</small>
<h1>Identidade visual “Papel e Pixel”</h1>
<p>As cores, as fontes, os espaços, as decorações e os componentes do manual. Os exemplos abaixo são os componentes reais do site, com os textos do próprio manual.</p>
<nav class="ig-toc" aria-label="Partes desta página">%s</nav>
</div></header>
<main class="ig-main">%s</main>
</body>
</html>
''' % (fonts, ver, toc, body)
    page = re.sub(r'<svg (?![^>]*aria-hidden)', '<svg aria-hidden="true" focusable="false" ', page)
    open(os.path.join(out_dir, 'identidade.html'), 'w', encoding='utf-8').write(page)
    print('identidade ok', len(page), 'seções', len(secs))


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else '.')
