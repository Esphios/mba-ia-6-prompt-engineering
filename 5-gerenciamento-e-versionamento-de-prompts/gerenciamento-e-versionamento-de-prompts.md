# Gerenciamento e Versionamento de Prompts

## Visão Geral

Este capítulo discute um ponto central da engenharia de prompts: prompt também é software. Isso significa que prompt precisa de organização, histórico, revisão, testes e estratégia de evolução.

A ideia principal é separar dois contextos diferentes:

1. Prompts usados para aumentar a produtividade de desenvolvedores e equipes.
2. Prompts usados dentro de aplicações e agentes que vão para produção.

Embora ambos sejam prompts, a forma de gerenciar, versionar e distribuir cada tipo muda bastante.

## Duas Perspectivas de Versionamento

### 1. Prompts para produtividade

São prompts usados no dia a dia para:

- explorar um codebase;
- planejar tarefas;
- gerar documentação;
- corrigir bugs;
- refatorar código;
- criar testes;
- executar workflows recorrentes, como commit, pull request e code review.

Nesse cenário, o prompt funciona como uma ferramenta de trabalho. Ele afeta diretamente a produtividade da equipe, mas normalmente não altera diretamente o comportamento de um sistema em produção.

### 2. Prompts para aplicações de IA

São prompts incorporados ao software:

- prompts de agentes;
- prompts de sistemas conversacionais;
- prompts usados em fluxos de inferência;
- prompts que definem comportamento de features em produção.

Nesse caso, o prompt é parte crítica do sistema. Alterar um prompt pode mudar o comportamento da aplicação em produção, então o rigor tende a ser maior.

## Princípio Central: Tratar Prompt Como Software

Se prompt é software, então ele deve ter:

- controle de versão;
- histórico de alterações;
- revisão por pares quando fizer sentido;
- testes ou formas de validação;
- documentação mínima;
- critério para promoção entre versões.

Para prompts de equipe, a recomendação central é simples: usar Git e aplicar práticas próximas às já adotadas para código.

## Prompts para Produtividade em Equipe

### Como pensar

Quando um prompt é compartilhado pela equipe, ele deixa de ser um artefato pessoal e passa a ser um ativo colaborativo. Isso muda o processo:

- várias pessoas testam;
- o prompt evolui por iteração;
- o comportamento pode variar conforme o modelo utilizado;
- ajustes deixam de ser puramente individuais.

### Fluxo recomendado

Um fluxo prático para equipe é:

1. Criar ou alterar o prompt.
2. Versionar a mudança.
3. Abrir pull request.
4. Pedir que outras pessoas testem.
5. Fazer review do prompt.
6. Aprovar e promover a nova versão.

Exemplo concreto:

1. alguém melhora um prompt de code review para reduzir falsos positivos;
2. versiona a mudança no repositório de prompts;
3. abre PR com antes e depois do prompt;
4. duas pessoas testam em pull requests reais do time;
5. a equipe decide se a nova versão melhora utilidade sem aumentar ruído;
6. só então o prompt vira padrão do time.

### Sobre testes e evaluation

Nem todo prompt pode ser validado com métricas totalmente objetivas. Isso acontece especialmente com prompts voltados à produtividade, porque eles costumam envolver várias iterações e uso mais aberto.

Ainda assim, isso não elimina a necessidade de avaliação. O ponto é que a avaliação pode ser:

- mais subjetiva;
- baseada em cenários de uso;
- guiada por exemplos esperados;
- apoiada por frameworks de evaluation.

## Gestão de Prompts de Uso Geral

### Recomendação de organização

Para prompts mais genéricos, a sugestão é manter um repositório dedicado de prompts. Esse repositório funciona como a fonte principal para materiais reutilizáveis entre projetos e entre pessoas do time.

### O que evitar

Não é recomendável copiar o repositório inteiro de prompts para dentro de cada projeto. Isso pode gerar:

- excesso de arquivos irrelevantes no contexto do projeto;
- ambiguidades para ferramentas de IA ao ler instruções conflitantes;
- duplicação e perda de controle sobre versões.

### Estratégia sugerida

Uma estratégia prática é:

- manter um repositório central de prompts;
- criar uma pasta local no projeto, como `.prompts`;
- usar links simbólicos apenas para os prompts relevantes naquele projeto;
- ignorar esses links no `.gitignore`, quando apropriado.

Essa abordagem reduz ruído e evita espalhar cópias do mesmo prompt em vários lugares.

Exemplo:

- o repositório central mantém prompts como `code-reviewer`, `bugfix-planner` e `pr-creator`;
- um projeto backend pode linkar apenas `code-reviewer` e `pr-creator` em uma pasta local `.prompts`;
- outro projeto de dados pode linkar `analysis-planner` e `sql-reviewer`, sem herdar o restante.

## Prompts Genéricos vs. Prompts Específicos de Projeto

Essa separação é importante:

| Tipo                              | Onde faz mais sentido ficar    | Exemplo                                                                 |
| --------------------------------- | ------------------------------ | ----------------------------------------------------------------------- |
| Prompt genérico de uso recorrente | Repositório central de prompts | Comandos utilitários, guias de linguagem, prompts de planejamento       |
| Prompt específico de um projeto   | Dentro do próprio projeto      | `AGENTS.md`, `CLAUDE.md`, `CODEX.md`, workflows e instruções do sistema |

Prompts específicos do projeto devem ficar no projeto porque fazem parte do contexto daquele software.

## Documentação do Repositório de Prompts

O repositório de prompts deve ter um `README.md` funcionando como índice categorizado.

Além disso, cada prompt ou conjunto de prompts pode ter sua própria documentação. Uma estrutura simples e útil inclui:

- nome do prompt;
- link para o arquivo principal do prompt;
- objetivo;
- modelos já testados;
- observações gerais;
- pequeno changelog das últimas alterações.

O changelog não é obrigatório, mas ajuda bastante quem está entrando no projeto ou tentando entender a evolução do prompt.

Exemplo de registro útil em README:

- `Prompt`: `agent-code-reviewer`
- `Objetivo`: revisar mudanças com foco em bugs, risco e testes ausentes
- `Modelos testados`: `gpt-4o-mini`, `gpt-4.1`
- `Última mudança`: reduziu sugestões cosméticas fora de escopo

## Sugestão de Categorias para o Repositório de Prompts

Uma forma útil de organizar o repositório é categorizar por finalidade.

| Categoria                 | Uso principal                             | Exemplos                                                            |
| ------------------------- | ----------------------------------------- | ------------------------------------------------------------------- |
| Exploração e planejamento | Entender o sistema antes de alterar       | análise de codebase, planejamento de features, revisão de segurança |
| Documentação              | Criar e manter artefatos de projeto       | DR, RFC, PRD, design docs                                           |
| Implementação             | Apoiar desenvolvimento com IA             | corrigir bugs, gerar testes, refatorar código                       |
| Linguagens e frameworks   | Especializar a IA para stacks específicas | Go, Spring, Laravel, LangGraph, LangChain                           |
| Infraestrutura            | Ajudar em operação e entrega              | Docker, Docker Compose, Kubernetes, Terraform, CI/CD                |
| Utilitários               | Automatizar tarefas recorrentes           | commit, pull request, code review                                   |

### Observação importante

Prompts especializados podem melhorar a adequação ao contexto; meça resultados e custos com tarefas representativas. Não há percentual universal de melhoria.

## Prompts Usados em Aplicações de IA

Aqui o raciocínio muda. O prompt não é apenas uma ferramenta de produtividade: ele passa a compor o comportamento do sistema.

Por isso, costuma ser necessário um mecanismo explícito de registro e versionamento.

### Conceito de registry

A ideia é manter um índice central com os prompts usados pela aplicação. Esse índice pode informar:

- identificador do prompt;
- versão atual;
- localização do arquivo;
- descrição;
- modelo associado;
- status ou metadados adicionais.

No capítulo, esse conceito aparece de forma concreta no arquivo [`prompt_registry.py`](src/prompt_registry.py), que carrega o registro central e resolve qual prompt está ativo.

Exemplo:

- `support_ticket_classifier` versão `v3`
- arquivo associado: `prompts/support/classifier_v3.yaml`
- modelo sugerido: `gpt-4o-mini`
- status: `active`

Com isso, a aplicação resolve o prompt ativo sem strings dispersas. A garantia depende de validar a identidade e versão declaradas no arquivo, limitar o caminho ao diretório de prompts e registrar o conteúdo/commit efetivamente usado. O registry original não validava essas condições; a versão revisada rejeita inconsistências, caminhos absolutos e escapes de diretório. Uma tag mutável não substitui um SHA imutável. Os testes estáticos verificam renderização, não qualidade da resposta do modelo.

### Exemplo de estrutura local

No exemplo do capítulo:

- os prompts ficam em `prompts/`;
- o índice principal fica em `prompts/registry.yaml`;
- o carregamento é feito por `PromptRegistry`;
- o método público principal é `get_prompt()`.

Esse padrão ajuda a separar:

- o código da aplicação;
- o catálogo de prompts;
- a versão ativa de cada prompt.

## Como Organizar Prompts Dentro do Projeto

Não existe uma única forma correta. A organização depende do sistema, mas algumas estratégias comuns são:

- por agente;
- por feature;
- por fluxo;
- por domínio;
- por etapa do pipeline.

O importante é que a estrutura deixe claro:

- onde cada prompt está;
- quem usa esse prompt;
- qual versão está ativa;
- quais metadados importam para operação e manutenção.

## Plataformas Externas de Gestão de Prompt

Além do versionamento local em arquivos, o capítulo também discute o uso de plataformas externas, como o LangSmith, para gerenciar prompts.

Esse modelo é útil quando:

- outras áreas da empresa também mexem em prompts;
- há necessidade de interface visual;
- o time quer separar melhor responsabilidade entre desenvolvimento e curadoria de prompts;
- faz sentido armazenar histórico, testes e publicação fora do repositório principal.

## LangSmith: Ideia Geral

O capítulo mostra um fluxo em que:

1. Um prompt é criado ou atualizado.
2. Ele é enviado para o LangSmith.
3. O sistema pode depois buscar esse prompt remotamente.
4. A aplicação passa a depender do identificador e da versão publicada.

No material deste capítulo, esse fluxo aparece em:

- [`langsmith_push.py`](src/langsmith_push.py)
- [`langsmith_client.py`](src/langsmith_client.py)

### Tags de prompt vs. tags de commit

Ao usar uma plataforma externa, é importante não confundir metadados organizacionais com identificadores reais de versão.

No LangSmith, `prompt tags` podem ser usadas para classificar e localizar prompts. Elas são úteis para registrar informações como:

- versão declarada no registry local;
- modelo recomendado;
- descrição;
- status operacional.

Essas tags não substituem automaticamente o identificador de commit usado para recuperar uma versão específica do prompt. Para buscar uma versão antiga, a aplicação precisa usar o identificador ou a tag de commit que a plataforma reconhece para aquele snapshot.

Essa distinção evita uma falsa sensação de versionamento. Colocar `v1.0.1` como tag de prompt ajuda na organização, mas não garante por si só que `pull_prompt("meu-prompt:v1.0.1")` vá recuperar exatamente aquela versão, se a tag de commit correspondente não existir.

### Cache e fonte da verdade

Quando a aplicação baixa prompts de uma plataforma externa, convém decidir qual sistema é a fonte da verdade:

- o repositório local;
- a plataforma externa;
- um processo de sincronização entre os dois.

Se a plataforma externa for usada em runtime, também é recomendável manter cache local do prompt carregado. Baixar o prompt em toda chamada aumenta latência, custo operacional e dependência de rede.

Uma estratégia comum é:

1. resolver o identificador e a versão desejada;
2. buscar o prompt remoto apenas quando necessário;
3. armazenar o resultado em cache;
4. invalidar o cache quando a versão ativa mudar.

Com isso, a aplicação continua usando prompts versionados sem transformar cada inferência em uma chamada adicional à plataforma de gestão.

### Separação de responsabilidades

Plataformas como LangSmith, PromptLayer ou Langfuse também mudam o fluxo de trabalho da equipe. Em muitos times, a pessoa que ajusta o prompt não é necessariamente quem mantém o código da aplicação.

Esse modelo pode ser útil quando:

- produto, conteúdo ou suporte participam da curadoria do prompt;
- a equipe precisa testar variações sem abrir PR para cada ajuste textual;
- o histórico de experimentos precisa ficar acessível fora do Git;
- a aplicação deve consumir uma versão publicada por identificador.

Mesmo assim, o contrato técnico continua sendo responsabilidade de engenharia: entradas, saídas, schema, validação, fallback, cache e observabilidade precisam estar definidos.

Exemplo de fluxo:

1. o time ajusta um prompt de documentação;
2. publica a nova versão no LangSmith;
3. a aplicação passa a fazer pull do identificador publicado;
4. um rollback pode apontar a aplicação de volta para a versão anterior se a mudança degradar a qualidade.

## Push de Prompt

Ao fazer push de um prompt para uma plataforma externa, normalmente você envia:

- o identificador do prompt;
- o template;
- metadados, como descrição e modelo;
- tags auxiliares.

O sistema pode usar hash do conteúdo para identificar versões publicadas. A deduplicação e o resultado de um push repetido dependem do serviço e da versão do SDK; não suponha uma regra universal de hash.

Exemplo:

- se alguém muda apenas o nome do arquivo local, mas o conteúdo do prompt é idêntico, o hash continua igual;
- a identidade do conteúdo precisa ser conferida no serviço; igualdade textual não prova igualdade de comportamento em modelos diferentes.

## Prompt Tags vs. Commit Tags

O capítulo diferencia dois conceitos:

| Conceito    | Função                                                                       |
| ----------- | ---------------------------------------------------------------------------- |
| Prompt tags | Metadados para organização, busca e classificação                            |
| Commit tags | Marcadores usados para apontar versões específicas que podem ser recuperadas |

Em outras palavras, nem toda tag visível em uma plataforma representa automaticamente uma versão recuperável do prompt.

## Pull de Prompt

Quando a aplicação faz pull do prompt remoto, a ideia é desacoplar:

- quem melhora e publica o prompt;
- quem consome o prompt no software.

Esse desacoplamento permite que o desenvolvedor integre o prompt pelo identificador e por uma tag ou versão publicada, sem precisar editar o conteúdo localmente toda vez.

### Recomendação operacional

Se você optar por buscar prompts de uma plataforma externa, vale considerar cache local. Isso evita chamadas remotas desnecessárias a cada execução.

Exemplo:

- a aplicação busca o prompt remoto no boot ou em intervalo controlado;
- durante as requisições normais, usa a cópia em memória ou em disco;
- isso reduz latência e evita depender da disponibilidade da plataforma a cada inferência.

## Relação Entre Conceito e Ferramenta

O ponto mais importante do capítulo não é a ferramenta em si. O foco está nos conceitos:

- separar prompts de produtividade de prompts de produção;
- definir estratégia de organização desde o início;
- escolher uma fonte de verdade;
- explicitar versionamento;
- permitir evolução controlada.

Ferramentas, formato de arquivo e framework podem mudar. O conceito continua válido.

## Resumo Prático

### Para prompts de produtividade

- trate como ativo de equipe;
- use Git;
- organize em repositório central;
- categorize por finalidade;
- documente minimamente;
- prefira reutilização a cópias espalhadas.

### Para prompts de aplicações

- mantenha registro explícito das versões;
- associe prompt a metadados e contexto de uso;
- deixe claro o prompt ativo em produção;
- considere testes e evaluation;
- use plataforma externa apenas quando ela realmente resolver um problema do fluxo.

## Fluxo Conceitual do Capítulo

```mermaid
flowchart TD
    A[Definir tipo de prompt] --> B{Uso principal}
    B -->|Produtividade| C[Versionar com Git]
    B -->|Aplicacao em producao| D[Criar registry de prompts]
    C --> E[Documentar e categorizar]
    C --> F[Compartilhar por repositorio central]
    D --> G[Associar versao e metadados]
    D --> H[Consumir localmente ou por plataforma externa]
    H --> I[Aplicar testes, evaluation e controle de rollout]
```

## Conclusão

Versionar prompt não é um detalhe operacional. É uma decisão de engenharia.

Quanto antes houver uma estratégia mínima de organização, melhor fica:

- a colaboração;
- a rastreabilidade;
- a manutenção;
- a segurança de alterar comportamento;
- a capacidade de evoluir sistemas com IA de forma previsível.


## Laboratório factual e regressão

Na raiz, execute `python -m pytest -q tests/test_factual_regressions.py` (Python 3.10+, PyYAML e pytest). Observe os casos de versão/ID conflitantes e caminhos fora do diretório. Para verificar o conjunto estático existente: `python -m pytest -q 5-gerenciamento-e-versionamento-de-prompts/tests/test_prompts.py`. Leia a [transcrição anotada](transcricao-revisada.md) e o [registro factual](../docs/factual-review.md).


## Complemento factual e contrato do laboratório (07/12/2026)

- Links simbólicos são referências de filesystem, não isolamento de segurança. `.gitignore` não deixa de rastrear arquivos já versionados. Verifique o destino, escopo de leitura e revisão dos prompts compartilhados. AGENTS.md/CLAUDE.md e outros nomes dependem da ferramenta.
- SemVer pressupõe um contrato público definido; versões já publicadas não devem ser alteradas. A versão histórica v1.0.1 do criador de descrição de PR declarava 1.0.0, em conflito com o registry. Preservamos ambos os arquivos históricos e criamos v1.0.2 candidata, com o mesmo template e testes de v1.0.1, corrigindo a declaração de versão. O registry local candidato aponta a nova versão; isso não é publicação LangSmith ou promoção de produção.
- Registry: YAML com chaves string únicas, campos obrigatórios não vazios, identidade/versão coerentes, caminhos confinados à raiz de prompts e formato f-string restrito a placeholders nomeados simples. Chaves duplicadas, formatos não suportados, variáveis duplicadas/ausentes/sobrando e acesso a atributos são rejeitados. Chaves literais escapadas usam {{ e }}. É contrato local para arquivos confiáveis; não é sandbox de templates arbitrários nem garantia contra alteração concorrente de arquivos.
- Os testes estáticos não invocam LLM. Validam fixtures, entradas obrigatórias, defaults opcionais alinhados às dataclasses, placeholders e texto renderizado. Não confundam aprovação sintática com qualidade, segurança ou estabilidade semântica. Os scripts continuam selecionando gpt-4o-mini explicitamente, enquanto o registry informa gpt-5-nano: o metadado model não governa a execução atual. A escolha de modelo efetivo, parâmetros, contrato de saída e avaliação precisa de decisão e evidência próprias.
- YAML _type: prompt é a convenção da demonstração LangChain, não esquema universal de LangSmith. O exemplo de criação de PR apenas produz descrição. SDK, modelo, permissões e versão efetiva precisam ser verificados antes de execução; nenhuma inferência ou publicação remota faz parte da regressão offline.
- Em LangSmith, tags de prompt são metadados; commit tags como dev/prod são referências potencialmente mutáveis. Fixe commit hash para reprodução, registre workspace/owner, identificador, versão efetivamente usada e digest; cache por identidade e revisão, com atualização explícita, política de falha, rollback e controle de acesso. Não desserialize configurações de prompts públicos sem revisão de confiança. Tracing pode conter dados sensíveis; defina minimização e retenção. As regras de nomes, UI, números de downloads, preço e comportamento de push da gravação não são garantias atuais.
- Verifique tanto contratos de dados quanto avaliação representativa e revisão independente antes de rollout. A curadoria por outras áreas não transfere a responsabilidade pelos controles de segurança e integração.

Evidência: [revisão por seção](../docs/factual-review-prompt-management.md).
