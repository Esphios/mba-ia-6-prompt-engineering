# AGENTS.md

## Escopo

Este diretório corresponde ao capítulo sobre prompt evaluation, métricas objetivas, LLM-as-Judge, pairwise evaluation e integração com LangSmith/Langfuse.

## Orientações para agentes

- Preserve materiais do capítulo em pt-BR.
- Trate `prompt-evaluation.md` como o material principal.
- Use `README.md` para estrutura, navegação, setup e comandos de execução.
- Use `history.md` para resultados históricos, decisões editoriais, detalhes removidos e observações de interface.
- Não mova detalhes longos de setup, métricas ou explicação conceitual para este arquivo.
- Não edite as transcrições, salvo pedido explícito.
- Exemplos com LangSmith, Langfuse ou OpenAI devem registrar claramente credenciais, imports e execução não realizada quando houver bloqueio externo.

## Itens do capítulo

- `1-basic/`: mantenha os exemplos de evaluators básicos e prompts problemáticos separados; valide dataset, prompts YAML e scripts individualmente.
- `2-precision/`: preserve `metrics.py` como utilitário local de precision, recall e F1; não misture métricas objetivas com julgamentos subjetivos.
- `3-pairwise/`: mantenha `run.py` como execução única que usa a versão mais recente dos prompts; não reintroduza `run_v2.py`.
- `4-pairwise-doc/`: preserve a combinação de métricas individuais com pairwise judge; mantenha as justificativas estruturadas do juiz.
- `5-langfuse/`: trate como alternativa Langfuse, não como cópia exata do fluxo LangSmith; documente diferenças de credenciais e plataforma.
- `shared/`: preserve utilitários comuns de clientes, datasets, evaluators, parsers e prompts; evite duplicar helpers nas subpastas.
