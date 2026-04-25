# `examples/` - Trilha Didática

Esta pasta contém a trilha didática do capítulo 1. Os scripts aqui são demonstrações diretas das técnicas, com menos parametrização e mais foco em clareza conceitual.

Os scripts chamam LLMs reais para manter a coerência com a aula. Configure `OPENAI_API_KEY` antes de executar.

## Quando usar esta pasta

Use `examples/` quando o objetivo for:

- acompanhar a progressão pedagógica das técnicas;
- comparar técnicas de forma direta;
- inspecionar exemplos curtos antes de partir para uma versão mais reutilizável.

Se a intenção for reaproveitar as técnicas com tarefas arbitrárias, a pasta mais adequada é `..\generic\`.

## Conteúdo da pasta

| Técnica | Script |
| --- | --- |
| Role Prompting | `0-Role-prompting.py` |
| Zero-shot | `1-zero-shot.py` |
| One-shot / Few-shot | `2-one-few-shot.py` |
| Chain of Thought | `3-CoT.py` |
| Self-Consistency | `3.1-CoT-Self-consistency.py` |
| Tree of Thought | `4-ToT.py` |
| Skeleton of Thought | `5-SoT.py` |
| ReAct | `6-ReAct.py` |
| Prompt Chaining | `7-Prompt-channing.py` |
| Least-to-Most | `8-Least-to-most.py` |
| Custo relativo de técnicas | `9-token-budget-tradeoff.py` |
| Ambiguidade em exemplos | `10-few-shot-ambiguity-audit.py` |
| Trace ReAct com evidências | `11-react-evidence-trace.py` |

## Como executar

```powershell
python .\examples\0-Role-prompting.py
python .\examples\3-CoT.py
python .\examples\7-Prompt-channing.py
```

Configure a chave antes de executar:

```powershell
$env:OPENAI_API_KEY="sua-chave"
python .\examples\0-Role-prompting.py
```

Para observar custo relativo, ambiguidade em exemplos e investigação baseada em evidências:

```powershell
python .\examples\9-token-budget-tradeoff.py
python .\examples\10-few-shot-ambiguity-audit.py
python .\examples\11-react-evidence-trace.py
```

## Observações

- Esta trilha usa `..\utils.py` para formatação de saída.
- `..\utils.py` centraliza a chamada ao LLM e a impressão de prompts, respostas e tokens.
- `7-Prompt-channing.py` grava e valida `prompt_chaining_result.md`.
- Os nomes dos scripts mantêm uma convenção estável, inclusive capitalização e hífens.
- Os scripts de custo, ambiguidade e ReAct ajudam a observar riscos que aparecem em prompts mais elaborados.
