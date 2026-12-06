# Exploração e Workflow para Modernização de Legados

## Visão geral

Prompt Engineering pode ser aplicado ao início de um processo de modernização de sistemas legados. O objetivo não é apenas "escrever prompts", mas entender o que é possível construir com prompts quando eles viram workflow, agentes especialistas, orquestração e relatórios técnicos.

O foco central é o **Project State**: um raio-X do sistema atual antes de qualquer estratégia de modernização. Modernizar sem esse estado é como tentar tratar um paciente sem exames. Pode até haver intuição, experiência e histórico, mas a estratégia fica frágil porque depende de informação parcial.

IA tornou esse tipo de exploração muito mais acessível, mas não tornou o problema trivial. Sistemas grandes continuam tendo acoplamento, regras de negócio escondidas, dependências antigas, documentação desatualizada, limite de contexto, output limitado e ambiguidade.

## Por que modernização de legado é difícil

A modernização não tem uma fórmula única. Cada projeto tem um histórico, uma arquitetura, uma stack, um conjunto de restrições, uma equipe e um risco diferente. Se existisse uma receita simples, todos os sistemas já estariam modernizados.

Mesmo assim, há um fluxo recorrente:

1. Entender o estado atual do sistema.
2. Formular uma estratégia de modernização.
3. Priorizar por onde começar.
4. Criar um plano de ação.
5. Desenvolver.
6. Avaliar o que deu certo ou errado.
7. Repetir o ciclo até substituir, decompor ou aposentar partes do legado.

Muitos problemas aparecem quando a equipe pula ou subestima o primeiro passo. A estratégia parece boa na cabeça, mas falha no primeiro contato com a realidade: aparece um acoplamento não mapeado, uma regra de negócio escondida, uma dependência antiga, uma integração que ninguém lembrava ou uma parte do sistema que só um desenvolvedor antigo entendia.

### Exemplo: monolito para microserviços

Um exemplo comum é a decomposição de um monolito grande em microserviços.

Em um desenho ideal, cada microserviço tende a ter seu próprio banco de dados. Mas, em um monolito legado, normalmente existe um banco compartilhado. Migrar direto para microserviços com bancos separados pode exigir reestruturação de dados, migração complexa, mudança de integrações e alteração de regras de negócio.

Por isso, muitas modernizações passam por uma **arquitetura de transição**:

- cria-se um serviço intermediário;
- esse serviço pode ler temporariamente do mesmo banco do monolito;
- parte do comportamento começa a ser isolada;
- quando a nova estrutura estiver estável, o artefato intermediário pode ser descartado ou substituído pela arquitetura final.

Essa arquitetura intermediária não é necessariamente o destino final. Ela existe para permitir movimento seguro entre o ponto A e o ponto B.

## Project State: o raio-X do projeto

Project State é o conjunto de documentos que descreve o estado atual do sistema por várias perspectivas. Algumas empresas chamam isso de dossiê, bundle, project package ou pacote do projeto. O nome importa menos do que a ideia: documentar o que existe antes de decidir o que mudar.

Um bom Project State ajuda a responder:

- como o sistema é arquitetado;
- quais são seus componentes;
- quais componentes são críticos;
- quais regras de negócio existem;
- onde essas regras estão implementadas;
- quais dependências, bibliotecas, frameworks e versões estão em uso;
- quais vulnerabilidades ou riscos aparecem nessas dependências;
- quais integrações externas existem;
- quais pontos únicos de falha podem quebrar a aplicação;
- como está a infraestrutura;
- como está a cobertura e a qualidade dos testes;
- que partes podem ser modernizadas primeiro;
- que partes exigem mais cuidado porque muita coisa depende delas.

A tese é simples: sem Project State, a estratégia de modernização fica baseada em memória, suposição ou documentação incompleta. Com Project State, a equipe ganha base para priorizar, reduzir risco e discutir com mais clareza.

## O que a IA muda nesse processo

Antes, levantar esse estado dependia muito de pessoas, documentações antigas e reuniões com quem conhecia o sistema. Com IA, ficou mais acessível explorar codebases grandes, gerar relatórios, encontrar padrões e estruturar documentação inicial.

Acessível não significa fácil. O trabalho continua complexo por vários motivos.

| Barreira | Explicação |
| --- | --- |
| Saber o que pedir | É difícil definir quais informações realmente importam para modernização. |
| Saber o output esperado | O prompt precisa dizer como o relatório deve sair, quais seções deve ter e qual nível de detalhe é aceitável. |
| Janela de contexto | Projetos grandes podem ultrapassar a capacidade de entrada do modelo, mesmo em janelas enormes. |
| Output limitado | Um modelo pode aceitar muito contexto, mas ainda assim não conseguir gerar todos os relatórios em uma resposta. |
| Ambiguidade | Quanto mais informação solta entra no contexto, mais chance de contradição e ruído. |
| Processo iterativo | Um Project State não nasce em uma tacada; ele depende de várias rodadas. |
| Estado do workflow | É preciso saber o que já foi feito, o que falta e quais relatórios dependem de outros. |
| Dependência entre documentos | Um relatório de componente depende da lista de componentes gerada antes. |

## Janela de contexto não é qualidade

Uma distinção importante é entre **context window** e qualidade.

Não é porque um modelo aceita um milhão de tokens que o resultado será bom. Em um material longo, o mesmo conceito pode aparecer como Project State, estado do projeto, dossiê ou pacote. Para humanos isso pode ser administrável, mas para a IA isso adiciona ambiguidades.

Quanto mais informação entra no contexto, mais ambiguidades também entram. Linguagens de programação reduzem ambiguidade com `if`, `else`, funções, estruturas e regras formais. Linguagem natural e mais flexível, mas também mais ambígua.

Também existe diferença entre:

- janela de entrada: quanto o modelo consegue receber;
- janela de saída: quanto ele consegue gerar.

Um modelo pode receber 250 mil tokens e gerar apenas 50 mil tokens. Portanto, mesmo que ele consiga ler muito, talvez não consiga escrever tudo o que você precisa em uma única resposta.

## Por que o Project State não deve ser um arquivo único

Um Project State completo tende a ser um conjunto de relatórios:

- relatório arquitetural;
- relatório de dependências;
- relatórios por componente;
- relatórios de regras de negócio;
- relatórios de segurança;
- relatórios de testes;
- visão geral consolidada;
- índice navegável.

Esses documentos têm dependências entre si. Por exemplo:

- antes de gerar relatórios por componente, é preciso saber quais componentes existem;
- antes de consolidar um Project Overview, é preciso ter relatórios de arquitetura, dependências e componentes;
- antes de priorizar modernização, é preciso entender acoplamento, criticidade, riscos e regras de negócio.

Essa dependência entre documentos é uma das razões pelas quais o workflow precisa ser bem definido.

## Workflow antes da automação

A automação ajuda, mas não salva um processo ruim. Se o workflow for ruim, você só automatiza um processo ruim.

Um workflow definido busca os resultados abaixo, mas só pode demonstrá-los mediante validação das entradas, transições, artefatos e critérios de aceite:

- consistência no resultado final;
- previsibilidade entre execuções;
- divisão de responsabilidades;
- possibilidade de paralelismo;
- controle do que já foi produzido;
- retomada quando uma execução é interrompida;
- clareza para transformar o processo em algo repetível dentro de uma empresa.

Esse ponto independe da ferramenta. O mesmo workflow pode ser executado:

- manualmente, copiando prompts e salvando arquivos;
- com uma ferramenta de coding agent;
- com agentes e subagentes;
- com um framework multiagente;
- com automações parciais.

A diferença é o grau de automação, não a necessidade de workflow.

```mermaid
flowchart TD
    A[Sistema legado] --> B[Project State]
    B --> C[estratégia]
    C --> D[Priorização]
    D --> E[Plano de ação]
    E --> F[Execução]
    F --> G[Avaliação]
    G --> D
```

## Agentes, subagentes e contexto isolado

Uma definição pragmática é: um agente é, de forma grosseira, um prompt com ferramentas. Ele recebe uma tarefa, usa sua janela de contexto e produz uma resposta ou artefato.

Em ferramentas com subagentes, cada agente especializado tem sua própria janela de contexto. Isso é importante porque:

- o agente principal não precisa carregar todos os detalhes dos especialistas;
- o especialista de dependências não precisa carregar todo o contexto do especialista de arquitetura;
- o especialista de componente não precisa analisar a codebase inteira se já existe um relatório arquitetural de alto nível;
- a comunicação acontece por chamadas, outputs e arquivos gerados.

O nome muda entre ferramentas. Algumas chamam tudo de agente; outras chamam de subagente; algumas falam em "modo agente". O ponto conceitual é entender se há isolamento de contexto e como a ferramenta executa tarefas.

### Modo agente não é necessariamente subagente

Em algumas IDEs, "modo agente" significa que a ferramenta pode alterar arquivos e executar ações. Isso não quer dizer necessariamente que ela cria subagentes com janelas de contexto isoladas. O modo descreve comportamento da ferramenta; subagente descreve uma unidade de execução com contexto próprio quando o runtime oferece essa separação. Contexto próprio não equivale a isolamento de segurança, credenciais ou checkout.

## Por que não analisar tudo o tempo todo

Nem todos os agentes precisam olhar toda a codebase.

Para entender arquitetura, a IA não precisa ler arquivo por arquivo de um projeto com 100 mil arquivos. Ela precisa reconhecer estruturas, padrões, pastas, configurações, dependências e pontos de entrada suficientes para formar uma visão de alto nível.

Depois, quando for analisar um componente específico, ela usa:

- a visão arquitetural geral;
- o detalhe daquele componente;
- arquivos relacionados;
- dependências realmente relevantes.

Isso evita repetir a leitura completa do projeto para cada especialista.

## Orquestrador e manifesto

Um workflow longo precisa de controle de estado. Banco de dados, cache e filas também exigem gerenciamento de estado. Em multiagentes, ocorre o mesmo.

O **orquestrador** é o agente responsável por acompanhar o workflow. Ele não precisa fazer todas as análises. Seu papel é:

- preparar a execução;
- criar pastas;
- criar o manifesto inicial;
- registrar tarefas;
- acompanhar agentes em execução;
- receber caminhos de relatórios gerados;
- atualizar o manifesto;
- permitir retomada se algo parar no meio.

O **manifesto** funciona como um arquivo de tracking. Ele registra o que foi feito e onde está cada artefato.

Um manifesto pode conter:

- nome do projeto;
- fases do workflow;
- relatórios esperados;
- relatórios gerados;
- caminho de cada relatório;
- agente responsável;
- status;
- pendências;
- erros;
- observações de cobertura.

```mermaid
flowchart LR
    CMD[Comando de Project State] --> ORQ[Orquestrador]
    ORQ --> MAN[manifest.md]
    ORQ --> ARCH[Architectural Analyzer]
    ORQ --> DEP[Dependency Auditor]
    ARCH --> ARCHR[architecture-report.md]
    DEP --> DEPR[dependency-report.md]
    ARCHR --> C1[Component Analyzer A]
    ARCHR --> C2[Component Analyzer B]
    ARCHR --> C3[Component Analyzer N]
    C1 --> R1[component-a.md]
    C2 --> R2[component-b.md]
    C3 --> RN[component-n.md]
    MAN --> OVER[Project Overview]
    ARCHR --> OVER
    DEPR --> OVER
    R1 --> OVER
    R2 --> OVER
    RN --> OVER
```

## Workflow de Project State demonstrado

A arquitetura de referência segue este fluxo:

1. **Prompt de comando inicia o Project State**
   - Define o workflow.
   - Explica o resultado final esperado.
   - Aciona o agente principal da ferramenta.

2. **Setup inicial**
   - Cria estrutura de pastas.
   - Cria manifesto base.
   - Prepara agentes e outputs.

3. **Execução paralela de relatórios base**
   - Um agente gera a análise arquitetural.
   - Outro agente audita dependências.

4. **Análise profunda por componente**
   - O workflow lê o relatório arquitetural.
   - Extrai todos os componentes listados.
   - Para cada componente, executa um Component Deep Analyzer.
   - Se houver 10 componentes, a instrução precisa deixar claro que devem existir 10 análises.

5. **Mapeamento dos relatórios**
   - O orquestrador faz um mapping de tudo que foi gerado.
   - A ideia lembra MapReduce: primeiro mapeia artefatos menores, depois consolida.

6. **Project Overview**
   - Um agente ou o agente principal lê os relatórios e gera uma visão geral do projeto.

7. **README ou índice final**
   - Gera um índice navegável com links para os relatórios.
   - Pode ser colocado no GitHub ou compartilhado com a equipe.

### Dica prática: repetir o que precisa ser garantido

Na fase de componentes, um problema comum é o prompt pedir análise dos componentes, mas a ferramenta analisar apenas alguns. Em uma aplicação com muitos componentes, ela pode gerar relatório para cinco e ignorar o resto.

A solução foi colocar uma instrução explícita:

- se o relatório arquitetural listar 10 componentes, rode 10 Component Deep Analyzer Agents;
- gere 10 relatórios;
- cubra todos os componentes listados em Critical Components Analysis e demais seções relevantes.

Para humanos, a regra de cobertura pode parecer óbvia. Para o modelo, ela precisa estar escrita de forma explícita e até repetitiva. Essa é uma lição prática de prompt: quando a cobertura importa, escreva a regra de cobertura diretamente.

## Relatório arquitetural

O relatório arquitetural é um dos primeiros artefatos porque ele dá uma visão de alto nível do sistema. Ele pode incluir:

- sumário executivo;
- visão geral do sistema;
- padrões arquiteturais identificados;
- componentes críticos;
- tipo e localização de cada componente;
- acoplamento aferente e eferente;
- mapeamento de dependências;
- dependências externas;
- pontos de integração;
- pontos únicos de falha;
- stack assessment;
- riscos de segurança em alto nível;
- infraestrutura, quando houver evidências;
- CI/CD, Terraform, Docker, GitHub Actions ou outros artefatos relevantes.

Um componente pode ser identificado por subdomínio, pacote, bundle, namespace ou módulo. O prompt precisa orientar o agente a reconhecer esse conceito em stacks diferentes, como Java, Go, PHP ou projetos baseados em DDD.

### Acoplamento aferente e eferente

Essas definições são importantes para a modernização:

- **Acoplamento aferente**: quantos componentes dependem deste componente.
- **Acoplamento eferente**: quantos componentes este componente usa ou depende.

Interpretação:

- alto aferente indica criticidade, porque quebrar o componente pode quebrar muitos consumidores;
- alto eferente indica complexidade, porque o componente depende de muita coisa para funcionar;
- ambos ajudam a priorizar modernização, testes e estratégia de migração.

## Relatório de dependências

O auditor de dependências olha bibliotecas, frameworks, versões e riscos.

Um relatório de dependências útil identifica:

- quantas dependências precisam de update;
- vulnerabilidades críticas;
- dependências legadas;
- versão atual;
- última versão disponível;
- status de cada dependência;
- risco associado;
- arquivos críticos afetados por essas dependências;
- notas de integração.

Uma dica importante: quando o agente não conseguir verificar uma dependência, ele deve dizer isso claramente. É melhor o relatório afirmar "não consegui verificar" do que trazer uma informação inventada.

Isso também justifica o uso de agentes revisores. Um revisor pode reexecutar verificações, confirmar versões e pedir correção do relatório.

## Relatório por componente

Depois que o relatório arquitetural lista os componentes, o workflow pode gerar um relatório aprofundado para cada um.

Um relatório por componente pode incluir:

- objetivo do componente;
- arquivos principais;
- estrutura interna;
- fluxo de dados;
- regras de negócio;
- breakdown de cada regra;
- dependências internas;
- dependências externas;
- acoplamento aferente/eferente no contexto do componente;
- endpoints REST, RPC, GraphQL ou outros protocolos;
- pontos de integração;
- design patterns identificados;
- arquivo e linha onde o pattern aparece;
- objetivo do pattern;
- riscos técnicos;
- dívida técnica;
- cobertura de testes;
- qualidade dos testes;
- edge cases cobertos ou ausentes.

### Exemplo citado: agente que cria issue no GitHub

Um relatório de componente pode descrever o fluxo de um agente que cria issues:

1. recebe um input;
2. inicializa o agente;
3. o LLM processa;
4. extrai título;
5. calcula nível crítico;
6. chama GitHub MCP;
7. usa Docker/MCP/GitHub API;
8. cria ou interage com a issue.

Esse exemplo mostra o tipo de fluxo que o relatório deve tornar explícito.

### Exemplo citado: CRM Bundle

Um componente maior de CRM em PHP, com integrações com HubSpot e outros sistemas, pode incluir regras como:

- lead scoring;
- deal state management;
- sincronização de contatos;
- lógicas de retry;
- tipos de pagamento;
- exclusão de cenários B2B;
- deduplicação de contatos;
- escolha de plataforma de CRM;
- integração com billing;
- integração com usuários, cursos, email e banco de dados.

O ponto educacional é que, dependendo do tamanho do sistema, o relatório pode precisar descer mais ou menos no detalhe. Em empresas pequenas, um relatório por componente pode bastar. Em empresas grandes, talvez seja necessário ter agentes específicos para regras de negócio, segurança, testes ou diagramas.

## Testes e cuidado com falso conforto

Cobertura de teste sozinha não basta. Um sistema pode ter muitos testes que não verificam nada relevante, como testes triviais equivalentes a "1 é igual a 1".

Por isso, em um Project State maduro, pode fazer sentido ter um agente específico para avaliar testes:

- os testes cobrem edge cases?
- testam regras de negócio importantes?
- protegem caminhos críticos?
- cobrem integrações?
- cobrem apenas caminho feliz?
- existem testes fora da pasta do componente?

Em sistemas antigos, o padrão de testes pode ter mudado ao longo do tempo. Se os testes estiverem espalhados em pastas diferentes, o agente pode concluir que não existe cobertura suficiente apenas porque procurou nos caminhos errados. Isso deve virar instrução explícita no prompt.

## Três estruturas de prompt

Três formatos estruturais de prompt aparecem com frequência nesse tipo de workflow.

### 1. Prompt especializado com resultado específico

Usado por agentes especialistas, como auditor de dependências ou analisador arquitetural.

Estrutura comum:

- persona e escopo;
- objetivo;
- entradas;
- saída esperada;
- critério de qualidade;
- tratamento de ambiguidade;
- assumptions;
- instruções negativas;
- tratamento de erro;
- workflow interno.

Exemplo de aplicação: um Architectural Analyzer que nunca modifica código, lê código fonte, configurações, CI/CD, documentação, package managers e esquemas de banco, e retorna um relatório Markdown com seções predefinidas.

### 2. Workflow specification prompt

Usado como comando para iniciar o processo.

Estrutura comum:

- descrição do processo;
- resultado final esperado;
- template do output;
- restrições críticas;
- ordem das fases;
- regras de paralelismo;
- exemplos de uso;
- parâmetros aceitos;
- instruções negativas.

Esse prompt pode gerar um Project State completo e um README final. Ele também pode aceitar argumentos como:

- `project_folder`: analisar apenas uma pasta específica dentro de um repositório grande;
- `output_folder`: mudar onde os relatórios serão gerados;
- `ignore_folders`: ignorar pastas desnecessárias, como assets compilados, repositórios externos ou código gerado.

### 3. Role specification prompt

Usado para definir o orquestrador.

Estrutura comum:

- definição do papel;
- responsabilidades;
- framework operacional;
- princípios de tomada de decisão;
- padrão de comunicação;
- estratégia de composição;
- acompanhamento de progresso;
- política de paralelismo;
- formato do manifesto;
- critérios de qualidade.

O orquestrador precisa saber que seu papel é coordenar, não substituir os especialistas.

## Revisor e limite de iterações

Mesmo com bons prompts, os relatórios podem sair com erros. Uma prática útil é adicionar revisores:

- revisor de arquitetura;
- revisor de dependências;
- revisor de componente;
- ou um revisor genérico.

Mas existe um risco: loop infinito. Se o revisor manda corrigir, o agente corrige, o revisor revisa de novo e continua encontrando problemas, o workflow pode nunca terminar.

Por isso, uma instrução prática é limitar iterações:

- revisar no máximo 3 vezes;
- registrar pendências restantes;
- encerrar com observações quando não houver ganho proporcional.

## Ferramentas: o conceito vale mais que a ferramenta

Claude Code aparece como uma ferramenta possível para demonstração, mas o foco não é vender ou depender de uma ferramenta específica.

Ferramentas citadas ou discutidas:

- Claude Code;
- Codex;
- Gemini;
- Copilot;
- Cursor;
- Devin;
- SonarQube;
- LangSmith;
- LangGraph;
- n8n;
- MCPs;
- GitHub API;
- PlantUML para diagramas C4.

O ponto transferível é:

- prompts bem definidos;
- workflow explícito;
- agentes especialistas;
- isolamento de contexto quando disponível;
- artefatos persistidos;
- rastreabilidade.

## Perguntas e respostas importantes

### Da para fazer sem subagentes?

Sim, mas com menos automação. Se a ferramenta não tem subagentes, você pode executar etapas manualmente:

1. gerar arquitetura;
2. gerar dependências;
3. escolher um componente;
4. rodar análise do componente;
5. salvar o relatório;
6. repetir;
7. consolidar.

O que muda é o nível de esforço e a capacidade de isolamento de contexto.

### Todos os agentes precisam olhar o projeto inteiro?

Não. A ideia é fazer uma análise de alto nível primeiro e depois usar essa Visão como contexto para análises específicas. Um componente pode consultar dependências relacionadas, mas não precisa reler 100% da codebase.

### SonarQube fica defasado?

Não. IA não substitui ferramentas como SonarQube. Pelo contrário: um agente pode executar o SonarQube, ler o relatório e incorporá-lo ao Project State.

SonarQube é melhor para análise estática minuciosa, apontando problemas linha a linha. Um Project State de modernização tem outro objetivo: entender arquitetura, componentes, riscos, dependências, integrações e estratégia. Dependendo do caso, o nível de detalhe do SonarQube pode ser até excessivo para a primeira visão.

### Como atualizar documentação incrementalmente?

Uma sugestão prática é usar `git diff`.

Em vez de pedir para a IA reler tudo, você pode pedir que ela:

- leia o padrão atual da documentação;
- execute `git diff`;
- identifique o que mudou;
- atualize apenas as partes afetadas;
- gere commit detalhado.

Commits bem descritos, preferencialmente seguindo Conventional Commits, ajudam rastreabilidade e atualização futura de documentação.

### O que fazer em ferramentas com uma única janela de contexto?

Organizar o processo manualmente. Em ferramentas sem subagentes isolados, tudo que é chamado volta para a mesma janela de contexto. Isso limita automação em projetos grandes, mas não impede o uso dos prompts. O estudante pode rodar as fases separadamente e salvar artefatos.

### Como avaliar prompts?

A resposta curta é: rodar o prompt e avaliar o resultado. Avaliação envolve:

- versionar prompts;
- rodar por modelo;
- comparar resultados;
- definir métricas;
- usar critérios binários quando possível;
- usar ferramentas como LangSmith ou similares;
- testar, ajustar e repetir.

A frase central é que prompt virou um tipo de código: antes se debugava código; agora também se debugam prompts.

## Dicas práticas

- Não confie apenas em uma janela de contexto gigante.
- Defina o output final antes de pedir a análise.
- Use relatórios em camadas para projetos grandes.
- Peça explicitamente todos os componentes, não "alguns".
- Quando algo não puder ser verificado, prefira que o agente diga isso.
- Use revisores, mas limite o número de iterações.
- Não tente reinventar SonarQube com prompt; faça a IA consumir ferramentas especializadas.
- Controle ferramentas/MCPs disponíveis por agente.
- Ignore pastas irrelevantes, como assets compilados e repositórios externos.
- Use `git diff` para documentação incremental.
- Use commits detalhados para rastreabilidade.
- Adapte templates ao tamanho da empresa e do projeto.
- Trate os prompts como artefatos testáveis e evolutivos.

## Exemplos deste capítulo

Os exemplos em `examples/` aplicam os conceitos em tarefas observáveis:

- `1-architecture-report-prompt.py`: compara um prompt vago com um prompt estruturado para relatório arquitetural, incluindo cobertura explícita dos componentes, itens não verificados e chamada opcional de LLM.
- `2-project-state-artifact-builder.py`: gera um Project State mínimo com manifesto, relatório arquitetural, relatório de dependências, relatórios por componente e visão geral.
- `3-component-priority-score.py`: calcula acoplamento aferente/eferente, criticidade, cobertura de testes e risco para priorizar modernização.
- `4-bounded-report-review.py`: demonstra um revisor com limite de iterações, evitando loop infinito enquanto melhora um relatório de componente; quando LLM está habilitado, também solicita uma revisão por LLM do relatório final, sem equivaler a verificação independente dos fatos.

Eles não substituem uma ferramenta real de IA, mas ajudam a enxergar a estrutura do processo. Os exemplos 1 e 4 podem chamar um LLM se as variáveis `RUN_LLM` e `OPENAI_API_KEY` forem configuradas; os exemplos 2 e 3 permanecem locais porque o objetivo é inspecionar artefatos e métricas determinísticas.

## Pontos ambíguos ou incompletos

- Templates específicos de ferramenta podem variar; o conceito importante é separar agentes, entradas, saídas e critérios.
- Claude Code é apenas uma ferramenta possível; o workflow não depende dela.
- Referências a versões, planos comerciais e comparações de ferramentas envelhecem rápido e devem ser verificadas antes de orientar uma decisão atual.





## Notas factuais da gravação HTML (06/12/2026)

- PE-22, 35:56–36:08: salvar um manifesto permite reconstruir estado registrado, mas não garante retomada correta após falha. Verifique hash da base, artefatos, dependências, operações em curso e critérios antes de pular etapas.
- PE-23, 45:59: limitar iterações evita loop ilimitado, não garante aprovação. O script `4-bounded-report-review.py` verifica presença textual de cabeçalhos e usa fatos sintéticos; um relatório com cabeçalhos falsos pode passar. Não tratar o exemplo como auditor independente ou validação de fatos do código real.
- PE-24, 52:06–52:59: disponibilidade de subagentes é uma afirmação histórica dependente da versão e ferramenta. Não inferir ausência atual no Gemini/Copilot a partir da gravação. Consulte a documentação da ferramenta instalada. [Claude Code](https://code.claude.com/docs/en/how-claude-code-works). HTML original preservado; revisão integral pendente.
