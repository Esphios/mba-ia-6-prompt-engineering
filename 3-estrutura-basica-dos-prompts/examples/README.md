# `examples/` - Estruturação de Prompts

Esta pasta reúne exemplos executáveis alinhados a `..\estrutura-basica-dos-prompts.md`.

O portfólio compara prompts reais, executa as variantes contra uma LLM e torna observável por que a estrutura do prompt muda o resultado.

## Como executar

```powershell
python -m pip install -r requirements.txt
python .\3-estrutura-basica-dos-prompts\examples\1-bugfix-scope.py
python .\3-estrutura-basica-dos-prompts\examples\2-system-user-separation.py
python .\3-estrutura-basica-dos-prompts\examples\3-prompt-structure-template.py
python .\3-estrutura-basica-dos-prompts\examples\4-zero-shot-vs-few-shot.py
python .\3-estrutura-basica-dos-prompts\examples\5-cost-latency-quality.py
```

Os scripts dependem de `OPENAI_API_KEY` no ambiente e usam a stack Python já presente na raiz do repositório. Se a chave, a dependência ou a quota da API estiverem indisponíveis, eles encerram com erro explícito e não simulam respostas.

## Conteúdo da pasta

| Arquivo | Papel |
| --- | --- |
| `1-bugfix-scope.py` | comparação entre pedido ambíguo e prompt com escopo delimitado |
| `2-system-user-separation.py` | separação entre regras globais e tarefa local |
| `3-prompt-structure-template.py` | template completo de prompt técnico |
| `4-zero-shot-vs-few-shot.py` | comparação entre zero-shot e few-shot |
| `5-cost-latency-quality.py` | trade-off entre custo, latência e qualidade |
| `utils.py` | utilitário local para `.env`, chamada LLM, erros, prompt, resposta e métricas |
