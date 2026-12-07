# Exemplos do Capítulo 2

Esta pasta reúne exemplos executáveis alinhados a [conceitos-importantes.md](../conceitos-importantes.md).

O primeiro exemplo usa biblioteca padrão para calcular orçamento de contexto. Os demais chamam uma LLM real via OpenAI para tornar observável o comportamento de sumarização, batch prompting e análise de trade-offs.

## Como executar

Os exemplos `2`, `3` e `4` dependem de `langchain-openai` e `OPENAI_API_KEY`. A partir da raiz do repositório:

```powershell
python -m pip install -r requirements.txt
python .\2-conceitos-importantes\examples\1-context-window-budget.py
python .\2-conceitos-importantes\examples\2-context-management-strategies.py
python .\2-conceitos-importantes\examples\3-cache-and-batch-patterns.py
python .\2-conceitos-importantes\examples\4-model-choice-tradeoffs.py
```

## Arquivos

| Arquivo | Demonstra |
| --- | --- |
| `1-context-window-budget.py` | orçamento didático de entrada e saída, excesso de janela e pares de atenção densa ilustrativos |
| `2-context-management-strategies.py` | sumarização real de histórico para substituir truncamento puro |
| `3-cache-and-batch-patterns.py` | classificação real de logs em lote, JSONL rastreável por `id` e estimativa de economia de input |
| `4-model-choice-tradeoffs.py` | recomendação real de tipo de modelo conforme volume, risco, custo, latência e contexto |

## Observações práticas

- As estimativas de tokens são didáticas e usam contagem simples de palavras.
- Os exemplos com LLM não simulam respostas; se `OPENAI_API_KEY` não estiver configurada, eles interrompem com mensagem clara.
- O modelo padrão dos exemplos com LLM é `gpt-4o-mini`, definido nas chamadas a `invoke_messages`.

## Verificações locais sem credenciais

Na pasta `examples`, execute `python test_context_budget.py` e `python test_batch_results.py`. São 2 e 14 casos respectivamente. A estimativa de `utils.py` (palavras × 1,35) difere da contagem simples do exemplo 1; as métricas podem ser estimadas quando o provedor não retorna usage. Não interpretar esses números como cobrança real. Chamadas dos exemplos 2–4 são potencialmente pagas; não executá-las com logs sensíveis ou sem autorização. Não há cache real nem publicação de issue neste capítulo.
