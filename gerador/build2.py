"""Pecas compartilhadas do manual: icones, fluxo e estilos de base."""
import re, html, os

here = os.path.dirname(os.path.abspath(__file__))

ICONS = {
    'chat': 'M4 5h16v11H9l-5 4z',
    'bolt': 'M13 2 4 14h7l-1 8 9-12h-7z',
    'wrench': 'M15 4a5 5 0 0 0-5 7l-7 7 3 3 7-7a5 5 0 0 0 7-5l-3 3-3-3z',
    'check': 'M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18z M8 12l3 3 5-6',
    'db': 'M4 6c0-2.7 16-2.7 16 0v12c0 2.7-16 2.7-16 0z M4 6c0 2.7 16 2.7 16 0 M4 12c0 2.7 16 2.7 16 0',
    'chart': 'M4 20V4 M4 20h16 M8 16v-4 M12 16V8 M16 16v-7',
    'doc': 'M6 3h9l4 4v14H6z M15 3v4h4 M9 12h7 M9 16h7',
    'search': 'M11 4a7 7 0 1 0 0 14a7 7 0 0 0 0-14z M16 16l5 5',
    'key': 'M8 11a4 4 0 1 0 0 8a4 4 0 0 0 0-8z M11 13l9-9 M17 7l3 3 M14 10l2 2',
    'plane': 'M3 11l18-8-7 18-3-7z M11 14l10-11',
    'gear': 'M12 9a3 3 0 1 0 0 6a3 3 0 0 0 0-6z M12 2v3 M12 19v3 M2 12h3 M19 12h3 M5 5l2 2 M17 17l2 2 M19 5l-2 2 M7 17l-2 2',
    'thumb': 'M7 11v9H4v-9z M7 11l4-8c2 0 3 1 3 3v3h5c1 0 2 1 2 2l-2 7c0 1-1 2-2 2H7',
    'clock': 'M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18z M12 7v5l3 2',
    'globe': 'M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18z M3 12h18 M12 3c-4 4-4 14 0 18 M12 3c4 4 4 14 0 18',
    'star': 'M12 3l2.7 5.6 6.1.8-4.5 4.3 1.1 6.1L12 17l-5.4 2.8 1.1-6.1L3.2 9.4l6.1-.8z',
    'users': 'M9 5a3 3 0 1 0 0 6a3 3 0 0 0 0-6z M3 20c0-4 3-6 6-6s6 2 6 6 M17 6a2.5 2.5 0 1 0 0 5 M18 14c2 1 3 3 3 6',
    'bulb': 'M9 18h6 M10 21h4 M12 3a6 6 0 0 0-4 10c1 1 1 2 1 3h6c0-1 0-2 1-3a6 6 0 0 0-4-10z',
    'warn': 'M12 3 2 20h20z M12 10v5 M12 17.5v.5',
    'cap': 'M2 9l10-5 10 5-10 5z M6 11v5c3 3 9 3 12 0v-5 M22 9v6',
    'play': 'M7 4l13 8-13 8z',
    'tick': 'M5 12l5 5 9-10',
    'lock': 'M6 11h12v10H6z M8 11V8a4 4 0 0 1 8 0v3',
    'link': 'M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1 M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1',
    'bag': 'M5 8h14l-1 13H6z M9 8V6a3 3 0 0 1 6 0v2',
    # identidade "Papel e Pixel": um ícone por guia (2 Comparar, 3 PDF e imagem, 5 E-mail)
    'compare': 'M3 5h7v14H3z M14 5h7v14h-7z M6 9h1 M6 13h1 M17 9h1 M17 13h1',
    'image': 'M4 5h16v14H4z M4 16l5-5 4 4 3-3 4 4 M15.5 9.5h.01',
    'mail': 'M3 6h18v12H3z M3 7l9 6 9-6',
}


def ico(name, cls='i'):
    return '<svg class="%s" viewBox="0 0 24 24"><path d="%s"/></svg>' % (cls, ICONS[name])


def badge(name, cls=''):
    return '<span class="bd %s">%s</span>' % (cls, ico(name))


ARROW = '<svg class="fa" viewBox="0 0 24 24"><path d="M3 12h17 M14 6l6 6-6 6"/></svg>'

FLOWS = {
    'Módulo 1': ('chat', [('chat', 'Você pede', 'Um prompt com contexto, tarefa e formato.'), ('bolt', 'O Claude responde', 'Ele lê e escreve texto. Não é calculadora.'), ('wrench', 'Você ajusta', 'Peça mudanças no mesmo chat.'), ('check', 'Você confere', 'O Claude pode errar. Confira antes de usar.')]),
    'Módulo 2': ('chart', [('db', 'Planilha exportada', 'Do Protheus ou do Power BI, anexada no chat.'), ('chart', 'O Claude analisa', 'Totais, ranking, limpeza e fórmulas.'), ('doc', 'Relatório .xlsx', 'No formato do modelo que você anexou.'), ('check', 'Você confere', 'Compare 2 totais com a planilha original.')]),
    'Módulo 3': ('search', [('db', 'Duas planilhas', 'Duas listas ou dois sistemas, anexados juntos.'), ('key', 'A chave', 'A coluna que liga as duas. Exemplo: o número do pedido.'), ('search', 'O Claude compara', 'Item faltando, duplicado ou com valor diferente.'), ('check', 'Divergências', 'Um .xlsx com o motivo. Você confere por amostragem.')]),
    'Módulo 4': ('doc', [('doc', 'PDF ou imagem', 'Pedido, nota, comprovante, foto ou print.'), ('search', 'O Claude lê', 'Você diz quais campos quer extrair.'), ('db', 'Tabela', 'Vários documentos numa só planilha .xlsx.'), ('check', 'Você confere', 'Compare os campos com o documento original.')]),
    'Módulo 5': ('plane', [('chat', 'Informação solta', 'Uma mensagem ou um e-mail sem padrão.'), ('gear', 'O Claude organiza', 'Campos padronizados, e o que está faltando.'), ('doc', 'Modelo preenchido', 'O modelo da empresa, em .docx ou em PDF.'), ('plane', 'Você revisa e envia', 'Confira nomes, datas e números.')]),
    'Módulo 6': ('gear', [('key', 'Você libera a pasta', 'O Claude só alcança a pasta liberada.'), ('chat', 'Você pede', 'Uma tarefa com vários arquivos de uma vez.'), ('thumb', 'Você aprova', 'Leia cada pedido de permissão antes de aprovar.'), ('clock', 'A tarefa se repete', 'Skills e tarefas agendadas refazem o trabalho.')]),
    'Módulo 7': ('star', [('users', 'Uma tarefa real', 'Anotada nos acompanhamentos individuais.'), ('chat', 'O prompt', 'Escrito ao vivo, na frente do grupo.'), ('doc', 'O resultado', 'Aberto no Excel, no Word ou no chat.'), ('check', 'A conferência', 'Os números e os nomes comparados com a origem.')]),
    'Adendo': ('globe', [('doc', 'O documento', 'Um PDF ou e-mail de origem conhecida.'), ('globe', 'A tela do Protheus', 'Aberta no navegador, com a extensão do Claude.'), ('bolt', 'O Claude preenche', 'Com o pedido “não salve” escrito no prompt.'), ('check', 'Você revisa e grava', 'Só a pessoa clica em “Salvar”.')]),
}
MOD_DESC = {'Módulo 1': 'Um bom prompt e as 4 regras de uso', 'Módulo 2': 'Analisar, limpar e gerar Excel', 'Módulo 3': 'Achar as diferenças entre duas listas', 'Módulo 4': 'Tirar os dados de documentos e fotos', 'Módulo 5': 'Preencher modelos e escrever textos', 'Módulo 6': 'Vários arquivos e tarefas agendadas', 'Módulo 7': 'Tarefas dos setores, resolvidas ao vivo', 'Adendo': 'O Claude preenche, você revisa e grava'}


def esc(t):
    return html.escape(t.replace('\\[', '[').replace('\\]', ']'), quote=False)


def inline(t):
    t = esc(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'"([^"]+)"', r'<span class="q">\1</span>', t)
    return t


def cap(t):
    return t[:1].upper() + t[1:] if t else t


def tree(block):
    """lista de (texto, [subitens]) a partir de linhas de lista markdown"""
    items = []
    for ln in block.split('\n'):
        m = re.match(r'^(\s*)(?:\d+\.|-)\s+(.*)$', ln)
        if not m:
            continue
        txt = re.sub(r'^\[[ x]\] ', '', m.group(2))
        if len(m.group(1)) >= 2 and items:
            items[-1][1].append(txt)
        else:
            items.append([txt, []])
    return items


def flow(nodes):
    out = ['<div class="flow">']
    for i, (ic, t, d) in enumerate(nodes):
        if i:
            out.append(ARROW)
        out.append('<div class="fn">%s<div class="fs">PASSO %d</div><div class="ft">%s</div><div class="fd">%s</div></div>' % (badge(ic, 'dk' if i == len(nodes) - 1 else ''), i + 1, esc(t), esc(d)))
    out.append('</div>')
    return ''.join(out)


def card(icon, title, body, cls='', time=''):
    tm = '<span class="tm">%s</span>' % time if time else ''
    return '<div class="card %s"><div class="ch">%s<span class="ct">%s</span>%s</div>%s</div>' % (cls, badge(icon, 'sm'), title, tm, body)


def roteiro(r):
    head, _, body = r.partition('\n')
    tag, _, name = head[4:].replace('Roteiro do ', '').partition(': ')
    parts = re.split(r'^\*\*(\d)\. (.+?):\*\*[ ]?(.*)$', body, flags=re.M)
    it = {}
    for k in range(1, len(parts), 4):
        label = parts[k + 1]
        tm = re.search(r'\((.+?)\)', label)
        it[int(parts[k])] = (tm.group(1) if tm else '', parts[k + 2].strip(), parts[k + 3])
    micon, nodes = FLOWS[tag]
    num = tag.split()[-1] if tag != 'Adendo' else '+'
    o = ['<section class="rot">']
    o.append('<div class="band"><div class="gnum">%s</div>%s<div class="tag">%s · 1 hora</div><div class="name">%s</div><div class="obj">%s</div></div>' % (num, badge(micon, 'dk lg'), esc(tag), esc(cap(name)), inline(cap(it[1][1]))))
    o.append('<div class="lbl">Como funciona</div>' + flow(nodes))
    # 2 pergunta + 3 o que levar
    q = re.search(r'"([^"]+)"', it[2][1])
    rest = it[2][1].replace(q.group(0), '').strip()
    qbody = '<div class="quote">“%s”</div>' % esc(q.group(1)) + ('<p class="sub">%s</p>' % inline(rest) if rest else '')
    chk = '<ul class="chk">%s</ul>' % ''.join('<li><span class="box"></span>%s</li>' % inline(t) for t, _ in tree(it[3][2]))
    o.append('<div class="grid2">%s%s</div>' % (card('users', 'Pergunta de abertura', qbody, 'accent', it[2][0]), card('bag', 'O que levar', chk)))
    # 4 demonstracao
    rows = []
    for n, (t, subs) in enumerate(tree(it[4][2]), 1):
        m = re.match(r'^\*\*(.+?)(?: \((.+?)\))?:\*\*\s*(.*)$', t)
        title, tm, txt = m.group(1), m.group(2) or '', m.group(3)
        sub = '<ol class="sub2">%s</ol>' % ''.join('<li>%s</li>' % inline(s) for s in subs) if subs else ''
        rows.append('<div class="drow"><span class="dn">%d</span><div class="db"><div class="dt">%s</div>%s%s</div><span class="tm">%s</span></div>' % (n, esc(title), '<p>%s</p>' % inline(cap(txt)) if txt else '', sub, tm))
    o.append('<div class="lbl">Demonstração <span class="tm">%s</span><span class="hint">Você faz. As pessoas assistem e perguntam.</span></div><div class="demo">%s</div>' % (it[4][0], ''.join(rows)))
    # 5 aprender sozinho
    lis = []
    for t, _ in tree(it[5][2]):
        t2 = re.sub(r'^Mostre a pergunta:\s*', '', t)
        lis.append('<li>%s</li>' % inline(t2))
    intro = '<p class="sub">%s</p>' % inline(cap(it[5][1])) if it[5][1] else ''
    o.append(card('bulb', 'Como aprender sozinho', intro + '<ul class="plain">%s</ul>' % ''.join(lis), 'wide', it[5][0]))
    # 6 checagem + 7 tarefa
    chq = '<ul class="plain">%s</ul>' % ''.join('<li>%s</li>' % esc(t.strip('"')) for t, _ in tree(it[6][2]))
    o.append('<div class="grid2">%s%s</div>' % (card('tick', 'Perguntas de checagem', chq, '', it[6][0]), card('star', 'Tarefa da semana' if tag != 'Módulo 7' else 'Tarefa contínua', '<p>%s</p>' % inline(cap(it[7][1])), 'dark')))
    # 8 acompanhamento
    acc = '<ol class="num">%s</ol>' % ''.join('<li>%s</li>' % inline(t) for t, _ in tree(it[8][2]))
    o.append(card('cap', 'Acompanhamento individual', acc, 'wide', it[8][0]))
    o.append('</section>')
    return ''.join(o)


CSS = '''
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');
@page { size: A4; margin: 16mm 15mm 18mm; @bottom-left { content: "Treinamento Claude · Remo Polímeros"; font: 8pt Inter, Arial, sans-serif; color: #6B6A64; } @bottom-right { content: counter(page); font: 8pt Inter, Arial, sans-serif; color: #6B6A64; } }
@page :first { margin: 0; @bottom-left { content: none; } @bottom-right { content: none; } }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Inter','Segoe UI',Arial,sans-serif; font-size: 9.5pt; line-height: 1.45; color: #141413; margin: 0; }
p { margin: 0 0 1.5mm; }
svg.i { width: 100%; height: 100%; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.bd { display: inline-flex; width: 9mm; height: 9mm; border-radius: 50%; background: #D97757; color: #141413; padding: 2.1mm; flex: none; }
.bd.dk { background: #141413; color: #D97757; }
.bd.sm { width: 6.5mm; height: 6.5mm; padding: 1.5mm; }
.bd.lg { width: 13mm; height: 13mm; padding: 3mm; }
.serif, h1, h2, .name, .quote, .gnum { font-family: 'Source Serif 4',Georgia,serif; font-weight: 600; }

.cover { height: 297mm; background: #FAF9F5; padding: 40mm 22mm; position: relative; overflow: hidden; page-break-after: always; }
.cover .eyebrow, .eyebrow { color: #B5573A; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; font-size: 8.5pt; }
.cover h1 { font-size: 46pt; line-height: 1.05; margin: 5mm 0 7mm; }
.cover p { font-size: 13pt; color: #3D3D3A; max-width: 105mm; }
.cover .c1 { position: absolute; right: 16mm; top: 120mm; width: 96mm; height: 96mm; border-radius: 50%; background: #D97757; }
.cover .c2 { position: absolute; right: 96mm; top: 186mm; width: 36mm; height: 36mm; border-radius: 50%; border: 1.2mm solid #D97757; }
.cover .c3 { position: absolute; right: 24mm; top: 104mm; width: 9mm; height: 9mm; border-radius: 50%; background: #D97757; }
.cover .c4 { position: absolute; right: 49mm; top: 153mm; width: 30mm; height: 30mm; border-radius: 50%; background: #141413; color: #D97757; padding: 7.5mm; }
.cover .foot { position: absolute; left: 22mm; bottom: 22mm; font-size: 9.5pt; color: #6B6A64; }
.cover .barv { position: absolute; left: 0; top: 40mm; width: 5mm; height: 38mm; background: #D97757; }

h2 { font-size: 19pt; margin: 0 0 4mm; padding-left: 4mm; border-left: 2mm solid #D97757; line-height: 1.15; page-break-after: avoid; }
h2.np { page-break-before: always; }
.lbl { font-weight: 600; letter-spacing: .12em; text-transform: uppercase; font-size: 8pt; color: #B5573A; margin: 6mm 0 2.5mm; display: flex; align-items: center; gap: 3mm; page-break-after: avoid; }
.hint { letter-spacing: 0; text-transform: none; font-weight: 400; color: #6B6A64; font-size: 8.5pt; }
.tm { font-size: 7.5pt; font-weight: 600; letter-spacing: .04em; text-transform: none; background: #F0EEE6; color: #141413; border-radius: 3mm; padding: .6mm 2.4mm; white-space: nowrap; flex: none; }
table { width: 100%; border-collapse: collapse; margin: 0 0 5mm; font-size: 9pt; }
th { background: #141413; color: #FAF9F5; text-align: left; padding: 2.2mm 3mm; font-weight: 600; }
td { padding: 2.2mm 3mm; border-bottom: .5pt solid #E8E6DC; vertical-align: top; }
td:first-child { font-weight: 600; white-space: nowrap; }

.flow { display: flex; align-items: stretch; gap: 1.5mm; break-inside: avoid; }
.fn { flex: 1; background: #F0EEE6; border-radius: 3.5mm; padding: 4mm 3.5mm; }
.fs { font-size: 7pt; font-weight: 600; letter-spacing: .12em; color: #B5573A; margin-top: 2.5mm; }
.ft { font-weight: 600; font-size: 10.5pt; line-height: 1.2; margin: .8mm 0 1.2mm; }
.fd { font-size: 8.5pt; color: #3D3D3A; line-height: 1.35; }
svg.fa { width: 6mm; flex: none; align-self: center; fill: none; stroke: #B5573A; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }

.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin-top: 4mm; }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3mm; }
.card { background: #F0EEE6; border-radius: 3.5mm; padding: 4mm 4.5mm; break-inside: avoid; }
.card.wide { margin-top: 4mm; }
.card.accent { background: #D97757; }
.card.dark { background: #141413; color: #FAF9F5; }
.card.dark .ct { color: #D97757; }
.card.accent .bd { background: #141413; color: #D97757; }
.card.accent .tm { background: #141413; color: #FAF9F5; }
.ch { display: flex; align-items: center; gap: 2.5mm; margin-bottom: 2.5mm; }
.ct { font-weight: 600; font-size: 10.5pt; flex: 1; }
.quote { font-size: 13.5pt; line-height: 1.22; color: #141413; margin-bottom: 2mm; }
.sub { font-size: 8.5pt; color: #3D3D3A; }
.card.accent .sub { color: #141413; }
ul.chk, ul.plain, ol.num { margin: 0; padding: 0; list-style: none; }
ul.chk li { position: relative; padding-left: 6mm; margin-bottom: 1.4mm; }
.box { position: absolute; left: 0; top: .9mm; width: 3.4mm; height: 3.4mm; border: .9pt solid #B5573A; border-radius: .8mm; background: #FAF9F5; }
.box.on { background: #D97757; }
ul.plain li { position: relative; padding-left: 5mm; margin-bottom: 1.6mm; }
ul.plain li::before { content: ""; position: absolute; left: .6mm; top: 1.7mm; width: 1.8mm; height: 1.8mm; border-radius: 50%; background: #D97757; }
ol.num { counter-reset: n; columns: 2; column-gap: 8mm; }
ol.num li { counter-increment: n; position: relative; padding-left: 7mm; margin-bottom: 1.8mm; break-inside: avoid; }
ol.num li::before { content: counter(n); position: absolute; left: 0; top: .2mm; width: 4.6mm; height: 4.6mm; border-radius: 50%; background: #141413; color: #FAF9F5; font-size: 7.5pt; font-weight: 600; text-align: center; line-height: 4.6mm; }
.q { font-family: 'JetBrains Mono',Consolas,monospace; font-size: 8.3pt; background: #FAF9F5; border: .5pt solid #E0DDD2; border-radius: 1.2mm; padding: .3mm 1.4mm; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.card.dark .q { background: #262624; border-color: #3D3D3A; }
.demo { border-top: .5pt solid #E8E6DC; }
.demo .q, body > .q { background: #F0EEE6; }
.drow { display: flex; gap: 3.5mm; padding: 2.8mm 0; border-bottom: .5pt solid #E8E6DC; break-inside: avoid; align-items: flex-start; }
.dn { width: 6.4mm; height: 6.4mm; border-radius: 50%; background: #D97757; color: #141413; font-weight: 600; font-size: 8.5pt; text-align: center; line-height: 6.4mm; flex: none; }
.db { flex: 1; }
.db p { margin: 0; }
.dt { font-weight: 600; font-size: 10pt; margin-bottom: .6mm; }
ol.sub2 { margin: 1mm 0 0; padding-left: 4.5mm; list-style: lower-alpha; color: #3D3D3A; }
ol.sub2 li { margin-bottom: .8mm; }

.rot { page-break-before: always; }
.band { background: #D97757; border-radius: 4mm; padding: 7mm 8mm 7mm; position: relative; overflow: hidden; }
.band .gnum { position: absolute; right: 8mm; top: -6mm; font-size: 120pt; line-height: 1; color: #C96A4B; }
.band .tag { font-weight: 600; letter-spacing: .14em; text-transform: uppercase; font-size: 8pt; margin-top: 4mm; position: relative; }
.band .name { font-size: 24pt; line-height: 1.1; margin: 1mm 0 2.5mm; position: relative; max-width: 130mm; }
.band .obj { font-size: 10.5pt; max-width: 125mm; position: relative; }
.band .q { background: none; border: none; padding: 0; font: inherit; }

.tile { background: #F0EEE6; border-radius: 3.5mm; padding: 4mm; break-inside: avoid; }
.tile .tt { font-weight: 600; font-size: 9.5pt; margin: 2.5mm 0 1mm; line-height: 1.2; }
.tile .td { font-size: 8.3pt; color: #3D3D3A; line-height: 1.3; }
.rules { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; }
.rule { background: #141413; color: #FAF9F5; border-radius: 3.5mm; padding: 4mm 5mm; display: flex; align-items: center; gap: 3.5mm; font-size: 10pt; break-inside: avoid; }
.tip { background: #141413; color: #FAF9F5; border-radius: 3mm; padding: 3mm 4.5mm; display: flex; gap: 3mm; align-items: center; margin-top: 4mm; break-inside: avoid; }
.tip svg { width: 5mm; height: 5mm; color: #D97757; flex: none; }
'''
