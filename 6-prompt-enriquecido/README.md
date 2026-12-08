# Capítulo 6: Prompt Enriquecido

Este capítulo trata de enriquecimento de query e expansão iterativa de resposta. Ele é importante porque mostra como melhorar a entrada antes da execução e como refinar a saída quando a primeira resposta ainda está incompleta.

## Estrutura da pasta

| Caminho | Papel |
| --- | --- |
| `prompt-enriquecido.md` | material principal do capítulo |
| `6. Transcript - Query reformulation e prompt enrichment.md` | transcrição preservada para consulta e auditoria |
| `history.md` | memória editorial, divergências corrigidas e contexto removido |
| `0-No-expansion.py` | baseline sem enriquecimento |
| `1-ITER_RETGEN.py` | expansão iterativa com recuperação lexical de notas locais |
| `2-query-enrichment.py` | enriquecimento interativo com perguntas contextuais e confirmação de campos |
| `3-query2doc-vs-hyde.py` | comparação prática entre Query2Doc e HyDE |
| `AGENTS.md` | orientações curtas para agentes |

## O que estudar aqui

O capítulo aprofunda:

- query enrichment;
- Query2Doc;
- HyDE;
- ITER-RETGEN;
- relação entre custo, latência e múltiplas chamadas;
- diferença entre teoria de retrieval e simplificação didática em script.

Para a explicação completa, leia `prompt-enriquecido.md`.

## Como executar

```powershell
python .\0-No-expansion.py
python .\1-ITER_RETGEN.py
python .\2-query-enrichment.py
python .\3-query2doc-vs-hyde.py
```

Os scripts dependem de `OPENAI_API_KEY` disponível no ambiente.

## Observação estrutural

Na árvore atual deste capítulo, os exemplos executáveis ficam na raiz. Não existe uma pasta `examples/`.

## Importância do capítulo

Este capítulo mostra que parte do ganho de qualidade em sistemas com LLM não vem apenas de responder melhor, mas de perguntar melhor e de refinar respostas de forma explícita.

## Experimento offline adicional

Execute `python 6-prompt-enriquecido/4-retrieval-comparison.py` na raiz do módulo. Compare recall@1 antes e depois de expansão controlada; cinco testes, sem dependências ou credenciais. Corpus sintético e sobreposição lexical, não uma implementação dos métodos de pesquisa.

## Validação offline

Na pasta do capítulo, execute `python -m unittest -v test_iter_retgen_teaching test_enrichment_guards`. Requer Pydantic v2; doubles substituem LangChain e modelo. Os scripts reais com LLM dependem das credenciais e das dependências do ambiente. Confirmação de campos não equivale a revisão da PR.

O ITER-RETGEN didático usa um corpus local de notas com fontes oficiais, não busca web nem embeddings. Observe as consultas, fontes recuperadas e a redução de lacunas cobertas. Sem fonte selecionada, a lacuna permanece. O teste offline comprova o fluxo controlado, não a qualidade das respostas ao vivo.
