# Gerador do manual

O site não é escrito à mão. Estes arquivos geram o `index.html` e a pasta `assets/`.

## Como gerar o site

Na pasta do repositório, com Python 3 instalado:

```
python gerador/site2.py .
```

O comando reescreve `index.html`, `identidade.html`, `404.html`, `assets/style.css`, `assets/app.js`, `assets/tour.js`, `assets/favicon.svg` e copia os áudios para `assets/tour/`. Depois é só conferir, fazer o commit e o push.

## O que é cada arquivo

| Arquivo | Para que serve |
|---|---|
| `site2.py` | O programa principal. Tem o texto dos 7 guias, Regras, Primeiros passos, Skills, Aprender sozinho e Exemplos de prompt. |
| `identidade-*.css` | A identidade visual “Papel e Pixel”: cores, fontes, espaços e componentes. `identidade-base.css` tem os tokens (bloco `:root`) e as peças comuns; os outros são por área (início, guias, páginas, biblioteca, vídeo) e `identidade-fim.css` fecha com foco, movimento reduzido e impressão. Ficam fora de camada e vencem o legado. |
| `site2.css`, `css_final.css`, `css_tour.css` | Os estilos antigos (legado). Entram em `assets/style.css` dentro de `@layer legado`, antes da identidade. Ainda servem para a impressão e para o que a identidade não redefine. |
| `identidade_pagina.py` | Gera `identidade.html`, a página de exemplos da identidade, com os componentes reais copiados do `index.html`. O `site2.py` chama no fim. |
| `site2.js` | A navegação, a busca, o copiar, os favoritos e a lista de conferência. Vira `assets/app.js`. |
| `tour.js` | O guia animado com o mascote do Claude (“Conheça o manual em 2 minutos”). O roteiro das 9 cenas está no começo do arquivo. |
| `tour_audio/` | A narração do guia, um MP3 por cena (`1.mp3` a `9.mp3`). |
| `build2.py`, `build_manual2.py` | Peças compartilhadas: ícones, fluxos, ilustrações das telas e estilos de base. |
| `manual.md` | Texto de apoio lido pelo `build_manual2.py` (tabela de “Aprender sozinho”). |
| `og_build.py` | Gera a imagem de prévia do link (`assets/og.png`) e os ícones PNG. Usa o Edge instalado: `python gerador/og_build.py .` |

## Para mudar o conteúdo

- Texto de um guia: edite a lista `G` em `site2.py`.
- Fala ou cena do guia animado: edite a lista `S` em `tour.js`. Se a fala mudar, regrave o MP3 daquela cena em `tour_audio/`.
- Depois de qualquer mudança, rode o comando de gerar e abra o `index.html` para conferir.
