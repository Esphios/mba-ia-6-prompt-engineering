# Revisão factual: conceitos importantes de Prompt Engineering

07/12/2026, incremento 78. Base 9156b39180ada3237750beb0ad3ae32517111f0e; original `e09a1afe5a2f52376adb54514c082614d76fc89b`. Dez seções lidas; lição, exemplos Python 1–4, helper, testes e guias confrontados. Sem diagrama na lição. A demonstração ADK/GitHub é relato, não execução deste repositório. Fontes externas oficiais consultadas na data; versões e valores históricos não extrapolados.

| Grupo / âncora | Conclusão / ação |
|---|---|
| C01 Revisitando, 00:01–01:07 | METODOLOGIA: qualidade, custo e latência importam; avaliar por workload. |
| C02 Context Window, 00:01–01:09 | QUALIFICAÇÃO: janela em tokens, não número de mensagens; não há equivalência universal token/palavra. [OpenAI contexto](https://developers.openai.com/api/docs/guides/conversation-state). |
| C03 Context Window, 01:09–02:42 | CORREÇÃO: excesso pode ser erro ou truncamento conforme API; reservar saída e raciocínio aplicável. Não validar sequência histórica de limites modernos sem IDs e versões. |
| C04 Context Window, 01:48–02:12; parâmetros 03:40 | HISTÓRICO: GPT-3 de 2020 (maior variante de 175B, janela de 2048), não GPT-3.5 ou famílias atuais. [Brown et al.](https://arxiv.org/abs/2005.14165). |
| C05 Context Window, 03:01–04:09 | QUALIFICAÇÃO: tamanho de janela não mede qualidade; execução local/offload depende de arquitetura e memória. |
| C06 Memória, 00:30–01:36 | QUALIFICAÇÃO: contexto maior tende a exigir recursos; tarifa, hardware e latência não crescem necessariamente na mesma proporção. |
| C07 Memória, 01:36–03:38 | CORREÇÃO: n² é quadrático, não exponencial; atenção densa não é custo total de inferência. |
| C08 Memória, 02:12–04:06 | CORREÇÃO: geração autoregressiva condiciona ao prefixo, KV cache reaproveita estados, não recomputa necessariamente tudo; distinguir cache entre requisições. [HF](https://huggingface.co/docs/transformers/main/cache_explanation). |
| C09 Memória, 04:06–05:57 | RECOMENDAÇÃO: minimizar tokens úteis desperdiçados sob qualidade medida, não assumir economia/latência. |
| C10 Parâmetros, 00:18–01:34 | QUALIFICAÇÃO: pesos aprendidos, não memória consultável de documentos; inferência ordinária não atualiza pesos. |
| C11 Parâmetros, 01:49–04:43 | QUALIFICAÇÃO: maior capacidade paramétrica não garante qualidade, contexto ou latência; arquitetura, dados, treino e decoding influem. |
| C12 Truncamento, 00:19–01:28 | CORREÇÃO: trecho contraditório diz cortar mais nova para preservar recente; política decide quais itens remover, sem alterar instruções obrigatórias. [API](https://developers.openai.com/api/reference/resources/responses/methods/create). |
| C13 Truncamento, 01:28–03:42 | QUALIFICAÇÃO: cortar pode perder informação e separar pares de tool call/result; preservar semântica e limites. |
| C14 Sumarização, 00:30–01:53 | CORREÇÃO: resumo não evita toda perda ou alucinação; pode introduzir fatos incorretos. |
| C15 Sumarização, 02:11–03:40 | QUALIFICAÇÃO: outro modelo pode reduzir custo, mas medir qualidade e custo integral. |
| C16 Sumarização, 03:59–05:20 | RECOMENDAÇÃO: preservar referência/versionamento de histórico, validar fatos/restrições, persistir conforme política; reinjeção não equivale a instrução confiável. |
| C17 Sliding window, 00:17–01:39 | QUALIFICAÇÃO: política da aplicação não é atenção deslizante interna. Ausência da janela ativa não implica apagar o histórico. |
| C18 Sliding window, 01:39–03:20 | QUALIFICAÇÃO: arquivamento depende de retenção, proteção e custo; não guardar tudo automaticamente. |
| C19 Caching, 00:28–01:41 | CONFIRMADA COM ESCOPO: reaproveitar prefixo elegível não equivale a cache de resposta Redis nem garante hit. |
| C20 Caching, 01:41–03:26 | ATUALIZAÇÃO: OpenAI tem cache automático e opções explícitas em combinações compatíveis; desconto, mínimo e TTL variam. [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching). |
| C21 Caching, 03:57–05:30 | ATUALIZAÇÃO: Gemini também tem implícito; explícito somente em combinações compatíveis, não Gemini 4/Interactions API conforme doc consultada. [Google](https://ai.google.dev/gemini-api/docs/caching). |
| C22 Caching, 05:30–07:33 | CORREÇÃO: 50% e 75% não são garantias universais; avaliar hit, leitura/escrita, armazenamento, retenção, segurança e custo total. [Gemini preços](https://ai.google.dev/gemini-api/docs/pricing). |
| C23 Batch, 00:01–01:24 | QUALIFICAÇÃO: agrupar itens em prompt difere de API de batch assíncrona; não garante resposta por item, menor latência ou custo. [Batch API](https://developers.openai.com/api/docs/guides/batch). |
| C24 Batch, 01:40–03:26 | QUALIFICAÇÃO: prefixo repetido pode reduzir custo de entrada; cache, schema, output e retries alteram conta. |
| C25 Batch, 03:26–05:08 | RECOMENDAÇÃO: tarefas homogêneas, IDs e validação de todos os resultados; não assumir ordem ou consistência. |
| C26 Demonstração, 00:01–03:46 | NÃO VERIFICÁVEL: ADK e criação de issue narrados não são executados pelos quatro scripts deste capítulo. |
| C27 Demonstração, 04:02–07:38 | QUALIFICAÇÃO: histórico pode crescer conforme API; sessão por item/lote é escolha, não regra de cobrança. Buffer deve ter limite temporal, tamanho e prioridade. |
| C28 Demonstração, 07:58–10:28 | CORREÇÃO: IDs e JSONL não garantem completude/segurança; não confiar em logs como instruções; separe tenants e autorização externa. |
| C29 Demonstração, 11:02–14:59 | QUALIFICAÇÃO: reduzir prompt e exemplos é hipótese que exige avaliação; não retirar regra crítica para economizar sem teste. |
| C30 Demonstração, 15:25–17:30 | QUALIFICAÇÃO: cache depende de hit/volume, saída depende de limite API; JSONL é um objeto JSON por linha, não todo lote em uma linha. |
| C31 Demonstração, 17:30–19:20 | CORREÇÃO: 10 logs × 100 caracteres não implica pelo menos 1000 tokens. Medir tokens e tarifas por modelo, não caracteres; não garantir custo. |
| C32 Exemplos 1, 2 | CORREÇÃO: exemplo 1 rotulava política de aprovação manual como opcional e ignorava reserva de saída. Corrigido; 2 produz resumo não verificado, não memória durável. |
| C33 Exemplos 3, testes | CORREÇÃO: json.loads aceitava chaves repetidas com último valor; bytes aceitos, lista gerava exceção. Rejeitar chaves repetidas e conteúdo não textual. [Python json](https://docs.python.org/3.13/library/json.html). |
| C34 Exemplos 4, utils | QUALIFICAÇÃO: recomendação do modelo não é benchmark; helper usa estimativas quando faltam métricas; dois estimadores locais são diferentes. Scripts exibem prompts/respostas; usar só dados sintéticos autorizados. |

## Evidência test-first

Python 3.13.5. Blobs de baseline conferidos por git hash-object antes das alterações: batch `815423e5fc26405043ba0b5db4082d6eb0a38a9c`, suíte antiga `d7f3861826377b059e837db432a73496d4286590`, orçamento `1bf1d695137b1d428119d2484811a51ea5731322`. Execução real dos scripts com fronteira LLM simulada apenas nos testes (sem SDK, credenciais ou rede).

- Batch original 9/9; suíte ampliada RED 9/14 (4 falhas, 1 erro), GREEN 14/14. Cinco falhas novas corrigidas: três chaves duplicadas, bytes e lista.
- Orçamento RED 0/2 (1 falha, 1 erro), GREEN 2/2; regra obrigatória preservada, reserva de saída contabilizada. Script local executado: entrada aproximada 115/106, reserva 10, excesso 55/46 para limite 70. Não são tokens reais.
- Sete novos casos corrigidos; total curricular 825 (818+7).
- Blobs testados: batch `18584bebda4fdfda8f0ba9f18b7172cb37515f3b`, suíte `98a6ca82e997849c24aafbf3832599cbb546df0d`, orçamento `def9f4133b0c8aa3024e669e8e1fd887f64c8b66`, suíte `2ffae1fcd74fe6574f1a84d0df1b71f5c1149252`.

Limites: estrutura não comprova veracidade da classificação; nenhuma operação externa. Limite de tamanho/timeout do parser, métricas reais de cache, tokens, latência, chamadas reais, ADK, avaliação independente e áudio pendentes. Exemplo de orçamento é demonstração de aritmética, não tokenizer ou gate real. Não afirmar cobertura exaustiva.
