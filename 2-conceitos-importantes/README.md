# Capítulo 2: Conceitos Importantes

Este capítulo reúne a base conceitual que sustenta decisões de Prompt Engineering além da redação do prompt. Ele é importante porque conecta o trabalho com LLMs a custo, latência, janela de contexto, cache e processamento em lote.

## Estrutura da pasta

| Caminho | Papel |
| --- | --- |
| `conceitos-importantes.md` | material principal do capítulo |
| `2. Transcript - Conceitos importantes.md` | transcrição preservada para consulta e auditoria |
| `history.md` | detalhes temporais, exemplos removidos e contexto editorial |
| `examples/` | scripts executáveis com orçamento local e chamadas reais a LLM |
| `AGENTS.md` | orientações curtas para agentes |

## O que estudar aqui

O capítulo aprofunda temas como:

- janela de contexto;
- diferença entre contexto e parâmetros;
- relação entre tokens, memória, custo e latência;
- truncamento, sumarização e sliding window;
- prompt caching;
- batch prompting;
- sessões, buffer de logs e respostas rastreáveis por `id`;
- trade-offs de escolha de modelo.

Para a explicação completa, leia `conceitos-importantes.md`.

## Como usar os exemplos

Os exemplos existem para tornar visíveis decisões de arquitetura e operação. O primeiro script é uma calculadora local de orçamento de contexto. Os demais chamam uma LLM real via OpenAI para observar sumarização, batch prompting e trade-offs de modelo.

Antes de executar os exemplos com LLM, instale as dependências do projeto e configure `OPENAI_API_KEY` no ambiente ou em `.env`.

```powershell
python -m pip install -r ..\requirements.txt
```

```powershell
python .\examples\1-context-window-budget.py
python .\examples\2-context-management-strategies.py
python .\examples\3-cache-and-batch-patterns.py
python .\examples\4-model-choice-tradeoffs.py
```

## Importância do capítulo

Este é o capítulo que impede Prompt Engineering de virar apenas redação de instruções. Ele introduz as restrições reais que passam a orientar capítulos mais práticos do curso.

## Evidência de revisão

[Registro factual complementar](../docs/factual-review-core-concepts.md). Testes locais sem chave: `python examples/test_context_budget.py` e `python examples/test_batch_results.py`. Chamadas reais dos demais exemplos podem gerar cobrança.
