# Capítulo 3: Estrutura Básica dos Prompts

Este capítulo trata prompt como artefato de engenharia. Ele é importante porque mostra como reduzir ambiguidade, separar regras permanentes de pedidos locais e transformar instruções em contratos mais previsíveis.

## Estrutura da pasta

| Caminho | Papel |
| --- | --- |
| `estrutura-basica-dos-prompts.md` | material principal do capítulo |
| `3. Transcript - Estrutura básica de prompts.md` | transcrição preservada para consulta e auditoria |
| `history.md` | decisões editoriais, contexto removido e memória de reorganização |
| `examples/` | exemplos práticos do conteúdo |
| `AGENTS.md` | orientações curtas para agentes |

## O que estudar aqui

O capítulo aprofunda:

- ambiguidade como causa de saídas ruins;
- escopo e limites explícitos;
- trade-offs entre custo, latência e qualidade;
- zero-shot vs few-shot;
- separação entre `System Prompt` e `User Prompt`;
- estrutura base de prompts robustos;
- formatos de saída, critérios de qualidade e tratamento de erro.

Para a explicação completa, leia `estrutura-basica-dos-prompts.md`.

## Como usar os exemplos

Os exemplos desta pasta ajudam a visualizar os conceitos do capítulo, sem substituir a leitura do material principal. Eles mostram comparações reais de prompt, em vez de apenas imprimir textos estáticos.

Os scripts usam LLM real via OpenAI e dependem das dependências Python da raiz do repositório. Configure `OPENAI_API_KEY` antes de executar.

```powershell
python -m pip install -r ..\requirements.txt
python .\examples\1-bugfix-scope.py
python .\examples\2-system-user-separation.py
python .\examples\3-prompt-structure-template.py
python .\examples\4-zero-shot-vs-few-shot.py
python .\examples\5-cost-latency-quality.py
```

## Importância do capítulo

Este é o ponto em que o curso sai de técnicas isoladas e passa a discutir design de instruções com rigor de software. Ele prepara o terreno para workflows, versionamento e avaliação.

[Registro factual complementar](../docs/factual-review-prompt-structure.md). Regressão local sem credenciais: `python examples/test_structured_result.py`. Exemplos 1–5 com LLM podem gerar cobrança; não executam código produzido nem comprovam qualidade.
