import re, os, math
import build2 as B
from build2 import esc, inline, cap, tree, badge, ico, flow, FLOWS

here = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(here, 'manual.md'), encoding='utf-8').read()
secs = {}
for p in re.split(r'^### ', md, flags=re.M)[1:]:
    t, _, body = p.partition('\n')
    secs[t.strip()] = body.strip('\n')
intro = md.split('\n')[2]

B.ICONS['folder'] = 'M3 6h6l2 2h10v11H3z'
B.ICONS['clip'] = 'M8 12l6-6a3 3 0 0 1 4 4l-8 8a5 5 0 0 1-7-7l8-8'
B.ICONS['plus'] = 'M12 5v14 M5 12h14'
B.ICONS['up'] = 'M12 19V6 M6 11l6-6 6 6'
B.ICONS['x'] = 'M6 6l12 12 M18 6L6 18'


def spark(cls='spark'):
    """estrela de raios irregulares, desenhada para este manual"""
    L = [46, 37, 44, 35, 47, 39, 45, 36, 46, 38, 43, 37]
    J = [0, 4, -3, 2, -2, 5, 0, -4, 3, -2, 4, -3]
    polys = []
    for i in range(12):
        a = math.radians(i * 30 + J[i])
        pts = [(4, -1.0), (L[i] - 6, -2.9), (L[i] - 2, -2.3), (L[i], 0), (L[i] - 2, 2.3), (L[i] - 6, 2.9), (4, 1.0)]
        polys.append('<polygon points="%s"/>' % ' '.join('%.1f,%.1f' % (50 + x * math.cos(a) - y * math.sin(a), 50 + x * math.sin(a) + y * math.cos(a)) for x, y in pts))
    return '<svg class="%s" viewBox="0 0 100 100"><g fill="currentColor" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round">%s<circle cx="50" cy="50" r="5"/></g></svg>' % (cls, ''.join(polys))


def table_rows(body):
    return [[c.strip() for c in ln.strip().strip('|').split('|')] for ln in body.split('\n') if ln.startswith('|')][2:]


def blocks(body):
    out, cur = {}, None
    for ln in body.split('\n'):
        m = re.match(r'^\*\*(.+?):\*\*\s*(.*)$', ln)
        if m:
            cur = m.group(1)
            out[cur] = [m.group(2)] if m.group(2) else []
        elif cur and ln.strip():
            out[cur].append(ln)
    return out


def timeline(lines):
    lis = []
    for t, _ in tree('\n'.join(lines)):
        if t.startswith('Aviso:'):
            lis.append('<li class="warn"><b>Aviso.</b>%s</li>' % inline(t[6:]))
        else:
            lis.append('<li>%s</li>' % inline(t))
    return '<ol class="tl">%s</ol>' % ''.join(lis)


def prompts(lines):
    out = []
    for t, _ in tree('\n'.join(lines)):
        lab, _, pr = t.partition(': ')
        out.append('<div class="pi"><div class="pl">%s</div><div class="pc">%s</div></div>' % (esc(lab), esc(pr.strip().strip('"'))))
    return ''.join(out)


def bullets(lines):
    return '<ul class="plain">%s</ul>' % ''.join('<li>%s</li>' % inline(t) for t, _ in tree('\n'.join(lines)))


def sec_head(n, title, sub=''):
    return '<div class="sh"><span class="n">%s</span><div><h2>%s</h2>%s</div></div>' % (n, esc(title), '<p class="shs">%s</p>' % inline(sub) if sub else '')


def lbl(t):
    return '<div class="lbl">%s</div>' % t


def chip(name, icon='doc'):
    return '<span class="chip">%s%s</span>' % (ico(icon, 'i ci'), esc(name))


def chatmock(files, prompt, reply, outfile=None, extra=''):
    u = '<div class="u">%s<div>%s</div></div>' % ('<div class="chips">%s</div>' % ''.join(chip(f) for f in files) if files else '', esc(prompt))
    a = '<div class="a">%s<div class="tx"><div>%s</div>%s%s</div></div>' % (spark('spark sp'), reply, extra, '<div class="chips" style="margin-top:2mm">%s</div>' % chip(outfile) if outfile else '')
    return '<div class="win"><div class="wbar"><i></i><i></i><i></i><span>Claude</span></div><div class="chatm">%s%s</div></div><p class="capt">Ilustração simplificada. A resposta real muda conforme o seu arquivo e o seu pedido.</p>' % (u, a)


def mt(head, rows):
    return '<table class="mt"><tr>%s</tr>%s</table>' % (''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))


def cowork_mock():
    before = ''.join('<div class="fi">%s%s</div>' % (ico('doc', 'i ci'), n) for n in ['pedido-01.pdf', 'relatorio.xlsx', 'ficha.docx', 'pedido-02.pdf', 'lista.xlsx', '… mais 5 arquivos'])
    after = ''.join('<div class="fi">%s%s</div>' % (ico(i, 'i ci'), n) for i, n in [('folder', 'PDFs'), ('folder', 'Planilhas'), ('folder', 'Documentos'), ('doc', 'indice.xlsx')])
    perm = '<div class="perm"><div class="pt">%s<b>O Claude pede permissão</b></div><div>Criar 3 pastas e mover 10 arquivos.</div><div class="pb"><span class="b1">Permitir</span><span class="b2">Negar</span><span class="hintc">Leia antes de aprovar</span></div></div>' % ico('key', 'i ci')
    return '<div class="cow"><div class="fold"><div class="fh">Antes</div>%s</div>%s<div class="colc">%s</div>%s<div class="fold ok"><div class="fh">Depois</div>%s</div></div><p class="capt">Ilustração simplificada. O Cowork mostra um pedido de permissão antes de cada ação.</p>' % (before, B.ARROW, perm, B.ARROW, after)


def protheus_mock():
    f = ''.join('<div class="fld"><label>%s</label><div class="val">%s</div></div>' % (a, b) for a, b in [('Cliente', 'Cliente Exemplo Ltda'), ('Produto', 'PRODUTO-EXEMPLO'), ('Quantidade', '1.000 kg'), ('Entrega', '12/12/2026'), ('Condição de pagamento', '28 dias'), ('Preço', 'a conferir')])
    form = '<div class="form"><div class="ft2">Inclusão de pedido</div><div class="flds">%s</div><div class="acts"><span class="save">Salvar</span><span class="b2">Cancelar</span><span class="hintc">%s Só você clica aqui</span></div></div>' % (f, ico('warn', 'i ci'))
    side = '<div class="cside"><div class="brand">%s Claude</div><div class="u2">Preencha esta tela com os dados do PDF. Não salve.</div><div class="a2">Preenchi 5 campos. Não salvei. O preço não estava no PDF. Revise antes de gravar.</div></div>' % spark('spark sp')
    return '<div class="win"><div class="wbar"><i></i><i></i><i></i><span class="url">Protheus · navegador Chrome</span></div><div class="pro">%s%s</div></div><p class="capt">Ilustração simplificada. Os campos em laranja foram preenchidos pelo Claude e precisam da sua revisão.</p>' % (form, side)


GUIDE = {
    '4.1': ('chart', FLOWS['Módulo 2'][1], lambda: chatmock(['pedidos.xlsx', 'modelo-relatorio.xlsx'], 'Monte o relatório no mesmo formato deste modelo e gere o arquivo .xlsx.', 'Relatório pronto, no formato do modelo. São 3 abas: resumo, pedidos por cliente e totais.', 'relatorio-pedidos.xlsx')),
    '4.2': ('search', FLOWS['Módulo 3'][1], lambda: chatmock(['lista-A.xlsx', 'lista-B.xlsx'], 'Compare as duas planilhas pelo número do pedido. Liste os pedidos que faltam, os duplicados e os que têm valores diferentes.', 'Encontrei 3 divergências:', 'divergencias.xlsx', mt(['Pedido', 'Divergência'], [['1042', 'Falta na lista B'], ['1057', 'Valor diferente'], ['1063', 'Duplicado na lista A']]))),
    '4.3': ('doc', FLOWS['Módulo 4'][1], lambda: chatmock(['pedido-cliente.pdf'], 'Extraia CNPJ, razão social, número do documento, data, produtos, quantidades e valores numa tabela.', 'Extraí os campos. Um campo ficou incerto:', 'dados-extraidos.xlsx', mt(['Campo', 'Valor'], [['Razão social', 'Cliente Exemplo Ltda'], ['Data', '12/11/2026'], ['Quantidade', '1.000 kg'], ['Valor', '<b>incerto: confira no PDF</b>']]))),
    '4.4': ('doc', FLOWS['Módulo 5'][1], lambda: chatmock(['ficha-modelo.docx'], 'Preencha este modelo com as informações organizadas. Mantenha o layout e gere o arquivo .docx.', 'Modelo preenchido, com o layout mantido. <b>Faltou o prazo.</b> Deixei esse campo em branco.', 'ficha-preenchida.docx')),
    '4.5': ('plane', [('chat', 'Você descreve', 'A situação, o destinatário, o tom e o tamanho.'), ('bolt', 'O Claude escreve', 'Um rascunho no tom que você pediu.'), ('wrench', 'Você ajusta', 'Peça mudanças no mesmo chat.'), ('plane', 'Você revisa e envia', 'Confira nomes, datas e números.')], lambda: chatmock([], 'Escreva um e-mail formal ao cliente informando um atraso de 3 dias na entrega, em até 6 linhas.', '<b>Assunto:</b> Atualização do prazo de entrega<br>Prezado cliente, informamos que a entrega do seu pedido terá um atraso de 3 dias. Pedimos desculpas pelo transtorno e ficamos à disposição.')),
    '4.6': ('gear', FLOWS['Módulo 6'][1], cowork_mock),
    '4.7': ('globe', FLOWS['Adendo'][1], protheus_mock),
}


def guide(title, body):
    num, _, name = title.partition(' ')
    icon, nodes, mock = GUIDE[num]
    bl = blocks(body)
    o = ['<section class="rot">']
    o.append('<div class="band"><div class="gnum">%s</div>%s<div class="tag">Guia %s</div><div class="name">%s</div><div class="obj"><b>Quando usar:</b> %s</div></div>' % (num.split('.')[1], badge(icon, 'dk lg'), num, esc(name), inline(bl['Quando usar'][0])))
    o.append(lbl('Como funciona') + flow(nodes))
    o.append(lbl('Exemplo na tela') + mock())
    o.append('<div class="pb2"></div><div class="mini">%s<span>Guia %s · %s</span></div>' % (badge(icon, 'sm'), num, esc(name)))
    o.append('<div class="g2">')
    o.append('<div>%s%s</div>' % (lbl('Passo a passo'), timeline(bl['Passos'])))
    o.append('<div>%s<div class="term">%s</div></div>' % (lbl('Prompts prontos'), prompts(bl['Prompts prontos'])))
    o.append('</div><div class="g2" style="margin-top:5mm">')
    o.append('<div class="okc"><div class="ch">%s<span class="ct">Como conferir</span></div>%s</div>' % (badge('tick', 'sm gr'), bullets(bl['Como conferir'])))
    o.append('<div class="errc"><div class="ch">%s<span class="ct">Erros comuns</span></div>%s</div>' % (badge('warn', 'sm'), bullets(bl['Erros comuns'])))
    o.append('</div>')
    for k, v in bl.items():
        if k not in ('Quando usar', 'Passos', 'Prompts prontos', 'Como conferir', 'Erros comuns'):
            o.append('<div class="tip">%s<span><b>%s:</b> %s</span></div>' % (ico('bulb'), esc(k), inline(v[0])))
    o.append('</section>')
    return ''.join(o)


CSS = B.CSS.replace('Treinamento Claude · Remo Polímeros', 'Manual de uso do Claude · Remo Polímeros') + r'''
svg.spark { color: #D97757; }
svg.sp { width: 6mm; height: 6mm; flex: none; }
.cover .logo { position: absolute; right: 18mm; top: 108mm; width: 104mm; height: 104mm; }
.cover .c2 { right: 108mm; top: 196mm; }
.cover .c3 { right: 22mm; top: 96mm; }
.cover .lock { display: flex; align-items: center; gap: 3mm; font-family: 'Source Serif 4',Georgia,serif; font-weight: 600; font-size: 15pt; margin-bottom: 14mm; }
.cover .lock svg { width: 9mm; height: 9mm; }

/* separadores e cabecalhos de secao */
.sh { display: flex; align-items: center; gap: 5mm; border-bottom: .7mm solid #141413; padding-bottom: 3mm; margin-bottom: 6mm; page-break-after: avoid; }
.sh .n { font-family: 'Source Serif 4',Georgia,serif; font-weight: 600; font-size: 34pt; line-height: 1; color: #D97757; }
.sh h2 { border: none; padding: 0; margin: 0; font-size: 20pt; }
.shs { margin: 1mm 0 0; color: #3D3D3A; font-size: 10pt; }
.sh.np { page-break-before: always; }
.lbl { margin: 7mm 0 3mm; }
.lbl::after { content: ""; flex: 1; height: .3mm; background: #D9D6CB; }
.capt { font-size: 7.8pt; color: #6B6A64; margin: 1.5mm 0 0; font-style: italic; }
.bd.gr { background: #788C5D; color: #FAF9F5; }

/* trilha de 5 passos */
.path { display: flex; align-items: flex-start; }
.pstep { flex: 1; text-align: center; position: relative; padding: 0 2mm; font-size: 8.8pt; line-height: 1.35; }
.pstep .pn { width: 9mm; height: 9mm; border-radius: 50%; background: #141413; color: #FAF9F5; font-weight: 600; font-size: 10.5pt; line-height: 9mm; margin: 0 auto 2.5mm; position: relative; z-index: 1; }
.pstep::before { content: ""; position: absolute; left: -50%; right: 50%; top: 4.3mm; height: .5mm; background: #D97757; }
.pstep:first-child::before { display: none; }
.pstep:last-child .pn { background: #D97757; color: #141413; }

/* janela ilustrada */
.win { border: .4mm solid #CFCBBE; border-radius: 3mm; overflow: hidden; background: #FAF9F5; break-inside: avoid; }
.wbar { height: 6.5mm; background: #ECE9DF; border-bottom: .3mm solid #D9D6CB; display: flex; align-items: center; gap: 1.3mm; padding: 0 3mm; font-size: 7.5pt; color: #6B6A64; }
.wbar i { width: 2.2mm; height: 2.2mm; border-radius: 50%; background: #CFCBBE; }
.wbar span { margin-left: 3mm; }
.wbar .url { background: #FAF9F5; border-radius: 2mm; padding: .4mm 3mm; }
.app { display: flex; height: 70mm; }
.side { width: 46mm; background: #1F1E1D; color: #FAF9F5; padding: 4mm 3.5mm; font-size: 8pt; }
.brand { display: flex; gap: 1.8mm; align-items: center; font-family: 'Source Serif 4',Georgia,serif; font-weight: 600; font-size: 11pt; margin-bottom: 4mm; }
.newchat { border: .3mm solid #5A5853; border-radius: 1.8mm; padding: 1.6mm 2.4mm; margin-bottom: 5mm; display: flex; align-items: center; gap: 1.5mm; }
.side .h { color: #B0AEA5; font-size: 6.8pt; letter-spacing: .1em; text-transform: uppercase; margin-bottom: 1.5mm; display: flex; align-items: center; }
.side .it { padding: 1.1mm 0; color: #D8D6CC; white-space: nowrap; overflow: hidden; }
.mainp { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 5mm 12mm; gap: 5mm; }
.greet { font-family: 'Source Serif 4',Georgia,serif; font-weight: 600; font-size: 15pt; display: flex; gap: 2.5mm; align-items: center; }
.greet svg { width: 8mm; height: 8mm; }
.inbox { width: 100%; background: #fff; border: .3mm solid #D9D6CB; border-radius: 3mm; padding: 3mm 3.5mm; }
.inbox .ph { color: #8C8A82; font-size: 9pt; margin-bottom: 5mm; }
.inrow { display: flex; align-items: center; gap: 1.6mm; }
.btn { width: 6.5mm; height: 6.5mm; border: .3mm solid #D9D6CB; border-radius: 1.6mm; padding: 1.4mm; color: #3D3D3A; }
.model { margin-left: auto; font-size: 8pt; color: #3D3D3A; border: .3mm solid #D9D6CB; border-radius: 1.6mm; padding: 1mm 2.4mm; }
.send { width: 6.5mm; height: 6.5mm; border-radius: 1.6mm; background: #D97757; color: #fff; padding: 1.4mm; }
.co { display: inline-block; width: 5.4mm; height: 5.4mm; border-radius: 50%; background: #D97757; color: #141413; font: 600 8pt/5.4mm Inter, Arial, sans-serif; text-align: center; letter-spacing: 0; flex: none; }
.side .co { margin-left: auto; }
.legend { display: grid; grid-template-columns: repeat(4, 1fr); margin-top: 4mm; }
.lg { padding: 0 3.5mm; border-left: .3mm solid #D9D6CB; font-size: 8.6pt; line-height: 1.35; color: #3D3D3A; }
.lg:first-child { border-left: none; padding-left: 0; }
.lg b { display: flex; align-items: center; gap: 1.8mm; color: #141413; font-size: 9.5pt; margin-bottom: 1mm; }

/* anatomia do prompt */
.anat { background: #141413; border-radius: 3.5mm; padding: 6mm 7mm; break-inside: avoid; }
.anat .line { font-family: 'JetBrains Mono',Consolas,monospace; font-size: 10.5pt; line-height: 2.1; color: #141413; }
.anat .seg { border-radius: 1.4mm; padding: 1mm 2mm; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.s1 { background: #E8A48C; } .s2 { background: #A9C4E2; } .s3 { background: #B9C7A3; } .s4 { background: #E8D9A8; }
.akey { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3mm; margin-top: 5mm; }
.ak { color: #D8D6CC; font-size: 8.4pt; line-height: 1.35; }
.ak b { display: block; color: #FAF9F5; font-size: 9.5pt; margin-bottom: .8mm; }
.ak i { display: block; height: 1.4mm; border-radius: 1mm; margin-bottom: 2mm; }
.vs { display: grid; grid-template-columns: 1fr auto 1.6fr; gap: 4mm; align-items: center; margin-top: 4mm; }
.vsb { border-radius: 3mm; padding: 3.5mm 4mm; font-size: 8.8pt; }
.vsb .pl { color: #6B6A64; }
.vsb .mono { font-family: 'JetBrains Mono',Consolas,monospace; font-size: 8.6pt; margin: 1mm 0 2mm; }
.vsb.bad { background: #F0EEE6; border: .4mm dashed #B0AEA5; }
.vsb.good { background: #E4EADB; border: .4mm solid #788C5D; }
.vsb .res { display: flex; gap: 1.5mm; align-items: center; font-weight: 600; }
.vsb .res svg { width: 4mm; height: 4mm; }

/* conversa ilustrada */
.chatm { padding: 5mm 7mm; }
.u { margin-left: auto; width: fit-content; max-width: 80%; background: #ECE9DF; border-radius: 3mm; padding: 2.6mm 3.6mm; margin-bottom: 4mm; font-size: 9pt; }
.chips { display: flex; gap: 1.5mm; margin-bottom: 1.8mm; flex-wrap: wrap; }
.chip { display: inline-flex; gap: 1.3mm; align-items: center; border: .3mm solid #D9D6CB; background: #fff; border-radius: 1.6mm; padding: .9mm 2.2mm; font-size: 8pt; }
svg.ci { width: 3.6mm; height: 3.6mm; color: #B5573A; }
.a { display: flex; gap: 2.6mm; align-items: flex-start; max-width: 90%; font-size: 9pt; }
.tx { flex: 1; }
table.mt { width: auto; margin: 2mm 0 0; font-size: 8.2pt; }
table.mt th { background: #ECE9DF; color: #141413; padding: 1.2mm 3mm; }
table.mt td { padding: 1.2mm 3mm; white-space: normal; font-weight: 400; }
table.mt td:first-child { font-weight: 600; }
.iter { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0; }
.itc { padding: 0 4mm; border-left: .3mm solid #D9D6CB; font-size: 8.8pt; }
.itc:first-child { border-left: none; padding-left: 0; }
.itc .pn { display: inline-block; width: 6mm; height: 6mm; border-radius: 50%; background: #D97757; font-weight: 600; text-align: center; line-height: 6mm; margin-bottom: 1.5mm; }

/* cowork e protheus */
.cow { display: flex; align-items: center; gap: 2mm; break-inside: avoid; }
.fold { flex: 1; border: .4mm solid #CFCBBE; border-radius: 3mm; padding: 3.5mm 4mm; background: #FAF9F5; font-size: 8.6pt; }
.fold.ok { background: #E4EADB; border-color: #788C5D; }
.fh { font-weight: 600; letter-spacing: .1em; text-transform: uppercase; font-size: 7.4pt; color: #6B6A64; margin-bottom: 2mm; }
.fi { display: flex; align-items: center; gap: 1.6mm; padding: .8mm 0; }
.colc { flex: 1.25; }
.perm { background: #141413; color: #FAF9F5; border-radius: 3mm; padding: 4mm; font-size: 8.6pt; }
.pt { display: flex; align-items: center; gap: 1.6mm; margin-bottom: 1.5mm; }
.pt svg.ci { color: #D97757; }
.pb { display: flex; align-items: center; gap: 2mm; margin-top: 3mm; flex-wrap: wrap; }
.b1 { background: #D97757; color: #141413; font-weight: 600; border-radius: 1.6mm; padding: 1mm 3mm; }
.b2 { border: .3mm solid #8C8A82; border-radius: 1.6mm; padding: 1mm 3mm; }
.hintc { font-size: 7.6pt; color: #D97757; font-weight: 600; display: inline-flex; align-items: center; gap: 1mm; }
.pro { display: flex; }
.form { flex: 1; padding: 4.5mm 5mm; }
.ft2 { font-weight: 600; font-size: 10.5pt; margin-bottom: 3mm; }
.flds { display: grid; grid-template-columns: 1fr 1fr; gap: 2.4mm 4mm; }
.fld label { display: block; font-size: 7.2pt; color: #6B6A64; margin-bottom: .6mm; }
.val { border: .4mm solid #D97757; background: #FBEDE7; border-radius: 1.4mm; padding: 1.2mm 2.2mm; font-size: 8.6pt; }
.fld:last-child .val { border: .4mm dashed #B0AEA5; background: #fff; color: #8C8A82; }
.acts { display: flex; align-items: center; gap: 2mm; margin-top: 4mm; font-size: 8.6pt; }
.save { background: #141413; color: #FAF9F5; font-weight: 600; border-radius: 1.6mm; padding: 1.2mm 4mm; }
.acts .hintc { color: #B5573A; }
.cside { width: 58mm; background: #1F1E1D; color: #FAF9F5; padding: 4mm; font-size: 8.4pt; }
.u2 { background: #3A3936; border-radius: 2.4mm; padding: 2.2mm 2.8mm; margin-bottom: 2.5mm; font-family: 'JetBrains Mono',Consolas,monospace; font-size: 7.8pt; }
.a2 { color: #D8D6CC; line-height: 1.4; }

/* guia: pagina 2 */
.pb2 { page-break-before: always; }
.mini { display: flex; align-items: center; gap: 2.5mm; font-weight: 600; font-size: 10pt; border-bottom: .7mm solid #141413; padding-bottom: 2.5mm; }
.g2 { display: grid; grid-template-columns: 1fr 1fr; gap: 7mm; }
ol.tl { list-style: none; margin: 0; padding: 0; counter-reset: n; }
ol.tl li { counter-increment: n; position: relative; padding: .4mm 0 4mm 9.5mm; break-inside: avoid; }
ol.tl li::before { content: counter(n); position: absolute; left: 0; top: 0; width: 6mm; height: 6mm; border-radius: 50%; background: #D97757; color: #141413; font-weight: 600; font-size: 8.5pt; text-align: center; line-height: 6mm; }
ol.tl li::after { content: ""; position: absolute; left: 2.8mm; top: 6.6mm; bottom: .6mm; width: .4mm; background: #D9D6CB; }
ol.tl li:last-child::after { display: none; }
ol.tl li.warn::before { content: "!"; background: #141413; color: #D97757; }
ol.tl li.warn b { color: #B5573A; }
.term { background: #141413; color: #FAF9F5; border-radius: 3.5mm; padding: 4.5mm 5mm 2.5mm; break-inside: avoid; }
.pi { margin-bottom: 3mm; }
.pl { font-size: 7.2pt; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: #D97757; }
.pc { font-family: 'JetBrains Mono',Consolas,monospace; font-size: 8.2pt; line-height: 1.4; background: #262624; border-radius: 1.6mm; padding: 1.8mm 2.6mm; margin-top: .8mm; }
.okc { background: #E4EADB; border-radius: 3.5mm; padding: 4mm 4.5mm; break-inside: avoid; }
.okc ul.plain li::before { background: #788C5D; }
.errc { background: #FBEDE7; border-left: 1.4mm solid #D97757; border-radius: 0 3.5mm 3.5mm 0; padding: 4mm 4.5mm; break-inside: avoid; }
.tip { margin-top: 5mm; }
.rot .band { margin-bottom: 0; }
table.wrap td:first-child { white-space: normal; width: 38%; }
table.pr td:first-child { width: 27%; white-space: normal; }
td .q { background: #F0EEE6; }
tr.grp td { background: #141413; color: #FAF9F5; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; font-size: 7.6pt; padding: 1.6mm 3mm; }
.toc { display: grid; grid-template-columns: 1fr 1fr; gap: 0 8mm; }
.toc div { display: flex; gap: 2.5mm; align-items: center; font-size: 9.5pt; padding: 2mm 0; border-bottom: .3mm solid #D9D6CB; }
'''

b = []
b.append('<div class="cover"><div class="barv"></div>%s<div class="c2"></div><div class="c3"></div><div class="lock">%s Claude</div><div class="eyebrow">Remo Polímeros · Manual interno</div><h1>Manual de uso<br>do Claude</h1><p>Regras, passos e prompts prontos para as tarefas do dia a dia.</p><div class="foot">Versão de 26/11/2026 · Para consulta depois do treino</div></div>' % (spark('spark logo'), spark('spark')))

# 1 como usar
b.append(sec_head('1', 'Como usar este manual', intro))
st = [t for t, _ in tree(secs['1. Como usar este manual'])]
b.append('<div class="path">%s</div>' % ''.join('<div class="pstep"><div class="pn">%d</div>%s</div>' % (i + 1, inline(t)) for i, t in enumerate(st)))
b.append(lbl('2 · As 4 regras de uso') + '<div class="rules">' + ''.join('<div class="rule">%s<span>%s</span></div>' % (badge(i), inline(t)) for i, (t, _) in zip(['lock', 'check', 'plane', 'link'], tree(secs['2. As 4 regras de uso']))) + '</div>')
b.append('<div class="tip">%s<span>O Claude prepara. Você confere e decide.</span></div>' % ico('bulb'))
toc = ''.join('<div>%s<span><b>%s</b> %s</span></div>' % (badge(GUIDE[t.split(' ')[0]][0], 'sm'), t.split(' ')[0], esc(t.split(' ', 1)[1])) for t in secs if re.match(r'4\.\d', t))
b.append(lbl('4 · Guias por tarefa') + '<div class="toc">%s</div>' % toc)

# 2 primeiros passos
s3 = blocks(secs['3. Primeiros passos'])
parts = [re.match(r'\*\*(.+?):\*\*\s*(.*)', t).groups() for t, _ in tree('\n'.join(s3['As partes da tela']))]
b.append(sec_head('3', 'Primeiros passos', 'A tela, o prompt e o ajuste da resposta.').replace('class="sh"', 'class="sh np"'))
b.append(lbl('A tela do Claude'))
side = '<div class="side"><div class="brand">%s Claude</div><div class="newchat">%s Novo chat<span class="co">1</span></div><div class="h">Histórico<span class="co">2</span></div><div class="it">Relatório de pedidos</div><div class="it">E-mail para o cliente</div><div class="it">Comparar duas planilhas</div><div class="it">Dados do PDF</div></div>' % (spark('spark sp'), ico('plus', 'i ci'))
mainp = '<div class="mainp"><div class="greet">%s Como posso ajudar?</div><div class="inbox"><div class="ph">Escreva o seu pedido aqui…</div><div class="inrow"><span class="btn">%s</span><span class="co">3</span><span class="model">Modelo ▾</span><span class="co">4</span><span class="send">%s</span></div></div></div>' % (spark('spark'), ico('plus'), ico('up'))
b.append('<div class="win"><div class="wbar"><i></i><i></i><i></i><span>Claude</span></div><div class="app">%s%s</div></div><p class="capt">Ilustração simplificada. A tela real pode ter mais opções.</p>' % (side, mainp))
b.append('<div class="legend">%s</div>' % ''.join('<div class="lg"><b><span class="co">%d</span>%s</b>%s</div>' % (i + 1, esc(a), esc(cap(d))) for i, (a, d) in enumerate(parts)))

rows = table_rows(secs['3. Primeiros passos'])
b.append(lbl('As 4 partes de um prompt bom'))
segs = ['Trabalho na Remo Polímeros.', 'Responda este e-mail', 'em tom formal, em até 5 linhas,', 'e informe que o retorno sai em 2 dias.']
b.append('<div class="anat"><div class="line">%s</div><div class="akey">%s</div></div>' % (
    ' '.join('<span class="seg s%d">%s</span>' % (i + 1, esc(s)) for i, s in enumerate(segs)),
    ''.join('<div class="ak"><i class="s%d"></i><b>%d. %s</b>%s</div>' % (i + 1, i + 1, esc(r[0]), esc(r[1])) for i, r in enumerate(rows))))
b.append('<div class="vs"><div class="vsb bad"><div class="pl">Prompt fraco</div><div class="mono">Responda este e-mail.</div><div class="res">%s Resposta genérica</div></div>%s<div class="vsb good"><div class="pl">Prompt bom</div><div class="mono">Trabalho na Remo Polímeros. Responda este e-mail em tom formal, em até 5 linhas, e informe que o retorno sai em 2 dias.</div><div class="res">%s Resposta no tom e no tamanho certos</div></div></div>' % (ico('x'), B.ARROW, ico('tick')))

adj = [t for t, _ in tree('\n'.join(s3['Como ajustar a resposta']))]
b.append(lbl('Como ajustar a resposta') + '<div class="iter">%s</div>' % ''.join('<div class="itc"><span class="pn">%d</span><div>%s</div></div>' % (i + 1, inline(t)) for i, t in enumerate(adj)))

# 3 guias
first = True
for t in secs:
    if re.match(r'4\.\d', t):
        b.append(guide(t, secs[t]))

# 4 aprender sozinho
s5 = secs['5. Como aprender sozinho']
b.append(sec_head('5', 'Como aprender sozinho', s5.split('\n')[0]).replace('class="sh"', 'class="sh np"'))
b.append('<table class="wrap"><thead><tr><th>Situação</th><th>Pergunte ao Claude</th></tr></thead><tbody>%s</tbody></table>' % ''.join('<tr><td>%s</td><td>%s</td></tr>' % (esc(r[0]), inline(r[1])) for r in table_rows(s5)))

# 5 prompts prontos, agrupados
s6 = secs['6. Prompts prontos']
b.append(sec_head('6', 'Prompts prontos', s6.split('\n')[0]).replace('class="sh"', 'class="sh np"'))
out, last = [], None
for r in table_rows(s6):
    g, _, sub = r[0].partition(': ')
    if g != last:
        out.append('<tr class="grp"><td colspan="2">%s</td></tr>' % esc(g))
        last = g
    out.append('<tr><td>%s</td><td>%s</td></tr>' % (esc(cap(sub)), inline(r[1])))
b.append('<table class="pr"><tbody>%s</tbody></table>' % ''.join(out))

body_html = re.sub(r'(?<![\w/])e-mail(s?)', r'<span style="white-space:nowrap">e-mail\1</span>', '\n'.join(b))
doc = '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Manual de uso do Claude - Remo Polímeros</title><style>%s</style></head><body>%s</body></html>' % (CSS, body_html)
open(os.path.join(here, 'manual2.html'), 'w', encoding='utf-8').write(doc)
print('manual2 ok', len(doc))
