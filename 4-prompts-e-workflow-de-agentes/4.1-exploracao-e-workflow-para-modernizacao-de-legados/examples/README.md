# Exemplos Executáveis

Esta pasta contém exemplos tangíveis para estudar a seção 4.1. Os scripts usam um cenário fictício de monolito CRM legado para demonstrar conceitos de Project State com prompts, artefatos, métricas e validação.

## Como executar

A partir da raiz do repositório:

```powershell
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\1-architecture-report-prompt.py"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\2-project-state-artifact-builder.py"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\3-component-priority-score.py"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\4-bounded-report-review.py"
```

Os exemplos 2, 3 e 4 geram artefatos em `examples/generated/`. Essa pasta é recriada quando os scripts rodam.

## Lista de exemplos

| Script | Conceito | O que torna o conceito observável |
| --- | --- | --- |
| `1-architecture-report-prompt.py` | Prompt vago versus prompt estruturado para Project State | Audita critérios do prompt e, opcionalmente, compara respostas reais de LLM |
| `2-project-state-artifact-builder.py` | Orquestrador, manifesto e dependência entre relatórios | Gera `manifest.json`, relatório arquitetural, dependências, componentes e overview |
| `3-component-priority-score.py` | Acoplamento aferente/eferente e priorização de modernização | Calcula ranking de risco e grava CSV/Markdown |
| `4-bounded-report-review.py` | Revisores com limite de iteração | Revisa um relatório de componente até atender critérios ou atingir o limite |

## Execução com LLM

O primeiro exemplo tem execução local por padrão e não consome API. Para chamar um modelo via LangChain/OpenAI:

```powershell
$env:RUN_LLM="1"
$env:OPENAI_API_KEY="sua-chave"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\1-architecture-report-prompt.py"
```

Sem essas variáveis, o script ainda mostra a diferença estrutural entre o prompt fraco e o prompt adequado.
