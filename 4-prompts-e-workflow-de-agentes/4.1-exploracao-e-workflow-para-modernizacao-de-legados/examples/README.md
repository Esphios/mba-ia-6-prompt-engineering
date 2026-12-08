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

Os exemplos 2, 3 e 4 geram artefatos em `examples/generated/`. Os scripts escrevem/reescrevem arquivos conhecidos e podem deixar artefatos antigos; não limpam nem isolam execuções automaticamente. Use diretório de trabalho descartável autorizado.

## Lista de exemplos

| Script | Conceito | O que torna o conceito observável |
| --- | --- | --- |
| `1-architecture-report-prompt.py` | Prompt vago versus prompt estruturado para Project State | Audita critérios do prompt e, opcionalmente, compara respostas reais de LLM |
| `2-project-state-artifact-builder.py` | Orquestrador, manifesto e dependência entre relatórios | Gera `manifest.json`, relatório arquitetural, dependências, componentes e overview |
| `3-component-priority-score.py` | Acoplamento aferente/eferente e priorização de modernização | Calcula ranking de risco e grava CSV/Markdown |
| `4-bounded-report-review.py` | Revisores com limite de iteração | Revisa um relatório de componente até atender critérios ou atingir o limite; opcionalmente chama um LLM para revisar o relatório final |

## Execução com LLM

Os exemplos 1 e 4 têm execução local por padrão e não consomem API. Para chamar um modelo via LangChain/OpenAI:

```powershell
$env:RUN_LLM="1"
$env:OPENAI_API_KEY="sua-chave"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\1-architecture-report-prompt.py"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\4-bounded-report-review.py"
```

Sem essas variáveis, os scripts pulam a chamada ao modelo e continuam exibindo a comparação estrutural, os critérios de revisão e os artefatos gerados localmente.

## Limites e teste offline (incremento 106)

Todos os dados são fixtures. A auditoria de prompt verifica marcadores, o manifesto é sequencial e o ranking usa pesos ilustrativos; nenhum comprova factualidade, concorrência, segurança, migração ou aceite. O gate de revisão exige títulos H2 exatos e únicos, fora de code fences, e corpo textual não vazio no formato didático; não é parser Markdown geral nem verificador semântico. Se ainda houver pendências, grava relatório final e sai com erro, sem solicitar revisão opcional. Execute `python -m unittest discover -s "4-prompts-e-workflow-de-agentes/4.1-exploracao-e-workflow-para-modernizacao-de-legados/examples" -p test_bounded_review.py -v`. Sem chamadas LLM nos testes. Consulte [revisão factual](../../../docs/factual-review-legacy-modernization-full.md).
