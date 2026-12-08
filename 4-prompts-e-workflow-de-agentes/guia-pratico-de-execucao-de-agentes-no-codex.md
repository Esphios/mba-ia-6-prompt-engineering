# Guia Prático de Execução de Agentes no Codex

## Objetivo

Este guia explica, de forma prática, como usar o Codex para executar o workflow descrito neste capítulo usando todos os artefatos da pasta:

- `agents/orchestrator.md`
- `agents/architectural-analyzer.md`
- `agents/component-deep-analyzer.md`
- `agents/dependency-auditor.md`
- `commands/run-project-state-full-report.md`

Além do fluxo-base, este guia também incorpora as dúvidas discutidas no chat:

- quem coordena de verdade no Codex;
- como funciona o paralelismo;
- se o orquestrador executa outros agentes;
- como visualizar progresso, logs e estado do workflow.

## Ideia central

Neste workflow, a interface principal é o coordenador; interação e inspeção de subagentes variam conforme host e versão.

Você fala com o **Codex principal**, e ele assume o papel de **coordenador**. A partir daí, ele:

- lê as especificações dos agentes;
- decide a ordem de execução;
- chama os agentes especialistas como subtarefas separadas;
- coleta os artefatos gerados;
- devolve cada resultado ao `orchestrator` para registro no `MANIFEST.md`.

O ponto mais importante do capítulo é este:

- o **coordenador** agenda;
- os **especialistas** analisam;
- o **orquestrador** registra estado;
- o **manifesto** vira a registro operacional reconciliado com artefatos.

## O que muda ao usar Codex

O comando `run-project-state-full-report` usa `Claude Code (YOU)` como coordenador. No uso com Codex, a adaptação é:

- `Claude Code (YOU)` vira **Codex principal**;
- a lógica do workflow continua a mesma;
- o desenho de responsabilidades não muda.

O protocolo conceitual pode ser adaptado, mas configuração, permissões e acionamento não são automaticamente portáveis. Codex atual usa agentes personalizados em `.codex/agents/*.toml` e configuração em `.codex/config.toml`. Os Markdown deste capítulo são especificações de referência, não definições nativas do Codex. Verifique disponibilidade; não apresente simulação como execução real.

## Papéis de cada agente

### Codex principal como coordenador

O Codex principal:

- lê `commands/run-project-state-full-report.md`;
- lê os agentes em `agents/`;
- inicia cada agente em tarefa separada;
- controla fases e paralelismo;
- valida cobertura;
- pede ao `orchestrator` que registre cada conclusão.

Ele é o cérebro do fluxo.

### `orchestrator`

O `orchestrator`:

- cria `docs/agents/orchestrator/MANIFEST.md`;
- mantém o manifesto como registro operacional reconciliado com artefatos;
- registra relatórios concluídos;
- normaliza caminhos;
- evita duplicações;
- compara a lista de componentes da arquitetura com os relatórios de componente;
- valida e finaliza o manifesto.

O `orchestrator` **não**:

- chama outros agentes;
- coordena paralelismo;
- gera análises;
- decide quais tarefas vêm depois.

### `dependency-auditor`

O `dependency-auditor`:

- encontra manifests e lockfiles;
- identifica dependências diretas;
- verifica versão declarada atual;
- compara com a última versão estável quando houver validação confiável;
- aponta riscos de manutenção, vulnerabilidades e licenças quando houver evidência;
- salva o relatório em `/docs/agents/dependency-auditor/dependencies-report-{timestamp}.md`.

### `architectural-analyzer`

O `architectural-analyzer`:

- analisa estrutura do sistema;
- identifica componentes arquiteturalmente relevantes;
- mapeia dependências, integrações, riscos e acoplamentos;
- produz o relatório de arquitetura;
- salva o relatório em `/docs/agents/architectural-analyzer/architectural-report-{timestamp}.md`.

Esse relatório é a base da fase seguinte.

### `component-deep-analyzer`

O `component-deep-analyzer`:

- recebe um componente específico;
- resolve seu escopo;
- analisa implementação, regras de negócio, dependências, endpoints, integrações, testes e riscos;
- salva um relatório individual em `/docs/agents/component-deep-analyzer/component-analysis-{component-name}-{timestamp}.md`.

Cada execução analisa **um componente por vez**.

## O comando principal do capítulo

O arquivo `commands/run-project-state-full-report.md` descreve o workflow completo. No Codex, ele deve ser entendido como o roteiro do coordenador.

As fases são:

1. preparação com `orchestrator`;
2. dependências e arquitetura em paralelo quando houver capacidade e independência;
3. análise profunda por componente em paralelo quando houver capacidade e independência;
4. finalização do `MANIFEST.md` pelo `orchestrator`;
5. geração de um README final indexando os relatórios.

## Como pensar o fluxo no Codex

A forma correta de pensar é:

- você pede o workflow para o Codex;
- o Codex principal atua como coordenador;
- os agentes são usados como funções especializadas com contrato bem definido.

Não é:

- “vou falar com o orquestrador e ele cuida do resto”.

Isso estaria errado para este capítulo.

## Fluxo completo passo a passo

### Fase 1: preparação

O coordenador lê `agents/orchestrator.md` e pede ao `orchestrator` para:

- entender `--project-folder`, `--output-folder` e `--ignore-folders`;
- criar somente as pastas permitidas;
- criar `docs/agents/orchestrator/MANIFEST.md`;
- inicializar o manifesto com estrutura vazia e informações gerais.

Nesta fase, ainda não existe relatório analítico. Só existe estrutura e estado inicial.

### Fase 2: dependências e arquitetura em paralelo

O coordenador executa duas tarefas independentes:

- `dependency-auditor`
- `architectural-analyzer`

Essas duas tarefas podem rodar em paralelo porque:

- uma olha dependências e ecossistemas;
- a outra olha arquitetura, componentes e integrações;
- nenhuma depende do resultado da outra para começar.

Quando cada uma termina:

1. o coordenador recebe o caminho do relatório salvo;
2. o coordenador aciona o `orchestrator` serialmente após validar o artefato;
3. o `orchestrator` registra o artefato no `MANIFEST.md`.

### Fase 3: deep analysis por componente em paralelo

Depois da arquitetura, o coordenador:

1. lê o relatório arquitetural;
2. extrai a lista de componentes relevantes;
3. dispara um `component-deep-analyzer` separado para cada componente;
4. recebe os relatórios produzidos;
5. passa cada um ao `orchestrator` para registro;
6. revisita o relatório de arquitetura para confirmar cobertura de 100%.

Se a arquitetura listou 5 componentes, o coordenador deve produzir 5 relatórios de componente.

Se faltar 1, o fluxo permanece incompleto. Limite retries, registre pendências/falhas e não considere contagem de arquivos prova de qualidade.

### Fase 4: finalização do manifesto

Depois que todos os relatórios já existem, o coordenador volta ao `orchestrator` para:

- consolidar os registros;
- remover duplicações;
- validar caminhos;
- confirmar nomes e timestamps;
- validar a cobertura de componentes;
- fechar o `MANIFEST.md`.

### Fase 5: README final

Por fim, o coordenador:

- lê o `MANIFEST.md`;
- valida os links;
- gera um README no diretório do `orchestrator`;
- usa o manifesto como registro operacional para indexar os relatórios.

## Onde entra o paralelismo

O paralelismo entra em dois pontos:

1. `dependency-auditor` e `architectural-analyzer`
2. múltiplas execuções de `component-deep-analyzer`, uma por componente

Exemplo simples:

- arquitetura detectou `Auth`
- arquitetura detectou `Billing`
- arquitetura detectou `Notifications`

O fluxo correto é:

1. o coordenador dispara 3 execuções separadas de `component-deep-analyzer`;
2. cada execução recebe um único componente;
3. cada uma gera um relatório próprio;
4. o coordenador registra cada conclusão com o `orchestrator`;
5. no final ele compara `3 componentes detectados` com `3 relatórios registrados`.

## O que o orquestrador não faz no paralelismo

Essa é a confusão mais comum.

O `orchestrator` não faz isto:

- “rodar vários agentes ao mesmo tempo”;
- “decidir quantos deep analyzers abrir”;
- “ler a arquitetura e despachar subtarefas”.

Quem faz isso é o coordenador no Codex.

O `orchestrator` só recebe algo como:

- título do relatório;
- caminho do arquivo;
- agente que produziu;
- timestamp.

E então registra isso no `MANIFEST.md`.

## Eu consigo ver as execuções simultâneas?

Depende da interface, mas em geral você não vê um painel visual completo de subagentes trabalhando em paralelo.

O que normalmente dá para observar é:

- mensagens de progresso no chat;
- arquivos aparecendo nas pastas de saída;
- entradas novas surgindo no `MANIFEST.md`;
- status resumido fornecido pelo coordenador.

Então a resposta prática é:

- **sim**, você consegue observar o andamento;
- **não necessariamente** como um dashboard nativo com três janelas vivas ao mesmo tempo.

## Como visualizar o andamento no Codex

Há três formas úteis de observabilidade neste workflow.

### 1. Log no chat

Você pode pedir explicitamente que o Codex mostre log curto durante a execução.

Exemplo:

```text
Durante a execução, mostre um log curto no chat com:
- agente iniciado;
- componente em análise;
- relatório concluído;
- registro feito no `MANIFEST.md`;
- componentes pendentes.
```

Um log típico pode ficar assim:

```text
[coordinator] orchestrator inicializado
[coordinator] dependency-auditor iniciado
[coordinator] architectural-analyzer iniciado
[dependency-auditor] relatório salvo em /docs/agents/dependency-auditor/dependencies-report-2026-04-19-10-32-10.md
[orchestrator] relatório de dependências registrado no MANIFEST.md
[architectural-analyzer] relatório salvo em /docs/agents/architectural-analyzer/architectural-report-2026-04-19-10-34-12.md
[orchestrator] relatório de arquitetura registrado no MANIFEST.md
[coordinator] componentes detectados: Auth, Billing, Notifications
[component-deep-analyzer] iniciado para Auth
[component-deep-analyzer] iniciado para Billing
[component-deep-analyzer] iniciado para Notifications
[component-deep-analyzer] Auth concluído
[orchestrator] relatório de Auth registrado no MANIFEST.md
[component-deep-analyzer] Billing concluído
[orchestrator] relatório de Billing registrado no MANIFEST.md
[component-deep-analyzer] Notifications concluído
[orchestrator] relatório de Notifications registrado no MANIFEST.md
[coordinator] cobertura validada: 3/3
```

### 2. `MANIFEST.md`

O `MANIFEST.md` funciona como log operacional mínimo.

Ele não substitui um painel de execução, mas permite ver:

- quais relatórios já foram registrados;
- quem produziu cada um;
- onde estão;
- se ainda há componentes pendentes.

### 3. Arquivos de saída

Os próprios relatórios mostram o progresso do workflow.

Se estes arquivos aparecem:

- `/docs/agents/dependency-auditor/...`
- `/docs/agents/architectural-analyzer/...`
- `/docs/agents/component-deep-analyzer/...`

então as tarefas correspondentes já produziram artefatos.

## Estrutura de saída esperada

Em um fluxo completo, você deve esperar algo como:

```text
docs/
`-- agents/
    |-- orchestrator/
    |   |-- MANIFEST.md
    |   `-- README-YYYY-MM-DD-HH-mm-ss.md
    |-- dependency-auditor/
    |   `-- dependencies-report-YYYY-MM-DD-HH-mm-ss.md
    |-- architectural-analyzer/
    |   `-- architectural-report-YYYY-MM-DD-HH-mm-ss.md
    `-- component-deep-analyzer/
        |-- component-analysis-auth-YYYY-MM-DD-HH-mm-ss.md
        |-- component-analysis-billing-YYYY-MM-DD-HH-mm-ss.md
        `-- component-analysis-notifications-YYYY-MM-DD-HH-mm-ss.md
```

## Exemplo simplificado de `MANIFEST.md`

```markdown
# MANIFEST - Meu Projeto
Generated on: 2026-04-19-10-30-00
Orchestrator Path: /docs/agents/orchestrator

## Tracked Reports
- Dependencies: /docs/agents/dependency-auditor/dependencies-report-2026-04-19-10-32-10.md
- Project Architecture: /docs/agents/architectural-analyzer/architectural-report-2026-04-19-10-34-12.md
- Components:
  - Auth: /docs/agents/component-deep-analyzer/component-analysis-auth-2026-04-19-10-40-01.md
  - Billing: /docs/agents/component-deep-analyzer/component-analysis-billing-2026-04-19-10-40-33.md
  - Notifications: /docs/agents/component-deep-analyzer/component-analysis-notifications-2026-04-19-10-41-12.md

## Workflow
- Status: completed
- Notes: all architecture-listed components covered

## General Information
- Project folder: .
- Output folder: docs/agents
- Ignore folders: venv, .pytest_cache, node_modules, .git
```

## O que você pede no chat, na prática

Se você quiser o workflow completo, o pedido pode ser direto assim:

```text
Leia estes arquivos do capítulo 4:
- `agents/orchestrator.md`
- `agents/dependency-auditor.md`
- `agents/architectural-analyzer.md`
- `agents/component-deep-analyzer.md`
- `commands/run-project-state-full-report.md`

Atue como coordenador no Codex e execute o workflow completo.

Regras:
- inicialize o `MANIFEST.md` com o `orchestrator`;
- rode `dependency-auditor` e `architectural-analyzer` em paralelo quando houver capacidade e independência;
- registre cada relatório no `MANIFEST.md` assim que ficar pronto;
- leia o relatório de arquitetura;
- execute um `component-deep-analyzer` por componente listado, em paralelo quando houver capacidade e independência;
- registre cada relatório de componente no `MANIFEST.md`;
- valide cobertura de 100% dos componentes inventariados, com IDs estáveis e artefatos válidos;
- finalize o `MANIFEST.md`;
- gere o README final no diretório do `orchestrator`.

Durante a execução, mostre um log curto no chat.
Não crie diretórios extras.
Não modifique o código do projeto.
Ignore `venv`, `.pytest_cache`, `node_modules` e `.git`.
```

## Versão ainda mais curta

Se quiser algo mais curto, mas ainda correto:

```text
Leia os agentes e o comando do capítulo 4 e atue como coordenador no Codex.
Rode o workflow completo com `orchestrator`, `dependency-auditor`, `architectural-analyzer` e `component-deep-analyzer`.
Use paralelismo onde o capítulo mandar, registre tudo no `MANIFEST.md`, valide cobertura de componentes e mostre log curto no chat.
```

## Como saber se o fluxo foi executado corretamente

Ao final, confira se:

1. `docs/agents/orchestrator/MANIFEST.md` existe.
2. Existe um relatório de dependências.
3. Existe um relatório de arquitetura.
4. Existe um relatório por componente listado na arquitetura.
5. O `MANIFEST.md` aponta para artefatos existentes e autorizados, com IDs e revisão de origem. A barra inicial é convenção relativa à raiz, não caminho absoluto do SO.
6. O `MANIFEST.md` não contém análise longa nem recomendações, só estado operacional.
7. O README final do `orchestrator` indexa os relatórios a partir do manifesto.

## Erros comuns

### Pedir ao orquestrador para coordenar tudo

Errado. O `orchestrator` não agenda tarefas.

### Fazer um único agente produzir todos os relatórios

Errado. O capítulo exige separação clara entre especialistas.

### Rodar deep analysis sem usar a arquitetura como entrada

Errado. A fase de componente depende da lista de componentes do relatório arquitetural.

### Não registrar cada conclusão no `MANIFEST.md`

Errado. O manifesto é a registro operacional do workflow.

### Tratar o `MANIFEST.md` como documento analítico

Errado. O manifesto é operacional e mínimo.

### Criar pasta ad hoc como `reports/` ou `output/`

Errado, salvo se isso tiver sido explicitamente fornecido pelo usuário ou previsto pela especificação.

## Resumo final

Pensando de forma simples:

- você pede o workflow ao Codex;
- o Codex principal vira coordenador;
- o `orchestrator` prepara e registra;
- `dependency-auditor` e `architectural-analyzer` rodam primeiro;
- `component-deep-analyzer` roda depois, um por componente;
- o paralelismo acontece nas tarefas independentes;
- o acompanhamento aparece no chat, nos arquivos e no `MANIFEST.md`.

Se você guardar só uma frase deste capítulo, que seja esta:

**no Codex, o orquestrador não comanda os outros agentes; ele registra o estado do trabalho que o coordenador mandou executar.**

## Compatibilidade e segurança (07/12/2026)

Declare limites de concorrência, orçamento, retomada e escopo de leitura/escrita. Manifesto não garante isolamento, atomicidade ou validade semântica. Não leia segredos de `.env` nem envie fontes privadas a serviços externos sem autorização. Nomes de arquivo sem dois-pontos. Workflow reconciliado documentalmente, não executado em hosts reais. [Registro factual](../docs/factual-review-agent-workflows.md).

## Subaula 4.1: modernização de legados (incremento 106)

Project State é fotografia de escopo e revisão definidos, não certificado de completude. Tratar relatórios como hipóteses verificáveis com caminhos/linhas e origem. Validar inventário e dependências; priorizar migração por critérios de negócio e contratos, não somente acoplamento. Preservar históricos, não apagar diretórios anteriores; limitar concorrência, revisar pendências e sair com falha quando não resolvidas. Contexto de subagente não implica isolamento de segurança. Consulte a [revisão factual da subaula HTML](../docs/factual-review-legacy-modernization-full.md), distinta da aula 4.0.
