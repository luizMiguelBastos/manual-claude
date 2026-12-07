## Manual de uso do Claude

Este manual é para consulta depois do treino. Ele reúne as regras, os passos e os prompts de cada tarefa vista nos encontros.

### 1. Como usar este manual

1. Procure a tarefa na seção 4, Guias por tarefa.
2. Siga os passos numerados do guia.
3. Copie um prompt pronto e troque os dados pelo seu caso.
4. Confira o resultado com a lista "Como conferir".
5. Se o resultado não servir, use a seção 5, Como aprender sozinho.

### 2. As 4 regras de uso

1. **Só a conta da empresa.** Nunca use a conta pessoal.
2. **Confira todo número** antes de enviar.
3. **Quem envia responde** pelo conteúdo.
4. **Não compartilhe** chat nem link sem necessidade.

O Claude prepara. Você confere e decide.

### 3. Primeiros passos

**As partes da tela:**

- **Chat novo:** começa uma conversa do zero.
- **Histórico:** guarda as conversas anteriores.
- **Botão de anexo:** envia planilhas, PDFs, imagens e documentos.
- **Escolha do modelo:** define qual modelo do Claude responde.

**As 4 partes de um prompt bom:**

| Parte | O que escrever | Exemplo |
| --- | --- | --- |
| Contexto | Quem você é e qual a situação | Trabalho na Remo Polímeros. |
| Tarefa | O que o Claude deve fazer | Responda este e-mail. |
| Formato | Tom, tamanho e tipo de saída | Em tom formal, em até 5 linhas. |
| Modelo a seguir | Um modelo ou um dado a incluir | Informe que o retorno sai em 2 dias. |

**Como ajustar a resposta:**

1. Continue no mesmo chat. Não comece de novo.
2. Peça a mudança em uma frase. Exemplo: "Mais curto. Sem a saudação."
3. Repita até o resultado servir.

### 4. Guias por tarefa

Cada guia tem a mesma forma: quando usar, passos, prompts prontos, como conferir e erros comuns.

### 4.1 Planilhas: analisar, criar fórmula e gerar .xlsx

**Quando usar:** você tem uma planilha exportada do Protheus ou do Power BI e precisa de uma análise, de uma fórmula ou de um relatório.

**Passos:**

1. Exporte a planilha do Protheus ou do Power BI.
2. Anexe a planilha no chat.
3. Para um relatório, anexe também um relatório pronto como modelo.
4. Escreva o pedido com um dos prompts abaixo.
5. Baixe o arquivo .xlsx e abra no Excel.
6. Confira o resultado.

**Prompts prontos:**

- Analisar: "Qual o total de pedidos e o valor total por cliente?"
- Limpar: "Padronize as datas, remova as linhas duplicadas e as colunas vazias."
- Fórmula: "Crie uma fórmula que some os valores da coluna C quando a coluna A for igual a um cliente."
- Relatório: "Monte o relatório no mesmo formato deste modelo e gere o arquivo .xlsx."

**Como conferir:**

- Compare 2 totais do arquivo gerado com a planilha original.
- Teste a fórmula no Excel com um caso que você conhece.

**Erros comuns:**

- O Claude pode errar uma soma longa. Confira os totais.
- O relatório saiu em outro formato. Anexe um modelo.
- A planilha tem datas em formatos diferentes ou linhas duplicadas. Peça a limpeza antes da análise.

### 4.2 Comparar duas planilhas

**Quando usar:** você precisa conferir duas listas ou dois sistemas e achar as diferenças.

**Passos:**

1. Anexe as duas planilhas no mesmo chat.
2. Informe a chave: a coluna que liga as duas planilhas. Exemplo: o número do pedido.
3. Informe os campos que precisam ser iguais.
4. Peça a lista de divergências.
5. Peça um arquivo .xlsx só com as divergências.
6. Confira por amostragem.

**Prompts prontos:**

- Por chave: "Compare as duas planilhas pelo número do pedido. Liste os pedidos que faltam, os duplicados e os que têm valores diferentes."
- Com tabela de referência: "Compare cada pedido com a tabela de referência. Marque os pedidos fora da tabela."
- Resultado: "Gere um .xlsx só com as divergências, com uma coluna de motivo."

**Como conferir:**

- Confira 2 divergências nas planilhas originais.
- Confira 2 linhas sem divergência nas planilhas originais.

**Erros comuns:**

- Você não informou a chave. O Claude escolhe uma coluna errada.
- O Claude disse que não há diferenças. Confira por amostragem antes de aceitar.

### 4.3 PDF e imagem: tirar os dados para uma tabela

**Quando usar:** você digita dados de um PDF, de uma foto ou de um print.

**Passos:**

1. Anexe o PDF ou a imagem no chat.
2. Liste os campos que você quer extrair.
3. Informe o formato da tabela. Exemplo: uma linha por produto.
4. Para vários documentos, anexe todos e peça uma só planilha.
5. Peça ao Claude para marcar os campos incertos.
6. Confira os campos com o documento original.

**Prompts prontos:**

- Resumir: "Resuma este documento em 5 linhas."
- Extrair: "Extraia CNPJ, razão social, número do documento, data, produtos, quantidades e valores numa tabela."
- Juntar: "Extraia os mesmos campos dos 3 documentos e junte numa só planilha .xlsx, uma linha por produto."
- Campos incertos: "Algum campo ficou ilegível ou incerto? Marque esses campos."

**Como conferir:**

- Compare 3 campos da planilha com os documentos originais.
- Confira primeiro os números: CNPJ, quantidades e valores.

**Erros comuns:**

- O PDF é escaneado com baixa qualidade. O campo sai errado ou em branco.
- O documento tem texto manuscrito. O Claude lê com erro.
- Os documentos têm layouts diferentes. Liste os mesmos campos para todos.

### 4.4 Preencher um modelo Word

**Quando usar:** você preenche uma ficha ou um formulário da empresa com informações que chegam sem padrão.

**Passos:**

1. Cole no chat a mensagem ou o e-mail com as informações.
2. Peça ao Claude para organizar as informações em campos.
3. Complete o que o Claude marcar como faltando.
4. Anexe o modelo Word da empresa.
5. Peça o preenchimento e o arquivo .docx.
6. Abra o arquivo no Word e confira.
7. Se precisar, peça a versão em PDF.

**Prompts prontos:**

- Padronizar: "Organize estas informações em campos: cliente, assunto, produto, quantidade e prazo. Marque o que estiver faltando."
- Preencher: "Preencha este modelo com as informações organizadas. Mantenha o layout e gere o arquivo .docx."
- O que falta: "Que informações faltam para preencher este modelo?"

**Como conferir:**

- Confira nomes, datas e números no documento gerado.
- Confira se o layout do modelo não mudou.

**Erros comuns:**

- Faltou uma informação. O Claude pode preencher o campo com um dado inventado. Peça para marcar o que falta.
- O layout mudou. Escreva "mantenha o layout" no prompt.

### 4.5 Escrever e revisar um e-mail

**Quando usar:** você escreve um e-mail ou precisa revisar um texto antes de enviar.

**Passos:**

1. Informe a situação e o destinatário.
2. Informe o tom e o tamanho.
3. Peça o e-mail.
4. Ajuste no mesmo chat. Exemplo: "Deixe mais cordial."
5. Confira nomes, datas e números.
6. Copie o texto e envie pelo seu e-mail.

**Prompts prontos:**

- Escrever: "Escreva um e-mail formal ao cliente informando um atraso de 3 dias na entrega, em até 6 linhas."
- Ajustar: "Deixe mais cordial."
- Revisar: "Corrija a ortografia e deixe as frases mais curtas. Liste o que você mudou."
- Modelo: "Escreva um modelo de e-mail para eu usar toda vez que [situação]."

**Como conferir:**

- Leia o e-mail inteiro antes de enviar.
- Confira nomes, datas, prazos e valores.

**Erros comuns:**

- O tom saiu errado. Informe o tom, o tamanho e o destinatário no prompt.
- O e-mail tem um dado que você não informou. Apague o dado ou confirme antes de enviar.

### 4.6 Cowork: trabalhar com uma pasta de arquivos

**Quando usar:** você repete a mesma tarefa com vários arquivos, um por um.

**Passos:**

1. Aviso: no primeiro teste, use uma cópia da pasta. Não use a pasta original.
2. Abra o Cowork.
3. Libere só a pasta da tarefa. O Claude só alcança a pasta liberada.
4. Peça o plano antes da execução.
5. Peça a tarefa.
6. Leia cada pedido de permissão antes de aprovar.
7. Abra a pasta e confira os arquivos.

**Prompts prontos:**

- Plano: "Antes de executar, descreva o plano em passos."
- Organizar: "Organize esta pasta em subpastas por tipo de documento e crie uma planilha com o índice dos arquivos."
- Um arquivo por item: "Com a planilha de pedidos, gere um arquivo .xlsx para cada cliente, com os pedidos dele e o total."
- Agendar: "Toda segunda, às 8h, gere o índice desta pasta."

**Como conferir:**

- Confira se todos os arquivos esperados foram criados.
- Abra 2 arquivos e compare com a origem.

**Erros comuns:**

- Você aprovou sem ler. Leia cada pedido de permissão.
- O Cowork pediu para apagar arquivos. Nunca aprove a exclusão sem conferir.
- Você liberou uma pasta grande demais. Libere só a pasta da tarefa.

**Skills e tarefas agendadas:** uma skill é uma instrução pronta para uma tarefa repetida, publicada pela empresa. Uma tarefa agendada executa o mesmo pedido num dia e horário fixos.

### 4.7 Preencher uma tela do Protheus com o Claude in Chrome

**Quando usar:** você preenche uma tela do Protheus com dados de outro documento.

**Passos:**

1. Aviso: o Claude nunca clica em "Salvar", "Confirmar" ou "Efetivar". Quem grava é você.
2. Abra o Protheus no navegador.
3. Confirme que só o endereço do Protheus está liberado na extensão.
4. Abra o documento de origem. Use só documentos de origem conhecida.
5. Abra a tela de inclusão no Protheus.
6. Peça o preenchimento com "não salve" escrito no prompt.
7. Revise cada campo com o documento ao lado.
8. Corrija o que estiver errado.
9. Clique em "Salvar".

**Prompts prontos:**

- Preencher: "Preencha esta tela com os dados do PDF. Não salve."
- Origem dos dados: "Liste os campos que você preencheu e de onde tirou cada valor."
- Campos vazios: "Que campos desta tela você não conseguiu preencher, e por quê?"

**Como conferir:**

- Revise cliente, produto, quantidade, preço, prazo e condição de pagamento.
- Compare cada campo com o documento de origem antes de gravar.

**Erros comuns:**

- Código de produto parecido com outro.
- Unidade errada: kg ou t.
- Data no formato errado.
- Documento de origem desconhecida. Ele pode conter instruções escondidas. Não envie ao Claude.

### 5. Como aprender sozinho

O Claude ensina a usar o próprio Claude. Quem testa e pergunta aprende mais rápido.

| Situação | Pergunte ao Claude |
| --- | --- |
| Você não sabe se o Claude faz uma tarefa | "Eu trabalho com [sua rotina]. Em que tarefas você pode me ajudar?" |
| O prompt não deu certo | "Meu prompt não deu certo. Como eu melhoro?" |
| Você quer fazer uma tarefa mais rápido | "Eu faço [tarefa] todo dia. Como você pode me ajudar a fazer mais rápido?" |
| Você tem uma planilha nova | "Que análises você pode fazer com esta planilha?" |
| Você não entende uma fórmula | "Explique esta fórmula passo a passo." |
| Você vai comparar duas planilhas | "Que coluna eu uso como chave para comparar estas duas planilhas?" |
| Você quer ter certeza de uma comparação | "Como eu confiro se você não deixou passar nenhuma diferença?" |
| Você tem um documento novo | "Que informações você consegue extrair deste documento?" |
| Você repete a mesma extração | "Que prompt eu uso para extrair estes campos de todo documento deste tipo?" |
| Você quer manter o tom dos e-mails | "Como eu peço para você manter o tom formal da empresa?" |
| Você tem uma pasta de arquivos | "O que você consegue fazer com os arquivos desta pasta?" |
| Você quer repetir uma tarefa do Cowork | "Como eu transformo esta tarefa numa tarefa agendada?" |

### 6. Prompts prontos

Todos os prompts do manual num só lugar. Troque os dados pelo seu caso.

| Tarefa | Prompt |
| --- | --- |
| Planilha: analisar | "Qual o total de pedidos e o valor total por cliente?" |
| Planilha: limpar | "Padronize as datas, remova as linhas duplicadas e as colunas vazias." |
| Planilha: fórmula | "Crie uma fórmula que some os valores da coluna C quando a coluna A for igual a um cliente." |
| Planilha: relatório | "Monte o relatório no mesmo formato deste modelo e gere o arquivo .xlsx." |
| Comparar: por chave | "Compare as duas planilhas pelo número do pedido. Liste os pedidos que faltam, os duplicados e os que têm valores diferentes." |
| Comparar: referência | "Compare cada pedido com a tabela de referência. Marque os pedidos fora da tabela." |
| Comparar: resultado | "Gere um .xlsx só com as divergências, com uma coluna de motivo." |
| PDF: resumir | "Resuma este documento em 5 linhas." |
| PDF: extrair | "Extraia CNPJ, razão social, número do documento, data, produtos, quantidades e valores numa tabela." |
| PDF: juntar | "Extraia os mesmos campos dos 3 documentos e junte numa só planilha .xlsx, uma linha por produto." |
| PDF: campos incertos | "Algum campo ficou ilegível ou incerto? Marque esses campos." |
| Word: padronizar | "Organize estas informações em campos: cliente, assunto, produto, quantidade e prazo. Marque o que estiver faltando." |
| Word: preencher | "Preencha este modelo com as informações organizadas. Mantenha o layout e gere o arquivo .docx." |
| E-mail: escrever | "Escreva um e-mail formal ao cliente informando um atraso de 3 dias na entrega, em até 6 linhas." |
| E-mail: revisar | "Corrija a ortografia e deixe as frases mais curtas. Liste o que você mudou." |
| Cowork: plano | "Antes de executar, descreva o plano em passos." |
| Cowork: organizar | "Organize esta pasta em subpastas por tipo de documento e crie uma planilha com o índice dos arquivos." |
| Cowork: um arquivo por item | "Com a planilha de pedidos, gere um arquivo .xlsx para cada cliente, com os pedidos dele e o total." |
| Cowork: agendar | "Toda segunda, às 8h, gere o índice desta pasta." |
| Protheus: preencher | "Preencha esta tela com os dados do PDF. Não salve." |
| Protheus: origem dos dados | "Liste os campos que você preencheu e de onde tirou cada valor." |
