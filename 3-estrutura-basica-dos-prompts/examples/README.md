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

## Regressão local sem credenciais

Na pasta `examples`, execute `python test_structured_result.py`. O script 3 recebe fronteira LLM simulada somente no teste. 3 métodos, 16 cenários; 15 falhas inéditas no contrato deste script corrigidas. Status ok é candidato; saída não é gravada/executada. Não certifica código, cobertura ou provider. Exemplos reais são potencialmente pagos, imprimem entradas e saídas; usar somente dados sintéticos autorizados. Exemplo 5 registra uma observação de latência e tokens, sem preço/avaliação de qualidade, não benchmark. `utils.py` mede duração de invoke, não tempo total do workflow; metadata e limites dependem da API.
