"""Põe em negrito as palavras-chave do texto de leitura do manual (<b class="kw">).

Só muda a marcação: as palavras continuam as mesmas. Regras:
- só dentro do <main> (as telas), nunca no menu, nos títulos, nos botões, nos links nem nos cards de prompt;
- no máximo MAX palavras-chave por bloco de texto (parágrafo, item de lista, definição), para o negrito ajudar e não poluir;
- cada palavra-chave só uma vez por bloco.
Para mudar o que fica em negrito, edite a lista KW.
"""
import re
from html.parser import HTMLParser

# da mais longa para a mais curta (a busca tenta nessa ordem)
KW = [
    'números, nomes e datas', 'uma coisa de cada vez', 'preferências pessoais', 'conferência humana',
    'relatório de exemplo', 'planilha original', 'conta da empresa', 'antes de enviar', 'antes de usar',
    'não encontrado', 'arquivo-modelo', 'mesmo chat', 'chat novo', 'Não envie', 'não envie', 'Não salve',
    'não salve', 'Não apague', 'não apague', 'obrigatórias', 'obrigatória', 'obrigatório', 'colchetes',
    'Configurações › Geral', 'uma cópia', 'pasta de teste', 'Power BI', 'Protheus', 'Excel', 'Word', '.xlsx', '.csv', '.docx',
    '“+”', '“Criar”', '2 totais', 'incerto', 'Confira', 'confira', 'Compare', 'compare', 'Nunca', 'nunca', 'Enter', 'Copiar',
]
MAX = 2
SKIP_TAGS = {'a', 'button', 'b', 'strong', 'h1', 'h2', 'h3', 'h4', 'script', 'style', 'svg', 'kbd', 'code',
             'mark', 'nav', 'header', 'footer', 'input', 'textarea', 'select', 'option', 'small', 'title', 'dt'}
SKIP_CLASS = {'pcard', 'pt', 'pl', 'tabs', 'lbl', 'mono', 'skfile', 'skl', 'tsay', 'ttb', 'hs', 'sg', 'sgs',
              'kf', 'chips', 'chip', 'win', 'scr', 'tela', 'anat', 'vsb', 'skv', 'q', 'hcl', 'bubble', 'tag',
              'ob', 'pn2', 'pnav', 'fs', 'gnum', 'crumb', 'bc'}
BLOCK = {'p', 'li', 'dd', 'td', 'div', 'span', 'label'}
VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'wbr', 'path', 'rect', 'circle', 'line', 'polyline', 'polygon'}
RX = re.compile(r'(?<![\w\[\]-])(' + '|'.join(re.escape(k) for k in KW) + r')(?![\w-])')


class _P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out, self.stack = [], []   # stack: [tag, skip, block_state]

    def _skip(self):
        return any(s[1] for s in self.stack)

    def _block(self):
        for s in reversed(self.stack):
            if s[2] is not None:
                return s[2]
        return None

    def handle_starttag(self, tag, attrs):
        self.out.append(self.get_starttag_text())
        if tag in VOID:
            return
        cls = set((dict(attrs).get('class') or '').split())
        skip = tag in SKIP_TAGS or bool(cls & SKIP_CLASS)
        blk = {'n': 0, 'seen': set()} if tag in ('p', 'li', 'dd', 'td') else None
        self.stack.append([tag, skip, blk])

    def handle_startendtag(self, tag, attrs):
        self.out.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        self.out.append('</%s>' % tag)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        blk = self._block()
        if self._skip() or blk is None or blk['n'] >= MAX:
            self.out.append(data)
            return

        def rep(m):
            k = m.group(1).lower()
            if blk['n'] >= MAX or k in blk['seen']:
                return m.group(0)
            blk['n'] += 1
            blk['seen'].add(k)
            return '<b class="kw">%s</b>' % m.group(1)
        self.out.append(RX.sub(rep, data))

    def handle_entityref(self, name):
        self.out.append('&%s;' % name)

    def handle_charref(self, name):
        self.out.append('&#%s;' % name)

    def handle_comment(self, data):
        self.out.append('<!--%s-->' % data)

    def handle_decl(self, decl):
        self.out.append('<!%s>' % decl)

    def unknown_decl(self, data):
        self.out.append('<![%s]>' % data)


def marcar(page):
    a = page.index('<main')
    b = page.index('</main>')
    p = _P()
    p.feed(page[a:b])
    p.close()
    return page[:a] + ''.join(p.out) + page[b:]
