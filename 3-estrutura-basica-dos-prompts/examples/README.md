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

Na pasta `examples`, execute `python test_structured_result.py`. O script 3 recebe fronteira LLM simulada somente no teste. 3 métodos, 16 cenários; 15 falhas inéditas no contrato deste script corrigidas. Status ok é candidato; saída não é gravada/executada. Não certifica código, cobertura ou provider. Exemplos reais são potencialmente pagos, imprimem entradas e saídas; usar somente dados sintéticos autorizados. Exemplo 5 registra latência e tokens, estima custo com tarifas fornecidas e permite avaliação manual por rubrica; não é benchmark. `utils.py` mede duração de invoke, não tempo total do workflow; metadata e limites dependem da API.

### Laboratório: medir custo, latência e qualidade na mesma execução

O exemplo 5 preserva as três variantes originais e o mesmo ticket. Use a opção `--review` para pontuar as respostas com quatro critérios binários comuns (0–4). Informe tarifas de entrada e saída em USD por milhão de tokens para estimar custo sem cache, ferramentas ou impostos. As tarifas abaixo são hipotéticas para estudo, não preços do provedor. A execução faz três chamadas reais potencialmente cobradas.

```powershell
python .\5-cost-latency-quality.py --input-rate 2 --output-rate 10 --review
````

Execute na pasta `examples`. A saída compara latência de invoke, tokens, custo estimado e nota manual; sem tarifa, uso reportado ou avaliação, os valores correspondentes permanecem N/D. Compare as respostas, não apenas a extensão do prompt. O exercício não mede acurácia generalizável nem isola causalidade; use repetições, dataset e avaliadores independentes para isso.

Teste offline: `python -m unittest -v test_cost_latency_quality`. Cinco testes passaram com Python 3.13.5, sem chamadas externas; as três respostas e as avaliações foram substituídas por fixtures. O contrato de custo e qualidade foi registrado antes da implementação, sem execução do baseline red. Blobs conferidos: implementação 78b245934b32635081de7e01bf617681a1d06e94; teste d349c671d9431cfbd3e8f6f7d63f51ac5024c70b. Validação ao vivo e independente pendentes.
