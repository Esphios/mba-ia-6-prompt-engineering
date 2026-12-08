# Capítulo 1: Tipos de Prompts

Este capítulo apresenta o conjunto base de técnicas de prompt engineering usado ao longo do restante do curso. A ideia central é simples: cada técnica modifica a maneira de condicionar ou organizar a resposta; o ganho de controle é hipótese a verificar.

Prompt engineering, neste contexto, não é apenas "escrever uma pergunta melhor". É o processo de desenhar, testar e ajustar instruções para que o modelo produza uma saída útil, verificável e adequada ao custo, à latência e ao risco da aplicação.

Essa visão é importante porque o mesmo prompt pode ter resultados diferentes quando muda o modelo, o nível de detalhe, a quantidade de exemplos ou a forma de pedir raciocínio. Em protótipos, um prompt longo pode ser aceitável para explorar possibilidades. Em software, especialmente com muitas chamadas, cada token extra afeta custo e tempo de resposta.

## Progressão conceitual do capítulo

O capítulo parte de técnicas simples, como `Role Prompting` e `Zero-shot`, e avança até estruturas mais elaboradas, como `Tree of Thought`, `ReAct`, `Prompt Chaining` e `Least-to-Most`.

Em termos pedagógicos, a progressão faz sentido porque cada técnica introduz um novo tipo de controle:

- definir papel e contexto;
- fornecer ou não exemplos;
- tornar o raciocínio intermediário mais explícito;
- explorar múltiplos caminhos antes de decidir;
- encadear etapas;
- decompor problemas maiores em partes menores.

Três cuidados aparecem em várias técnicas do capítulo: estruturas mais elaboradas aumentam custo e latência, exemplos em excesso podem criar ambiguidade, e fluxos ReAct só são confiáveis quando as observações vêm de evidências reais.

## Dimensões práticas que atravessam todas as técnicas

Quatro dimensões devem acompanhar qualquer escolha de prompt:

- qualidade: a resposta precisa resolver a tarefa, não apenas parecer convincente;
- custo: prompts maiores, múltiplas amostras e cadeias com várias etapas consomem mais tokens;
- latência: chamadas sequenciais podem acumular espera; chamadas concorrentes têm outro caminho crítico, com overhead e limites de capacidade;
- testabilidade: prompts usados em aplicação precisam ser observáveis, comparáveis e ajustáveis.

Plataformas de gestão e observabilidade de prompts, como ferramentas de tracing e avaliação, entram nesse ponto: elas ajudam a registrar versões, comparar respostas, medir custo e entender como o prompt se comporta em produção. O capítulo não aprofunda essas ferramentas, mas prepara o vocabulário necessário para estudá-las depois.

## Mapa conceitual das técnicas

| Técnica | Mecanismo principal | Quando tende a ajudar |
| --- | --- | --- |
| Role Prompting | define papel, especialidade, tom ou contexto | quando a resposta depende muito de perspectiva ou público |
| Zero-shot | usa apenas instrução, sem exemplos | quando a tarefa é simples ou barata de testar |
| One-shot / Few-shot | ensina por demonstração | quando formato e padrão importam |
| Chain of Thought | solicita passos intermediários textuais | quando a técnica melhora o resultado em avaliação; não prova fidelidade interna |
| Self-Consistency | compara múltiplas cadeias de raciocínio | quando existe resposta objetiva e alta variância |
| Tree of Thought | explora alternativas em árvore | quando há trade-offs e múltiplos caminhos plausíveis |
| Skeleton of Thought | estrutura e expande pontos em paralelo | quando as partes podem ser geradas separadamente e a latência pode melhorar |
| ReAct | alterna raciocínio, ação e observação | quando a tarefa exige investigação iterativa |
| Prompt Chaining | divide a solução em etapas sequenciais | quando há pipeline natural com saídas intermediárias |
| Least-to-Most | resolve do mais simples ao mais complexo | quando a decomposição progressiva ajuda o modelo |

## Como pensar a escolha de técnica

Há quatro perguntas úteis antes de escolher uma abordagem:

1. A tarefa precisa de contexto ou persona específica?
2. O formato da saída pode ser aprendido só por instrução, ou precisa de exemplos?
3. O problema exige evidências intermediárias verificáveis, independentemente da explicação produzida?
4. A solução precisa ser linear, em árvore ou em várias etapas encadeadas?

Essas perguntas não substituem experimento, mas ajudam a evitar dois erros comuns:

- usar técnicas complexas demais para tarefas simples;
- pedir raciocínio detalhado quando o ganho real é pequeno diante do custo.

## Técnicas baseadas em instrução e exemplo

### Role Prompting

Define papel, persona, tom ou especialidade do modelo antes da tarefa principal.

Funciona melhor quando a perspectiva muda a qualidade da resposta, como em docência, revisão técnica, atendimento ou análise de arquitetura. O ganho costuma estar menos em "dar inteligência" ao modelo e mais em reduzir ambiguidade de contexto.

Quando usar:

- para ajustar tom, profundidade técnica ou público-alvo;
- para manter respostas consistentes em agentes com persona fixa;
- para reduzir ambiguidades de contexto;
- para simular papéis distintos em revisão, suporte, ensino ou análise.

Limitações:

- o papel pode perder força em interações longas;
- instruções posteriores podem sobrescrever a persona inicial;
- em tarefas simples, o ganho pode não compensar o custo extra de tokens.

Exemplo:

- prompt genérico: `Explique este controller em Spring Boot.`
- prompt com role: `Você é um arquiteto de software Java especializado em Spring Boot. Explique este controller para um desenvolvedor júnior, destacando responsabilidade, dependências e riscos de manutenção.`

O segundo prompt não ensina novos conhecimentos ao modelo; pode melhorar o enquadramento da resposta.

### Zero-shot

Executa a tarefa sem exemplos, confiando apenas na instrução e no conhecimento prévio do modelo.

É um ponto de partida útil quando a tarefa já é bem conhecida pelo modelo e custo e latência importam. Também é a forma mais clara de medir a capacidade base do modelo para aquele problema.

Zero-shot não significa prompt curto obrigatoriamente. Um prompt pode ter bastante contexto e ainda ser zero-shot se não trouxer exemplos de entrada e saída. A característica central é a ausência de demonstração.

Quando usar:

- para tarefas simples, diretas ou muito conhecidas pelo modelo;
- quando latência e custo importam;
- para medir a capacidade base do modelo;
- para resumos, classificações, explicações curtas e tarefas similares.

Limitações:

- pode oferecer menos exemplos de formato e estilo; schemas e instruções explícitas também funcionam sem demonstrações;
- tende a oscilar mais em tarefas complexas;
- pequenas mudanças no enunciado podem alterar bastante o resultado.
- a troca de modelo pode alterar custo, latência e verbosidade mesmo quando o prompt é igual.

Exemplo:

- `Classifique este comentário de pull request como positivo, neutro ou negativo.`

Esse tipo de tarefa tende a funcionar bem em zero-shot porque:

- o objetivo é simples;
- o formato esperado é curto;
- o modelo já conhece o tipo de classificação pedida.

### One-shot / Few-shot

Ensina o padrão esperado com um ou mais exemplos.

É útil quando o modelo precisa aprender formato, tom ou regra de classificação por demonstração. O risco aqui é confundir o modelo com exemplos ruins, excessivos ou inconsistentes.

O ponto crítico é que exemplos também viram instruções. Um exemplo ambíguo, contraditório ou excessivamente específico pode enviesar a resposta mais do que ajudar. Por isso, one-shot e few-shot devem ser tratados como material de treino em miniatura, não como decoração do prompt.

Quando usar:

- quando o formato da saída precisa ser aprendido por demonstração;
- quando a tarefa depende de padronização de estilo ou classificação;
- quando você quer reduzir variação entre respostas.

Limitações:

- a qualidade depende fortemente da qualidade dos exemplos;
- o custo em tokens cresce rápido;
- exemplos excessivos ou conflitantes podem introduzir ambiguidade.
- exemplos demais podem enviesar ou tornar instável uma classificação que parecia simples.

Exemplo:

- entrada: `Escreva findings de code review em JSON.`
- one-shot: mostrar um único exemplo com campos como `type`, `severity`, `line` e `explanation`
- few-shot: mostrar dois ou três exemplos cobrindo bugs reais, code smell e problema de performance

Nesse caso, os exemplos ensinam não só o formato do JSON, mas também o nível de detalhe esperado.

Para observar esse risco, rode `examples/10-few-shot-ambiguity-audit.py`. O script compara um exemplo insuficiente, um conjunto coerente e um conjunto ruidoso de exemplos para a mesma tarefa de classificação de logs.

## Técnicas baseadas em raciocínio explícito

### Chain of Thought

Pede uma explicação passo a passo, técnica que pode melhorar certas tarefas com lógica intermediária. A explicação produzida não é registro fiel garantido do processo interno: pode racionalizar uma resposta errada ou omitir fatores causais. Para modelos de raciocínio da OpenAI, a orientação atual é começar com instruções diretas, sem pedir cadeia de pensamento; exija evidências verificáveis, cálculos e testes em vez de uma suposta auditoria do pensamento. [Turpin et al., NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/ed3fea9033a80fea1376299fa7863f4a-Abstract.html); [Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices).

É valioso quando o problema tem dependências internas, cálculo, comparação ou planejamento. Em contrapartida, aumenta custo e latência e pode produzir explicações convincentes, mas erradas.

Em modelos que já fazem raciocínio interno mais sofisticado, pedir uma cadeia explícita pode não trazer ganho proporcional. Antes de usar CoT por padrão, compare a qualidade obtida com uma instrução mais simples e verifique se o raciocínio exposto realmente ajuda na auditoria.

Quando usar:

- em problemas com decomposição lógica, cálculo ou análise intermediária;
- quando resultados intermediários podem ser verificados independentemente;
- quando o modelo tende a errar por pular etapas.

Limitações:

- aumenta custo, latência e tamanho da resposta;
- o raciocínio pode parecer convincente e ainda assim estar errado;
- em tarefas simples, o benefício costuma ser pequeno.

Exemplo:

- problema: `Analise este diff e diga se existe risco de regressão.`
- sem CoT: o modelo pode responder só com uma opinião curta;
- com CoT: ele pode passar por impacto em contrato, compatibilidade, testes, migração e efeitos colaterais antes de concluir.

### Self-Consistency

Na formulação original, amostra diversas trajetórias de raciocínio e agrega respostas finais. Pedir três caminhos dentro de uma única resposta, como no exemplo `3.1-CoT-Self-consistency.py`, é uma aproximação didática, não três amostras independentes. Maioria não é prova de verdade; vieses correlacionados podem produzir consenso incorreto. [Wang et al.](https://arxiv.org/abs/2203.11171).

O objetivo é agregar respostas de trajetórias amostradas. O resultado pode reduzir erros em tarefas específicas; correlação, viés e normalização das respostas afetam a votação. É especialmente útil em lógica e matemática, desde que exista um critério claro para extrair e comparar respostas finais.

Quando usar:

- quando a tarefa tem resposta objetiva e você quer mais confiança;
- quando uma cadeia única oscila demais entre execuções;
- quando faz sentido comparar caminhos alternativos e votar na saída final.

Limitações:

- multiplica custo e latência;
- não garante correção;
- exige um marcador ou critério claro para extrair a resposta final.

Exemplo:

- pergunta: `Qual a melhor ordem para migrar este módulo sem quebrar compatibilidade?`
- o sistema coleta três amostras separadas; a separação não garante independência estatística;
- depois compara as conclusões finais e escolhe a ordem mais recorrente ou mais consistente com os critérios definidos.

## Técnicas baseadas em exploração estruturada

### Tree of Thought

Na formulação de Tree of Thoughts, a busca explora estados intermediários, avalia candidatos e pode olhar adiante ou retroceder. O exemplo `4-ToT.py` pede alternativas em uma única chamada; é brainstorming inspirado em ToT, não uma busca externa que implementa o algoritmo. [Yao et al.](https://arxiv.org/abs/2305.10601).

Essa técnica é indicada quando há múltiplas alternativas plausíveis e trade-offs relevantes. Sem critérios explícitos de avaliação, porém, a árvore vira apenas brainstorming mais caro.

A diferença para self-consistency é o formato de exploração. Self-consistency repete caminhos para buscar convergência de resposta; Tree of Thought cria alternativas distintas, compara ramos e escolhe com base em critérios.

Quando usar:

- quando há várias alternativas plausíveis com trade-offs relevantes;
- para brainstorming com seleção estruturada;
- para comparar estratégias, arquiteturas ou decisões técnicas.

Limitações:

- pode consumir mais tokens e latência do que uma cadeia linear;
- depende de critérios de avaliação bem definidos;
- pode virar complexidade desnecessária em problemas pequenos.

Exemplo:

- tarefa: decidir entre `monólito modular`, `microserviço` ou `modularização interna com filas` para um sistema em crescimento;
- cada ramo avalia custo de adoção, risco operacional, impacto no time e facilidade de rollback;
- só depois o modelo escolhe a alternativa mais adequada.

### Skeleton of Thought

Cria um esqueleto inicial e expande pontos em paralelo (chamadas concorrentes ou decodificação em lote), agregando as saídas. Um outline seguido de expansão sequencial não reproduz o mecanismo de aceleração do trabalho original; medir latência e adequação depende da tarefa. [Ning et al., ICLR 2024](https://arxiv.org/abs/2307.15337).

É uma técnica de estruturação, não apenas de raciocínio. Ajuda principalmente em documentos longos, respostas compostas ou materiais que exigem coerência entre seções.

Quando usar:

- em respostas longas que precisam de organização;
- para artigos, ADRs, planos, checklists e documentação;
- quando você quer controlar a estrutura antes de detalhar.

Limitações:

- um esqueleto ruim leva a uma expansão ruim;
- múltiplas etapas podem aumentar custo; a expansão paralela pode reduzir latência quando os tópicos são separáveis, conforme overhead e capacidade;
- tópicos ambíguos podem degradar a expansão final.

Exemplo:

- objetivo: gerar um ADR;
- primeiro o modelo cria o esqueleto com `Contexto`, `Problema`, `Opções`, `Decisão`, `Consequências`;
- depois expande cada seção.

Isso tende a produzir respostas mais organizadas do que pedir o ADR completo de uma vez.

## Técnicas baseadas em orquestração

### ReAct

Alterna raciocínio, ação e observação em ciclos sucessivos. O ReAct original interage com o ambiente; escrever rótulos Thought/Action/Observation não executa ferramentas. O exemplo `6-ReAct.py` apenas pede o formato sobre evidências fornecidas e não implementa um loop externo de ação. [Yao et al.](https://arxiv.org/abs/2210.03629).

É apropriada quando o agente precisa investigar, testar hipótese, observar evidência e então ajustar o próximo passo. O principal risco é simular ações ou observações que não ocorreram de fato.

Em uso sério, a observação deve vir de evidência real: log, arquivo, consulta, teste, API ou ferramenta executada. Se a observação for apenas imaginada pelo modelo, o formato ReAct perde justamente a propriedade que o torna útil.

Quando usar:

- em tarefas de investigação, verificação ou depuração;
- quando o problema depende de evidências intermediárias;
- quando é útil separar hipótese, ação e observação.

Limitações:

- consome muitos tokens;
- pode gerar respostas verbosas;
- sem controle adequado, o modelo pode simular ações ou observações inexistentes.

Exemplo:

- cenário: depurar um teste que falha em CI;
- raciocínio: levantar hipótese sobre timeout ou fixture;
- ação: ler log, abrir arquivo de configuração, comparar ambiente;
- observação: ajustar a hipótese a partir do que foi realmente encontrado.

### Prompt Chaining

Divide um problema em múltiplas etapas sequenciais, em que a saída de uma etapa alimenta a próxima.

Ajuda quando há fases naturalmente distintas, como extrair, estruturar, gerar e revisar. O ponto crítico é padronizar a saída intermediária para evitar propagação de erro.

Quando usar:

- quando a tarefa já tem pipeline natural com fases distintas;
- quando etapas diferentes pedem prompts ou modelos diferentes;
- quando a saída intermediária precisa ser auditável.

Limitações:

- aumenta latência e custo;
- erros podem se propagar pela cadeia;
- parsing ruim entre etapas quebra o fluxo.

Exemplo:

1. extrair requisitos de um ticket;
2. transformar requisitos em checklist técnico;
3. gerar plano de implementação;
4. gerar testes.

Separar fases pode facilitar controle e verificação; compare com uma única chamada e valide as saídas intermediárias.

### Least-to-Most

Resolve o problema do mais simples para o mais complexo, acumulando contexto progressivamente.

É especialmente útil quando uma resolução direta falha porque o problema é grande demais ou exige dependências progressivas entre subproblemas.

Quando usar:

- quando o problema é grande demais para ser resolvido corretamente de uma vez;
- quando há dependência natural entre etapas de complexidade crescente;
- quando faz sentido construir contexto progressivamente.

Limitações:

- a decomposição inicial pode sair ruim;
- erros nas primeiras etapas contaminam as seguintes;
- pode ser excessivo para tarefas pequenas.

Exemplo:

- tarefa complexa: documentar o fluxo completo de autenticação;
- passo 1: identificar entradas e saídas;
- passo 2: mapear dependências;
- passo 3: descrever fluxo principal;
- passo 4: listar exceções e riscos.

Esse caminho progressivo reduz a chance de o modelo tentar "abraçar tudo" desde o início.

## Critérios práticos de comparação

As técnicas podem ser comparadas por cinco dimensões recorrentes:

- custo em tokens;
- latência;
- facilidade de auditoria;
- robustez a tarefas complexas;
- necessidade de estruturação explícita.

Não existe técnica universalmente melhor. Em produção, muitas vezes a melhor escolha é a técnica mais simples que ainda entrega qualidade suficiente.

Para tangibilizar essa comparação, rode `examples/9-token-budget-tradeoff.py`. Ele usa uma estimativa local simples para mostrar como zero-shot, few-shot, Chain of Thought e self-consistency podem ter custos relativos muito diferentes para uma tarefa pequena.

Para ReAct, rode também `examples/11-react-evidence-trace.py`. Ele solicita o formato Thought/Action/Observation sobre evidências locais de código, schema e log. As hipóteses devem ser verificadas contra essas evidências; o formato por si só não confirma a ação nem a conclusão.

Os exemplos da pasta `examples/` usam chamadas reais de LLM para que diferenças de resposta, raciocínio, custo e tokens sejam observáveis. Configure `OPENAI_API_KEY` antes de executá-los.

## Síntese

- role e zero-shot aumentam controle com baixo overhead;
- few-shot aumenta aderência a padrões;
- CoT pode melhorar resultados em tarefas específicas e self-consistency pode reduzir variância; nenhum garante explicação fiel, independência das amostras ou correção;
- ToT, SoT, ReAct, chaining e least-to-most entram quando o problema exige estrutura mais forte;
- o segredo do capítulo não é decorar nomes, e sim entender qual mecanismo cada técnica adiciona.


## Revisão factual direcionada (06/12/2026)

Consulte a [transcrição anotada](transcricao-revisada.md) e o [registro de verificação factual](../docs/factual-review.md). Os exemplos originais de técnicas são preservados; aproximações didáticas não são apresentadas como reprodução integral dos artigos. Cobertura integral e avaliação independente pendentes.


## Complemento factual e verificação (07/12/2026)

A leitura das 18 seções está agrupada no [registro completo](../docs/factual-review-prompt-types.md). Os exemplos de votos e ações são didáticos: a trilha genérica de self-consistency agora exige maioria estrita de todas as amostras solicitadas, contabiliza respostas inválidas e não inventa resposta quando falta o marcador. Um único voto não evidencia acordo entre trajetórias. A regra local é conservadora, não reprodução exata de todos os algoritmos de agregação. Para teste offline: `python -m unittest discover -s generic -p test_consensus.py -v`. O teste não chama modelos. Nenhuma mensagem de commit gerada ou resposta ReAct prova execução real. Em tarefas críticas, validar contratos e ações externamente; no exemplo monetário, preferir representação decimal exata, não float64.
