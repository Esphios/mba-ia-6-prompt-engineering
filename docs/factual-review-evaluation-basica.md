# Revisão factual direcionada: fundamentos de evaluation

Fonte original: `7-evaluation/7. Transcript - Prompt Evaluation.md`, blob e0d0f03c655b60a61a9ae546f03d1cd6f0088353. Base f2e7c8666eb19e3f8b013e0ceb71273c72c3b904. Não reconstruir áudio nem atribuir notas editoriais ao professor.

| Âncora original | Qualificação editorial |
|---|---|
| Métricas e tipos de avaliação, 00:37 e 02:37–02:56 | Uma fórmula fixa é determinística para entradas fixas. Embeddings são produzidos por modelo; não confundir ausência de juiz generativo com ausência de modelo, custo ou dependência externa. Similaridade não certifica fatos. |
| Evaluators, 06:41 | Dez exemplos não comportam 87 acertos; não reconstruir o denominador ou a porcentagem sem áudio. Agregação exige contagens e erros explícitos. |
| Datasets, 01:48–02:27 | Dados de produção exigem revisão de privacidade, permissão e desidentificação; dados sintéticos exigem validação independente de rótulos e representatividade. |
| Entendendo estrutura dos exemplos, 00:58–01:44 | JSONL contém um valor JSON por linha; o arquivo local tem 18 objetos não vazios, todos com inputs e outputs (findings e summary). Isso não certifica cobertura ou verdade dos rótulos. Reset/upload pode alterar dados remotos. |
| Executando primeira avaliação, 07:03–10:30 | Schema não depende de resposta de referência; validade sintática, conformidade estrutural e correção factual são contratos distintos. |
| Executando primeira avaliação, 13:17 | Scores 1 são relato histórico; não foram reproduzidos no serviço. |
| Score com range, 00:33 e 01:44 | ScoreString documenta notas de 1 a 10; dividir por 10 resulta nominalmente em 0,1 a 1, não uma variável contínua arbitrária. Verificar implementação fixada e falhas de parsing antes de comparar. |
| Embedding distance, 00:24–03:18 | Distância cosseno = 1 − similaridade cosseno; menor indica maior proximidade, não correção. Para vetores não nulos o intervalo matemático é [0,2]. A descrição 'distância bem baixa' e 'tão longe' aos 02:38 é contraditória sem tela/áudio. Preço/latência dependem de provedor, volume e configuração; cache não é automático. |

## Correção executada

`1-format-eval.py`: política didática de objeto fechado, linha inteira não negativa (0 permitido pelo template), texto JSON estrito, rejeição de constantes não padronizadas e nomes duplicados. Campos extras são rejeitados por decisão editorial explícita; não é mudança de critério de desafio. Não garante linha existente, severidade correta, ausência de alucinação ou completude. O avaliador built-in de validade é independente e não foi alterado.

Python 3.13.5, jsonschema 4.26.0 local (requirements fixa 4.25.1). `python 7-evaluation/1-basic/test_format_eval.py`: baseline 7/18 (9 falhas, 2 erros); após correção 18/18. AST extrai schema e funções reais, sem executar imports/setup/SDK/modelo; não comprova integração ou contrato de feedback do LangSmith. Baseline b80ab53428b41599f5011df264862f9870bbe575 conferida localmente; corrigido bf2887e706041755f40fe08fc5c8b67470789b44; testes d34e402d6eed0b5e8edafeb8cd58efc0f8d924f8.

## Pendências explícitas

O helper compartilhado de upload apaga exemplos antes de validar a estrutura integral e captura Exception amplamente; não executar em dataset existente até implementar política segura de substituição, pré-validação e tratamento de falhas. A integração de embeddings requer conferência de dependências (numpy/langchain-community não constam no requirements), formato de referência e SDK fixado. As referências atuais LangChain Classic não provam o comportamento da versão antiga fixada. Nenhuma execução de serviços, modelo, upload, reset ou avaliação independente.

## Fontes

- [Python JSON](https://docs.python.org/3.13/library/json.html)
- [JSON Schema: objetos](https://json-schema.org/understanding-json-schema/reference/object), [números](https://json-schema.org/understanding-json-schema/reference/numeric)
- [scikit-learn: cosine_distances](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_distances.html)
- [LangChain: tipos de evaluators](https://reference.langchain.com/python/langchain-classic/evaluation/schema/EvaluatorType)
- [LangSmith: versionamento de datasets](https://docs.langchain.com/langsmith/manage-datasets), [tipos de avaliação](https://docs.langchain.com/langsmith/evaluation-types)
