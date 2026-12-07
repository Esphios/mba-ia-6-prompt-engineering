# Contrato de upload de datasets de evaluation

Base b28f1685671c9cb83892ca4eecec3f63e8015d5b. Política editorial: criar apenas dataset novo, nunca apagar ou acrescentar a dataset existente automaticamente. Os cinco entrypoints preservam nomes originais para primeira carga. Para uma nova versão, escolha nome novo e altere explicitamente o consumidor correspondente; não executar reset para contornar o guard.

- Pré-validação integral UTF-8 JSONL: não vazio, objetos com inputs/outputs e metadata opcional (todos objetos), sem chaves desconhecidas, duplicadas, NaN, Infinity ou overflow para infinito. É contrato local das seis fixtures, não restrição geral das plataformas. Não verifica veracidade de rótulos ou schema específico da tarefa.
- LangSmith: has_dataset antes de create_dataset; falha de consulta/criação/item propaga. Langfuse: consulta direta api.datasets.get; somente NotFoundError tipado permite criar. Sem ID de item explícito (evita upsert deliberado). Não capturar erro de autenticação/transporte como inexistência.
- Não há transação distribuída. Falha parcial pode deixar dataset incompleto; inspeção e reconciliação manual necessárias. Não repetir automaticamente. Precheck não constitui trava ou garantia de criação exclusiva sob concorrência (em especial Langfuse); use único escritor por nome. Resets legados continuam destrutivos e não foram executados.
- Langfuse: upload atual usa dataset2.jsonl (18 casos, go-ds) para correctness. run.py usa code-ds e requer dataset.jsonl (um caso de documentação); documentação anterior dizia dataset_docgen. Não executar run supondo que o upload padrão o preparou.

## Evidência

Python 3.13.5, unittest, sem SDK/credenciais. Baseline Git 8ff0ead86ed181a0c3c01b69d6d4ebfcfdd9d912 conferido: 5/22 métodos passam (24 falhas e 4 erros com subtests). Candidato 22/22, repetido. Blobs testados: helper ef310ac1df128e4dcdfa637df820697df2c6495a e testes a6171bd4cf556075b3d86a08ab489bd205ef79a6. Mocks de fronteira SDK e NotFoundError, não prova API real. Nenhuma chamada remota de dataset.

Fontes primárias: [LangSmith 0.4.32 client](https://github.com/langchain-ai/langsmith-sdk/blob/v0.4.32/python/langsmith/client.py), [Langfuse 3.6.1 client](https://github.com/langfuse/langfuse-python/blob/v3.6.1/langfuse/_client/client.py), [NotFoundError](https://github.com/langfuse/langfuse-python/blob/v3.6.1/langfuse/api/resources/commons/errors/not_found_error.py), [JSON Lines](https://jsonlines.org/), [datasets Langfuse](https://langfuse.com/docs/evaluation/experiments/datasets). Código SDK fixado consultado; servidor, atomicidade e comportamento real não certificados.
