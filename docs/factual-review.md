# Verificação factual direcionada — 06/12/2026

Base: dc9f1b1ce40b12d89adcf6405a2b82e6b1b3864f. Quatro cópias editoriais de transcrições, três grupos de capítulos. Fontes originais intactas. Não é inventário exaustivo.

| ID | Seção do original | Achado e consequência | Fonte / evidência |
|---|---|---|---|
| PE-01 | Registry e estrutura de pastas | Registro podia declarar ID/versão distintos do conteúdo e resolver caminho externo. Corrigido no registry e na aula. | Python pathlib e testes locais |
| PE-02 | Query2Doc | Não se limita a busca léxica. | [Wang et al.](https://aclanthology.org/2023.emnlp-main.585/) |
| PE-03 | Hyde vs Query2Doc | Documento hipotético não é fonte de verdade. | [Gao et al.](https://aclanthology.org/2023.acl-long.99/) |
| PE-04 | ITER-RETGEN | Refinamento isolado não reproduz recuperação e geração iterativas do artigo. | [Shao et al.](https://aclanthology.org/2023.findings-emnlp.620/) |
| PE-05 | Métricas e tipos de avaliação | Agregação exige dados completos e erros separados. | [LangSmith](https://docs.langchain.com/langsmith/evaluation-types) |
| PE-06 | Calculando as métricas | zip trunca, IDs podem divergir, Run não é dict; contagem é microagregada de conjuntos. Corrigido helper. | Python zip e regressão |
| PE-07 | F1 | Baixo F1 não implica desequilíbrio. Passagem numérica 0,61 e 0,07 não resulta em 0,65; áudio ausente. | Fórmula e [scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html) |
| PE-08 | Entendendo Pairwise Evaluator vs Evaluation | Juízo inválido não é empate. Corrigido parser da decisão. | Contrato do prompt e regressão |

## Testes executados

Python 3.13.5, PyYAML 6.0.3. Antes: 6/18 passam, 12 falham. Depois: 18/18 passam em tests/test_factual_regressions.py. Suíte estática existente de registry: 8/8. Stubs de SDK/modelo; nenhuma chamada remota, sem uso de credenciais. Blobs de origem conferidos contra arquivos locais normalizados LF. Blobs corrigidos e suíte conferidos contra os testados localmente:

- 7-evaluation/2-precision/metrics.py: 615a0fdec4a2d18738006bba34e2bc81addeaf93
- 7-evaluation/3-pairwise/pairwise_helpers.py: 6e4d03d83ce96d3afba6b72803451a3b543d9e14
- 5-gerenciamento-e-versionamento-de-prompts/src/prompt_registry.py: 1844192404c61c45b9582c4f9da239a3764b46a6
- tests/test_factual_regressions.py: 41d97d8445f4d31d32c1d7bb887d015f0e8812ac

O teste de pareamento por ID rejeita divergência; não demonstra cobertura de runs ausentes em ambas as listas, nem comportamento de repetição do SDK. Validação de schema completo, critérios de juiz, versões fixadas dos prompts remotos, 4-pairwise-doc e demais integrações permanecem pendentes. Não houve avaliação independente ou auditoria integral de todas as afirmações. Não inventar números pretendidos na transcrição.

## Experimento de recuperação (incremento)

Python 3.13.5: `python 6-prompt-enriquecido/4-retrieval-comparison.py`, cinco testes aprovados. Blob 9c2f7380af1a87536662ed866e5de1f9d235d92f corresponde ao arquivo executado. Corpus e expansão sintéticos; ranking lexical por sobreposição de termos; recall@1 0→1 (expansão útil), 1→0 (desvio). Não reproduz os artigos ou mede desempenho real de LLM, BM25 ou embeddings.
