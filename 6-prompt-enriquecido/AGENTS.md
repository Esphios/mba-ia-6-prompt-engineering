# AGENTS.md

## Escopo

Este diretório corresponde ao capítulo sobre enriquecimento de prompts e expansão iterativa.

## Orientações para agentes

- Preserve materiais do capítulo em pt-BR.
- Trate `prompt-enriquecido.md` como o material principal.
- Use `README.md` para estrutura, execução e importância do capítulo.
- Use `history.md` para divergências antigas, referências removidas e memória editorial.
- Não assuma a existência de `examples/`, `lessons.md` ou `requirements.txt` local sem verificar.
- Não descreva `1-ITER_RETGEN.py` como retrieval externo completo se o script não integrar fontes externas reais.
- Não descreva `3-query2doc-vs-hyde.py` como busca léxica, embeddings ou retrieval completo; ele apenas gera textos auxiliares com LLM.
- Ao alterar scripts, valide `0-No-expansion.py`, `1-ITER_RETGEN.py`, `2-query-enrichment.py` e `3-query2doc-vs-hyde.py` individualmente quando houver credenciais.
