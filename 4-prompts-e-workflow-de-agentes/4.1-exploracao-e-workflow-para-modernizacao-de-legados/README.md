# Seção 4.1: Exploração e Workflow para Modernização de Legados

Esta subseção do capítulo 4 mostra como usar Prompt Engineering para iniciar processos de modernização de sistemas legados. O foco é gerar um Project State confiável antes de definir estratégia, priorização e plano de ação.

## Estrutura da pasta

| Caminho | Papel |
| --- | --- |
| `exploracao-e-workflow-para-modernizacao-de-legados.md` | material principal para estudo |
| `Transcript - Exploração e Workflow para Modernização de Legados.html` | transcrição original com timestamps |
| `history.md` | memória editorial e contexto preservado |
| `examples/` | exemplos executáveis do workflow e dos artefatos de Project State |
| `AGENTS.md` | orientações curtas para agentes |

## O que estudar aqui

O capítulo aprofunda:

- Project State como raio-X inicial de modernização;
- limites de janela de contexto e ambiguidades em projetos grandes;
- decomposição de relatórios por perspectiva;
- agentes especialistas, orquestrador e manifesto;
- relatórios arquitetural, dependências e componentes;
- acoplamento aferente/eferente como critério de risco;
- importância de prompts especializados e testados.

Para a explicação completa, leia `exploracao-e-workflow-para-modernizacao-de-legados.md`.

## Como usar os exemplos

Os exemplos usam um cenário fictício de monolito CRM legado para demonstrar conceitos de Project State com comportamento observável. Eles rodam localmente por padrão; os exemplos 1 e 4 também podem chamar um LLM via LangChain/OpenAI quando `RUN_LLM=1` e `OPENAI_API_KEY` estiverem definidos.

```powershell
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\1-architecture-report-prompt.py"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\2-project-state-artifact-builder.py"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\3-component-priority-score.py"
python ".\4-prompts-e-workflow-de-agentes\4.1-exploracao-e-workflow-para-modernizacao-de-legados\examples\4-bounded-report-review.py"
```

Os exemplos 2, 3 e 4 criam arquivos em `examples/generated/`, permitindo inspecionar manifesto, relatórios, ranking de prioridade e versões revisadas. A chamada de LLM do exemplo 4 é complementar à revisão local e não substitui a validação dos artefatos.

## Importância do capítulo

Este capítulo conecta os fundamentos de prompt com uma dor comum de engenharia: entender sistemas grandes antes de modificá-los. Ele prepara o estudante para workflows de análise mais longos, auditáveis e compostos por artefatos verificáveis.



