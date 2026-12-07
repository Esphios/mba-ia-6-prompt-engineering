# Histórico do Capítulo 2

Este arquivo preserva contexto editorial, trechos removidos da aula principal e dados temporais que envelhecem rápido.

## Recuperação da fonte principal

O conteúdo deste capítulo foi recuperado a partir de material antigo associado ao arquivo `lesson.md`. A nomenclatura canônica permaneceu `conceitos-importantes.md`, para manter alinhamento com o nome da pasta.

Os logs locais do Codex preservam uma fase anterior em `2026-04-03` em que a pasta parecia conter apenas `conceitos-importantes.md` vazio. Naquele momento, foram criados arquivos provisórios de alinhamento, incluindo:

- `README.md`
- `AGENTS.md`
- `lesson.md`
- `history.md`

Depois, o conteúdo real da aula foi recuperado e o uso de `lesson.md` deixou de ser o caminho canônico.

## O que saiu da aula principal

Foram movidos para `history.md`:

- números específicos de janela de contexto por modelo;
- comparações datadas entre provedores;
- percentuais e TTLs de cache específicos de fornecedor;
- exemplos narrativos longos que serviam mais como memória de aula do que como teoria estável.

## Dados temporais preservados

O material recuperado mencionava, entre outros exemplos:

- GPT-3 com janela de 2.048 tokens;
- comparações com famílias mais novas de modelos;
- OpenAI com cache automático e desconto aproximado;
- Gemini com cache explícito, TTL e desconto aproximado.

Esses pontos foram removidos da aula principal porque tendem a mudar com o tempo.

## Ajuste de documentação

A reorganização atual consolidou o papel de cada arquivo:

- `README.md`: estrutura e uso do capítulo;
- `conceitos-importantes.md`: explicação aprofundada;
- `history.md`: memória histórica e dados datados;
- `AGENTS.md`: instruções curtas para agentes.

## Atualização a partir da transcrição

Em `2026-04-24`, o material principal foi sincronizado novamente com `2. Transcript - Conceitos importantes.md`, mantendo a transcrição intacta. Foram reforçados pontos que estavam resumidos demais:

- crescimento de custo, memória e latência conforme a janela de contexto aumenta;
- simplificação didática de custo relativo próximo de `O(n²)` e observação de cache miss;
- distinção entre janela de contexto, parâmetros, treinamento e qualidade real do modelo;
- sumarização com modelo potencialmente mais barato, persistência de resumo e reinjeção no fluxo;
- sliding window com descarte ou arquivamento do que sai da janela ativa;
- diferença entre prompt caching do provedor e cache de aplicação;
- demonstração de batch prompting com logs, sessões, buffer, `id` por item, JSONL e controle de tokens de saída.

Os exemplos foram preservados como scripts Python e deixaram de ser apenas leituras impressas. Em seguida, os exemplos `2`, `3` e `4` foram convertidos para chamadas reais a LLM via OpenAI, mantendo `1-context-window-budget.py` como calculadora local porque o conceito central é orçamento de tokens.

## Itens preservados por rastreabilidade

Mesmo não sendo o estado final desejado, vale registrar que este capítulo já passou por uma interpretação equivocada de “fonte vazia”. Esse contexto é relevante porque:

- explica por que `lesson.md` apareceu temporariamente nos logs;
- justifica a regra atual de verificar backups e histórico local antes de assumir ausência de conteúdo;
- reduz a chance de repetir a mesma perda de informação em futuras reorganizações.

## Revisão complementar 07/12/2026

Dez seções lidas e agrupadas; corrigidos O(n²), orçamento de saída, política de cupom, semântica de cache e lote, caracteres versus tokens e validação JSONL. Comparações históricas de fornecedores permanecem como registro, não condições atuais. Dois testes de orçamento e cinco novos de batch corrigidos; sem chamadas pagas ou parecer independente.
