# Prompts e Workflow de Agentes

## Visão geral

Este material mostra como estruturar prompts para agentes de IA de forma mais previsível, reduzindo ambiguidade e aumentando a qualidade do resultado. O exemplo principal é um agente de auditoria de dependências, mas a lógica pode ser reutilizada em outros contextos.

Este arquivo tem finalidade didática. Ele organiza os conceitos do capítulo para estudo, revisão e entendimento da lógica do workflow.
Para instruções operacionais e regras de execução dos agentes desta pasta, consulte `AGENTS.md`.
Para contexto histórico, memória editorial e observações complementares de workflow preservadas da documentação anterior, consulte `history.md`.

A ideia central é simples: não existe um prompt universal, mas existe uma forma melhor de organizar instruções para que o agente entenda com clareza:

- Quem ele é
- O que deve fazer
- O que não deve fazer
- Quais entradas pode usar
- Qual formato de saída deve gerar
- Quais critérios precisa seguir
- Como lidar com ambiguidades e erros

## Como usar este material

Use este arquivo para:

- Entender a lógica de construção de prompts
- Revisar a separação de responsabilidades entre agentes
- Relacionar conceitos com os exemplos concretos da pasta
- Estudar o fluxo multiagente em linguagem mais explicativa

Use `AGENTS.md` para:

- Obter as regras operacionais da pasta
- Entender o contrato de execução dos agentes
- Verificar restrições, fases e disciplina de outputs
- Saber qual arquivo deve ser seguido na prática por um coordenador de agentes

Use `history.md` para:

- Consultar contexto histórico do capítulo
- Rever formulações anteriores do workflow
- Entender a memória editorial da reorganização dos arquivos

## Artefatos desta pasta

Esta pasta combina explicação conceitual e artefatos práticos. Esses arquivos conectam a estrutura de prompts com especificações reais:

| Artefato                                    | Papel no capítulo                                                      |
| ------------------------------------------- | ---------------------------------------------------------------------- |
| `AGENTS.md`                                 | Contrato operacional da pasta para execução do workflow                |
| `history.md`                                | Registro histórico e contexto complementar do workflow                 |
| `agents/dependency-auditor.md`              | Exemplo completo de agente especialista para auditoria de dependências |
| `agents/architectural-analyzer.md`          | Exemplo de agente para análise arquitetural de alto nível              |
| `agents/component-deep-analyzer.md`         | Exemplo de agente para análise profunda de componentes individuais     |
| `agents/orchestrator.md`                    | Especificação do agente orquestrador responsável por `MANIFEST.md`     |
| `commands/run-project-state-full-report.md` | Comando que encadeia as fases e operacionaliza o workflow multiagente  |

Na prática, estes arquivos materializam a separação entre prompt, agente, comando e estado:

- O exemplo de auditoria de dependências corresponde ao agente `dependency-auditor`.
- A análise de arquitetura e a análise por componente aparecem como agentes separados, reforçando a separação de responsabilidades.
- O papel do orquestrador e o fluxo por fases aparecem formalizados no comando `run-project-state-full-report`.
- O arquivo `AGENTS.md` concentra a versão operacional das regras descritas aqui em formato de estudo.
- O arquivo `history.md` preserva o contexto histórico e observações complementares que não precisam ficar no arquivo operacional.

## Estrutura-base de um bom prompt

Ao montar um prompt mais robusto, a estrutura sugerida inclui:

| Elemento                    | Função                                                        |
| --------------------------- | ------------------------------------------------------------- |
| Persona e escopo            | Define o perfil do agente e o limite de atuação               |
| Objetivo                    | Explica claramente o resultado esperado                       |
| Entrada                     | Especifica quais dados o agente pode usar                     |
| Saída                       | Define o formato do resultado                                 |
| Critérios                   | Estabelece regras de validação e análise                      |
| Ambiguidades e pressupostos | Orienta como agir diante de cenários incertos                 |
| Instruções negativas        | Restringe comportamentos indesejados                          |
| Tratamento de erro          | Define como responder quando a tarefa não puder ser executada |
| Workflow                    | Resume o passo a passo operacional esperado                   |

O ponto mais importante é a clareza. Muitas vezes, a dificuldade em escrever um bom prompt não está na IA, mas em não sabermos exatamente o que queremos pedir.

## Agentes como arquivos declarativos

Um agente especializado pode ser descrito como um arquivo declarativo: metadados identificam o agente e o corpo do arquivo define seu contrato operacional. No Claude Code, descrição no frontmatter YAML auxilia seleção de subagentes, sem garantir acionamento. Codex usa configuração TOML em `.codex/agents/`; outros hosts têm contratos próprios. Arquivos desta pasta não são instalação automática.

Os metadados úteis incluem:

- Nome do agente
- Descrição curta do papel
- Modelo preferencial, quando a ferramenta permitir essa escolha
- Exemplos de acionamento
- Restrições de escopo

Os exemplos de acionamento são especialmente importantes. Quando o coordenador não chama o agente no momento esperado, um bom ajuste é transformar a chamada desejada em exemplo dentro da própria especificação do agente. Isso reduz ambiguidade sobre quando aquele especialista é útil.

O corpo do agente continua sendo o ponto principal: ele deve explicar responsabilidades, entradas, formato de saída, critérios e ações proibidas. Os metadados ajudam na seleção; o contrato textual orienta a execução.

## Idioma do prompt

Idioma pode afetar resultados conforme modelo, tarefa, domínio e tokenização; não há garantia geral de superioridade do inglês. Compare idiomas em casos representativos.

Uma prática pragmática é escrever primeiro no idioma em que o autor consegue ser mais preciso. Se o prompt precisar ser compartilhado em um ambiente que usa inglês, ele pode ser traduzido com apoio de IA, mas a tradução precisa de revisão humana. Pequenas mudanças de termo podem alterar escopo, severidade ou obrigação.

Também é possível escrever o prompt em um idioma e exigir o relatório final em outro. O ponto decisivo é declarar essa expectativa explicitamente.

## Exemplo: agente de auditoria de dependências

O arquivo `agents/dependency-auditor.md` transforma a estrutura conceitual desta seção em uma especificação operacional de agente.

### Persona e escopo

Nesse agente, a persona é descrita como:

- `senior software engineer`
- Especialista em gerenciamento de dependências
- Capaz de analisar projetos com múltiplas linguagens e ecossistemas

O escopo também é delimitado com firmeza:

- O agente deve apenas analisar e gerar um relatório
- Ele não deve modificar o projeto
- Ele não deve executar upgrades
- Ele não deve alterar o codebase em nenhuma etapa

Essa restrição explícita reduz o risco de a IA extrapolar o pedido.

### Objetivo

O objetivo do agente precisa ser descrito de forma específica. No caso da auditoria, ele deve:

- Identificar dependências desatualizadas
- Detectar bibliotecas depreciadas ou legacy
- Verificar vulnerabilidades conhecidas
- Apontar pacotes sem manutenção recente
- Avaliar compatibilidade de licenças
- Destacar riscos de manutenção
- Gerar recomendações estruturadas sem alterar código

Quanto mais claro o objetivo, menor a chance de respostas vagas ou desalinhadas.

### Entradas esperadas

As entradas incluem principalmente arquivos de manifesto e lockfiles, por exemplo:

- `package.json`
- `package-lock.json`
- `pnpm-lock.yaml`
- `yarn.lock`
- `requirements.txt`
- Arquivos equivalentes de ecossistemas como Rust e Go

Além disso, o agente pode:

- Detectar linguagem, framework e ferramentas do repositório
- Receber instruções opcionais do usuário, como foco em segurança ou licenciamento
- Pedir confirmação se não encontrar arquivos suficientes para prosseguir

### Formato de saída

O relatório esperado deve ser explicitamente descrito, por exemplo em Markdown com seções como:

- `Summary`
- `Critical Issues`
- Tabela de dependências com versão atual, versão mais recente e status
- Análise de risco
- Seção de dependências não verificadas, somente se houver
- Análise de arquivos críticos
- Notas de integração
- Plano de ação

Também é útil especificar detalhes do formato, como:

- Usar caminhos relativos em vez de caminhos absolutos
- Não criar seções vazias desnecessárias
- Usar a saída autorizada definida no contrato atual; a confirmação mostrada na aula histórica é outro fluxo.

### Critérios de análise

Os critérios tornam o prompt mais verificável. Exemplos:

- Identificar todos os package managers encontrados
- Catalogar apenas dependências diretas
- Excluir dependências transitivas apenas deste inventário; não apresentar como auditoria completa de segurança. Distinguir versão declarada, resolvida e instalada.
- Comparar cada dependência com a última versão estável apenas para reporte
- Sinalizar pacotes depreciados
- Marcar bibliotecas sem manutenção há mais de um ano
- Verificar licenças e vulnerabilidades
- Classificar riscos em `critical`, `high`, `medium` e `low`
- Destacar `single points of failure`
- Apontar possíveis `breaking changes`

Quando disponível, o agente também pode usar ferramentas externas, como MCP servers, para validar versões, manutenção e vulnerabilidades.

Esse uso precisa ser condicional. Se o agente não tiver acesso a registros externos, bancos de vulnerabilidades, MCP servers ou documentação atualizada, ele deve declarar a limitação e trabalhar apenas com as evidências disponíveis no projeto. Isso evita que o relatório pareça mais verificado do que realmente está.

### Ambiguidades e pressupostos

O prompt pode antecipar cenários ambíguos, por exemplo:

- Se houver múltiplos ecossistemas no mesmo diretório, auditar separadamente
- Se faltarem versões ou lockfiles, registrar a limitação e o nível de confiança
- Se o usuário não especificar uma pasta, auditar o projeto inteiro
- Se especificar uma pasta, limitar a auditoria a ela

Esse tipo de instrução evita decisões implícitas mal interpretadas.

### Instruções negativas

Algumas proibições importantes para esse tipo de agente:

- Não modificar o codebase
- Não sugerir edição direta de código
- Não executar upgrades
- Não inventar CVEs
- Não usar linguagem vaga como "provavelmente seguro"
- Não usar emojis ou caracteres estilizados
- Não estimar tempo de correção em horas ou dias

Essas instruções existem porque muitos modelos tendem a preencher lacunas com suposições ou exagerar no estilo.

### Tratamento de erro

Se o agente não conseguir executar a auditoria, ele deve responder de maneira estruturada, deixando claro:

- Status de erro
- Motivo da falha
- Quais arquivos ou permissões estão faltando
- Próximos passos para permitir a execução

Exemplos de causas:

- Nenhum arquivo de dependência encontrado
- Falta de acesso ao workspace
- Ecossistema não identificado com confiança suficiente

### Workflow resumido

Ao final, o prompt ainda pode trazer um fluxo operacional explícito:

1. Detectar projeto, stack e package managers.
2. Inventariar dependências.
3. Comparar versões.
4. Verificar vulnerabilidades e licenças.
5. Categorizar riscos.
6. Identificar arquivos críticos.
7. Gerar o relatório final no formato definido.

Esse resumo ajuda o agente a entender a ordem esperada de execução.

### Onde isso aparece na pasta

Os elementos descritos acima aparecem de forma explícita em `agents/dependency-auditor.md`, incluindo:

- Persona e escopo
- Objetivo
- Inputs
- Output format
- Critérios
- Ambiguidades e pressupostos
- Instruções negativas
- Tratamento de erro
- Workflow

Assim, o capítulo não fica apenas na estrutura abstrata: ele contém uma implementação textual completa dentro da própria pasta.

## Resultado do prompt

A qualidade do prompt afeta diretamente o resultado, independentemente de estar sendo usado no Claude Code, Gemini, Codex ou outra solução. Um prompt estruturado tende a produzir relatórios mais organizados, auditáveis e comparáveis.

A principal mensagem é:

- Prompts melhores não garantem perfeição
- Prompts melhores aumentam a probabilidade de saídas úteis, organizadas e auditáveis

Dentro desta pasta, o resultado prático não aparece como um relatório executado específico, mas como uma formalização dos agentes e do comando que geram esses relatórios. Em outras palavras:

- `agents/dependency-auditor.md` define como o relatório de dependências deve ser produzido
- `agents/architectural-analyzer.md` define como o relatório de arquitetura deve ser produzido
- `agents/component-deep-analyzer.md` define como os relatórios por componente devem ser produzidos
- `commands/run-project-state-full-report.md` define como tudo isso deve ser executado em sequência e em paralelo

## Workflow multiagente

O capítulo evolui do agente único para um workflow com vários agentes especializados coordenados por um agente principal.

### Papéis no fluxo

Existem três papéis principais:

| Papel                 | Responsabilidade                                      |
| --------------------- | ----------------------------------------------------- |
| Coordenador principal | Inicia tarefas, distribui contexto e chama os agentes |
| Agentes especialistas | Executam análises específicas                         |
| Orquestrador          | Mantém o manifesto e registra o estado do processo    |

Esses papéis estão diretamente refletidos nos arquivos da pasta:

- `commands/run-project-state-full-report.md` assume o papel de coordenador do fluxo
- `agents/dependency-auditor.md`, `agents/architectural-analyzer.md` e `agents/component-deep-analyzer.md` representam os especialistas
- `agents/orchestrator.md` formaliza o agente que mantém o `MANIFEST.md`

Um ponto essencial é a separação de responsabilidades:

- O coordenador decide quais agentes rodar e quando
- O orquestrador não chama subagentes
- Os especialistas não coordenam o workflow

### Regras importantes do fluxo

Nesta seção, o objetivo é explicar a lógica do fluxo. A formulação normativa e executável dessas regras fica centralizada em `AGENTS.md` e em `commands/run-project-state-full-report.md`.

- Cada agente deve ser invocado em uma tarefa separada
- O orquestrador não deve criar outros agentes
- Toda comunicação passa pelo coordenador
- O manifesto deve ser atualizado para refletir o progresso do workflow
- Relatórios só podem ser salvos nos diretórios autorizados
- Não devem ser criadas pastas extras sem especificação

Essas regras aparecem repetidamente em dois lugares da pasta:

- `agents/orchestrator.md`, que reforça política de caminhos, registro e integridade
- `commands/run-project-state-full-report.md`, que transforma essas regras em instruções executáveis para o coordenador

### Fases do workflow

#### Fase 1: preparação

O orquestrador:

- Entende os caminhos de entrada e saída
- Respeita parâmetros como `--projectfolder`, `--outputfolder` e `--ignore-folders`
- Cria apenas os diretórios exigidos
- Inicializa o `manifest.md`

O manifesto deve registrar, no mínimo:

- Título
- Identificador relativo à raiz do repositório (barra inicial é convenção, não caminho absoluto do SO)
- Agente responsável
- Timestamp

Essa fase está formalizada em `agents/orchestrator.md` e também no bloco `Phase 1` de `commands/run-project-state-full-report.md`.

#### Fase 2: relatórios principais em paralelo

Dois agentes podem ser executados em paralelo:

- Auditor de dependências
- Analista de arquitetura

O auditor deve validar:

- Versões
- Manutenção dos pacotes
- Vulnerabilidades

O analista de arquitetura deve gerar:

- Visão estrutural do sistema
- Componentes relevantes
- Artefatos que serão usados na fase seguinte

Somente o orquestrador registra a conclusão dessas tarefas no `MANIFEST.md`, uma escrita por vez, após validar artefatos.

Na pasta, essa separação está distribuída assim:

- `agents/dependency-auditor.md`: relatório de dependências
- `agents/architectural-analyzer.md`: relatório de arquitetura
- `agents/orchestrator.md`: registro e consolidação em `MANIFEST.md`
- `commands/run-project-state-full-report.md`: instrução explícita para rodar dependências e arquitetura em paralelo

#### Fase 3: análise profunda por componente

Com base no relatório de arquitetura, o coordenador deve:

- Identificar todos os componentes listados
- Iniciar um agente separado para cada componente
- Executar essas tarefas em paralelo
- Conferir cobertura de 100% da lista de componentes conhecida, com IDs únicos, artefatos e status verificáveis; isso não prova que a lista inicial abrange todo o sistema.

Se o relatório listar 10 componentes, devem existir 10 unidades de análise rastreáveis; não necessariamente 10 processos concorrentes. Verifique capacidade, dependências e escopo de escrita, limite concorrência e registre falhas e itens não verificados.

Depois da execução, é necessário:

- Reabrir o relatório de arquitetura
- Revisar a lista de componentes
- Verificar se todos receberam relatório específico
- Executar novas análises se algo tiver ficado faltando

A aula apresenta `ultrathink` historicamente; esforço depende do host/modelo e não garante rigor. Deduplicar por ID de execução/componente e revisão de origem, validar conteúdo e limitar retries.

Esse comportamento é descrito operacionalmente em `commands/run-project-state-full-report.md` e depende do insumo gerado por `agents/architectural-analyzer.md`, que é o arquivo responsável por listar os componentes que alimentarão `agents/component-deep-analyzer.md`.

#### Fase 4: consolidação

O orquestrador reúne todos os relatórios gerados e finaliza o `manifest.md`, consolidando:

- Relatórios produzidos
- Componentes cobertos
- Status das tarefas

Na prática, esta fase corresponde ao retorno do fluxo para `agents/orchestrator.md`, que valida, deduplica e finaliza o `MANIFEST.md`.

#### Fase 5: validação final

O coordenador:

- Lê o manifesto
- Valida a existência dos arquivos
- Gera um `README` final no diretório do orquestrador

Esse `README` serve como índice do material produzido.

Essa etapa aparece de forma explícita em `commands/run-project-state-full-report.md`, que orienta a geração de um README final a partir do `MANIFEST.md`.

## Role Specification do orquestrador

O orquestrador é apresentado como um agente mais simples, mas com papel crítico para o controle do estado do workflow.

Dentro da pasta, essa especificação está concretizada no arquivo `agents/orchestrator.md`.

### Definição do papel

O orquestrador:

- Coordena o registro do trabalho multiagente
- Mantém estrutura e evidência de execução quando o manifesto é validado; não certifica correção factual de relatórios.
- Mantém o `manifest.md` como registro operacional, reconciliado com artefatos, hashes e testes. Um status escrito pelo agente não prova conclusão.

Ele não é o coordenador principal. Ele apenas sustenta o controle operacional do processo.

### Responsabilidades centrais

- Inicializar a estrutura do projeto
- Criar e manter o `manifest.md`
- Registrar outputs concluídos
- Rastrear agente responsável, caminho e timestamp
- Garantir que todos os componentes listados tenham cobertura
- Validar e finalizar o manifesto

### Framework operacional

O workflow do orquestrador segue algumas regras:

- Somente ele escreve no `MANIFEST.md`, em chamadas serializadas; locks, atomicidade e autorização são responsabilidades do host.
- Não deve inventar nomes de pastas
- Deve verificar se caminhos existem antes de registrar
- Deve controlar cobertura de componentes
- Deve remover duplicações e validar integridade ao final

### Princípios de decisão

Alguns princípios úteis:

- `separation of concerns`: cada papel decide apenas o que lhe compete
- `parallel safe recording`: registrar resultados cedo para reduzir riscos operacionais
- `state mínimo necessário`: manter registros objetivos e factuais
- `caminhos determinísticos`: evitar ambiguidades sobre onde estão os arquivos
- `safety over convenience`: rejeitar registros dúbios ou duplicados

### Padrões de comunicação

O orquestrador deve se comunicar apenas com o coordenador principal. Boas práticas citadas:

- Nunca falar diretamente com especialistas
- Retornar atualizações claras e estruturadas
- Informar relatórios gerados, caminhos, agentes e componentes faltantes
- Exigir que o resultado de cada especialista volte ao orquestrador para registro

### Ações proibidas

O orquestrador não deve:

- Gerar múltiplos agentes
- Criar sequências próprias de agentes
- Propor mudanças no código
- Criar recomendações executivas dentro do manifesto
- Estimar horas
- Trabalhar com linguagem vaga

## Template conceitual de `manifest.md`

O manifesto pode conter itens como:

- Nome do projeto
- Gerador
- Caminho do orquestrador
- Reports
- Componentes
- Workflow
- Tasks
- Ideias
- Timestamp por relatório
- Status
- Anotações mínimas

Na prática, ele funciona como um arquivo de estado do workflow.

O template correspondente aparece em duas camadas:

- Conceitualmente em `agents/orchestrator.md`
- Operacionalmente em `agents/orchestrator.md` e `commands/run-project-state-full-report.md`; `AGENTS.md` orienta o capítulo, não implementa persistência.

## Trade-off operacional

Há um trade-off importante:

- Registrar após cada tarefa melhora rastreabilidade, mas não evita corrida sem serialização; arquivo existente não equivale a resultado aprovado.
- Registrar apenas ao final de um bloco paralelo reduz overhead, mas aumenta o risco de perder estado se a sessão for interrompida

Ou seja, há uma troca entre:

- Mais segurança operacional
- Mais velocidade de execução

## Principais aprendizados

- Prompt engineering é iterativo.
- Estruturas mais claras reduzem ambiguidade.
- Instruções negativas são tão importantes quanto objetivos.
- Workflows multiagente exigem separação rigorosa de responsabilidades.
- Um orquestrador simples pode ser suficiente se o papel estiver bem delimitado.
- Quanto melhor o protocolo entre agentes, maior a chance de execução consistente.

## O que estudar em cada arquivo

Se o objetivo for revisar o capítulo com foco didático, a sequência mais útil é:

1. `prompts-e-workflow-de-agentes.md`
2. `agents/dependency-auditor.md`
3. `agents/orchestrator.md`
4. `commands/run-project-state-full-report.md`
5. `AGENTS.md`
6. `history.md`

Essa ordem ajuda porque:

- Este arquivo explica a lógica geral
- O `dependency-auditor` mostra uma estrutura de prompt completa
- O `orchestrator` mostra o papel de controle de estado
- O comando mostra a orquestração por fases
- O `AGENTS.md` consolida tudo em formato operacional
- O `history.md` preserva o pano de fundo histórico do capítulo

## Fluxo resumido

```mermaid
flowchart TD
    A[Coordenador principal] --> B[Orquestrador inicializa manifest.md]
    B --> C[Auditor de dependências]
    B --> D[Analista de arquitetura]
    C --> E[Registro no manifesto]
    D --> E
    E --> F[Identificação dos componentes]
    F --> G[Deep Analyzer por componente]
    G --> H[Consolidação final no manifesto]
    H --> I[Validação dos arquivos]
    I --> J[Geração de README final]
```


## Revisão factual direcionada (06/12/2026)

Consulte a [transcrição anotada](transcricao-revisada.md) e o [registro de verificação factual](../docs/factual-review.md). Os exemplos originais de técnicas são preservados; aproximações didáticas não são apresentadas como reprodução integral dos artigos. Cobertura integral e avaliação independente pendentes.

## Limites operacionais (07/12/2026)

Inventário de componentes depende de escopo e revisão de código; acoplamento exige unidade e arestas definidas; presença de testes não comprova cobertura. Não leia segredos de configuração nem envie código privado para MCP externo sem autorização. Markdown não implementa permissões, locks, orçamento ou persistência. Nomes de arquivo sem dois-pontos são portáveis no Windows. [Registro factual](../docs/factual-review-agent-workflows.md).
