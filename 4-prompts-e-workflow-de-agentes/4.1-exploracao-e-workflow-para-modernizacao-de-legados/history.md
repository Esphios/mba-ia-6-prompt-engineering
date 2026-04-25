# Histórico

## Origem do material

- `Transcript - Exploração e Workflow para Modernização de Legados.html` foi recebido como fonte original, mas seu conteúdo é uma transcrição textual com timestamps, não um HTML estrutural.
- A aula principal foi reorganizada em `exploracao-e-workflow-para-modernizacao-de-legados.md` para estudo em Markdown.
- O material foi movido da raiz `X.1 -Exploração e Workflow para Modernização de Legados/` para `4-prompts-e-workflow-de-agentes/4.1-exploracao-e-workflow-para-modernizacao-de-legados/`, passando a funcionar como subseção aplicada do capítulo 4.

## Decisões editoriais

- A transcrição oral foi consolidada por tema, não por ordem exata de fala.
- Repetições sobre a importância de prompt, dificuldade de Project State e limites de ferramentas foram mantidas como ideias centrais, mas sem repetir a formulação oral.
- A aula principal foi expandida depois da primeira versão porque a síntese inicial estava curta demais para estudo. Foram reinseridos exemplos, dicas práticas e respostas do professor que tinham valor educacional.
- Detalhes de planos comerciais, comparações momentâneas entre ferramentas e comentários laterais de perguntas foram preservados apenas quando ajudavam a explicar limites e trade-offs.
- O termo `Project State` foi mantido porque aparece como nomenclatura principal da aula.
- "Cloud Code" foi tratado como ferramenta demonstrada, mas a aula em Markdown generaliza o raciocínio para workflows multiagentes e outras ferramentas.

## Conteúdo normalizado

- "estado do projeto", "dossiê", "bundle" e "project package" foram alinhados como variações conceituais de `Project State`.
- A discussão sobre agentes e subagentes foi normalizada para: agente principal, especialista, contexto isolado, input/output e artefatos.
- As perguntas finais foram incorporadas como notas conceituais sobre instruções negativas, SonarQube, automação e diferenças semânticas entre agente, subagente e modo agente.

## Primeira leva de exemplos

- `examples/1-project-state-scope.py`: demonstra por que uma análise única fica difusa, como ignorar itens irrelevantes e como relatórios especializados produzem cobertura mais clara.
- `examples/2-orchestrator-manifest.py`: simula comando, orquestrador, manifesto, fases, batches de componentes e retomada do workflow.
- `examples/3-component-prioritization.py`: calcula acoplamento aferente/eferente, criticidade, integrações, regras e risco de modernização em componentes fictícios.

## Correção posterior

- Os primeiros exemplos estavam conceitualmente rasos. Eles foram reescritos para se aproximarem mais da aula: Project State em camadas, instrução de cobertura, manifestos, paralelismo em ondas e priorização baseada nos campos que o professor recomenda pedir nos relatórios.

## Substituição dos exemplos

- A primeira leva foi removida porque ainda se aproximava demais de anotações executáveis da aula.
- `examples/1-architecture-report-prompt.py` passou a demonstrar prompt vago versus prompt estruturado para relatório arquitetural, com execução opcional de LLM.
- `examples/2-project-state-artifact-builder.py` passou a gerar artefatos reais de Project State em `examples/generated/project-state/`.
- `examples/3-component-priority-score.py` passou a calcular ranking de prioridade e salvar CSV/Markdown.
- `examples/4-bounded-report-review.py` passou a demonstrar revisão limitada de relatório de componente.

## Revisão de exemplos com LLM

- A documentação da seção 4.1 foi corrigida para apontar para o nome real da transcrição preservada.
- Os exemplos 1 e 4 agora favorecem chamadas reais de LLM quando `RUN_LLM=1`, `OPENAI_API_KEY` e `langchain-openai` estão disponíveis.
- Os exemplos 2 e 3 permaneceram determinísticos porque demonstram geração de artefatos e métricas inspecionáveis, não produção textual por modelo.
- As chamadas opcionais de LLM pulam a execução sem credenciais e relatam falhas de API sem substituir a resposta por simulação local.



