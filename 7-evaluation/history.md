# History

## Finalidade deste arquivo

Este arquivo preserva material retirado do corpo principal de [prompt-evaluation.md](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\prompt-evaluation.md) durante a reestruturação editorial do capítulo.

O objetivo é garantir que nenhuma informação relevante da versão transcrita seja perdida. Por isso, este arquivo concentra:

- ordem narrativa original das aulas;
- detalhes circunstanciais de execução;
- observações pontuais sobre ferramentas e dashboards;
- exemplos de resultados citados oralmente;
- formulações redundantes ou excessivamente conversacionais;
- notas que eram úteis para rastreabilidade, mas pesavam no fluxo didático do arquivo principal.

## Reorganização editorial

### O que mudou

O arquivo principal foi reescrito para ficar mais estudável e alinhado ao restante do curso. Na prática:

- a aula deixou de seguir a ordem da fala e passou a seguir uma ordem temática;
- exemplos foram conectados explicitamente aos scripts e prompts reais da pasta;
- conceitos recorrentes foram consolidados em seções únicas;
- repetições, pausas de gravação e comentários operacionais foram deslocados para este histórico.

### O que foi preservado aqui

Nada foi intencionalmente descartado sem rastro. O que saiu do arquivo principal permaneceu aqui em uma destas formas:

1. resumo fiel da passagem original;
2. lista de detalhes operacionais citados em aula;
3. registro dos valores, nomes de experimentos e observações mencionadas pelo instrutor;
4. mapeamento entre a ordem original da transcrição e a nova estrutura temática.

## Ordem original da transcrição

A versão original seguia aproximadamente esta sequência de tópicos:

1. introdução a prompt evaluation;
2. o que devemos avaliar;
3. entendendo objetivos;
4. métricas e tipos de avaliação;
5. evaluators;
6. datasets;
7. entendendo estrutura dos exemplos;
8. executando primeira avaliação;
9. evaluators binários;
10. score com range;
11. additional criteria;
12. embedding distance;
13. revisor otimista;
14. revisor verboso;
15. alucinação e sem utilidade;
16. cenas para os próximos capítulos;
17. precision;
18. recall;
19. F1;
20. quando usar no mundo real;
21. entendendo 3 tipos de prompt;
22. calculando as métricas;
23. comparação na prática;
24. entendendo pairwise evaluator vs evaluation;
25. contexto do nosso experimento;
26. executando pairwise;
27. refazendo evaluation com prompt otimizado;
28. pairwise com justificativa do LLM-as-Judge.

Na versão reestruturada, esses mesmos pontos foram reorganizados por conceito e conectados aos arquivos reais do capítulo.

## Notas preservadas dos trechos introdutórios

### Introdução e motivação original

A transcrição enfatizava de forma repetida que:

- uma das perguntas mais comuns em Prompt Engineering é como saber se um prompt é bom ou ruim;
- a resposta depende de critérios claros;
- sem avaliação, o trabalho tende a cair em tentativa e erro;
- o prompt afeta custo, experiência do usuário e comportamento da IA.

### Tríade enfatizada em aula

O instrutor repetiu algumas vezes a necessidade de responder:

- por que avaliar;
- como avaliar;
- quem vai avaliar.

Essa repetição foi condensada no arquivo principal, mas a ênfase original era de que respostas diferentes para essas três perguntas levam a processos de evaluation completamente diferentes.

## Notas preservadas sobre objetivos de avaliação

Na explicação original, os objetivos foram apresentados como termos comuns de mercado, ferramentas, APIs e tutoriais. Havia observações narrativas que foram compactadas no material principal:

- `correctness` foi explicado como comparação com uma referência conhecida;
- `relevance` foi descrito com exemplos simples de resposta fora de contexto;
- `faithfulness` e `groundedness` foram apresentados como próximos, mas não idênticos;
- `conciseness` foi ilustrado pelo problema de receber "dez páginas" quando se queria objetividade;
- `helpfulness` foi separado da ideia de correção;
- `harmfulness`, `bias` e `toxicity` foram colocados como preocupações de segurança e adequação;
- `format adherence` apareceu com foco em JSON válido, schema e regex;
- `efficiency` foi associada a latência, custo, throughput e tokens;
- `pairwise preference` foi introduzido como comparação entre prompts A e B.

## Notas preservadas sobre tipos de métricas

O instrutor também detalhou oralmente diferenças entre categorias:

### Métricas objetivas ou determinísticas

Foram citadas como exemplos:

- precision;
- recall;
- F1;
- exact match;
- string distance;
- embedding similarity;
- JSON validation;
- schema validation.

Foi reforçado que nelas há menos subjetividade, porque a lógica está em fórmula, distância, match ou validação de estrutura.

### Métricas subjetivas

Foram tratadas como passíveis de julgamento por:

- humanos;
- outras IAs;
- LLM-as-Judge.

O instrutor comentou que nomes podem variar conforme plataforma, mas termos como `criteria evaluator`, `custom rubric` e `LLM judge rating criteria` costumam apontar para esse mesmo universo.

### Métricas sistêmicas

A narração original destacava:

- latência;
- consumo de tokens;
- preço;
- throughput;
- pass rate.

### Ground truth

O termo foi explicitamente chamado de "fonte da verdade". O exemplo usado era um dataset com vários testes já conhecidos de antemão.

## Notas preservadas sobre evaluators

### Code evaluator

A versão transcrita enfatizava que o code evaluator normalmente trabalha com:

- entrada;
- saída;
- referência opcional.

Também foi dito que o retorno poderia ser:

- número;
- string;
- boolean.

### Exemplo oral de exact match

Foi usado um exemplo simplificado de pergunta e resposta:

- pergunta: qual banco de dados mais utilizado no mundo?;
- referência citada em aula: PostgreSQL;
- se a saída fosse exatamente PostgreSQL, isso ilustraria um exact match binário.

O exemplo é preservado aqui como referência histórica da explicação oral, não como afirmação normativa do capítulo.

### LLM-as-Judge

Na narração original, o juiz era apresentado como uma LLM recebendo uma rubrica para avaliar:

- relevância;
- concisão;
- adequação da resposta ao contexto.

### Pairwise evaluator

Foi enfatizado oralmente que pairwise evaluation e pairwise evaluator não são sinônimos:

- o primeiro é a comparação;
- o segundo é o agente ou sistema que realiza a comparação.

### Summary evaluator e composite evaluator

As explicações originais destacavam:

- summary evaluator como agregador de scores de um dataset inteiro;
- composite evaluator como camada adicional com média ponderada, por exemplo correctness 0,9, relevance 0,7 e conciseness 0,8 com pesos distintos.

## Notas preservadas sobre datasets

### Origem do dataset

A gravação original descrevia duas rotas principais:

1. extrair casos reais de produção, estruturar e normalizar;
2. usar a própria IA para gerar um dataset inicial.

### Dificuldade prática mencionada

Foi dito explicitamente que conseguir um dataset "expressivo" costuma ser uma das partes mais chatas e bloqueadoras da avaliação.

### Estrutura de dataset citada em aula

No conjunto usado para `1-basic`, o instrutor mencionou um formato com:

- `inputs` contendo linguagem, tarefa, código e metadados;
- `outputs` contendo `findings` e `summary`.

Também comentou um exemplo com:

- linguagem Go;
- tópico `HTTP Client`;
- categoria `robustez`;
- finding `Missing Timeout`;
- recomendação envolvendo contexto, checagem de erros HTTP e retry.

## Registro histórico dos exemplos básicos

### 1. Primeira avaliação: JSON e schema

O trecho original associava essa etapa a:

- upload prévio de dataset para o LangSmith;
- uso de prompt em YAML;
- wrapper da OpenAI com tracing;
- evaluator built-in `json_validity`;
- validação customizada de schema por função própria.

### Observações operacionais citadas

Foram mencionados em aula:

- o nome do dataset carregado na plataforma;
- a visualização em `Datasets & Experiments`;
- a decisão de usar chamadas por API em vez de clicar apenas na interface;
- a repetição de estrutura entre exemplos para manter o código didático.

### Resultado mencionado em aula

O instrutor comentou que, nesse primeiro experimento:

- todos os JSONs eram válidos;
- todos os outputs passaram na validação de schema;
- os resultados apareciam como score 1 em ambas as métricas.

## Registro histórico dos evaluators binários

Na explicação oral do exemplo binário, foram preservados os seguintes pontos:

- existência de duas funções de preparo de dados, uma com referência e outra sem referência;
- uso de `conciseness` e `helpfulness` sem referência;
- uso de `correctness` com referência;
- interpretação dos resultados como contadores de `yes` e `no`.

### Resultado citado em aula

Na gravação, foi mencionado um cenário em que:

- `conciseness` apareceu com 18 respostas positivas;
- `helpfulness` apareceu com 18 respostas positivas;
- `correctness` apareceu com maioria positiva, mas com alguns `no`, usados para inspeção manual posterior.

Esses números foram tratados como exemplos observados naquele momento da demonstração.

## Registro histórico dos scores contínuos

O trecho original sobre `score_string` fazia questão de repetir a diferença entre:

- formato binário, com 0 ou 1;
- formato contínuo, normalizado entre 0 e 1.

### Critérios citados em aula

- conciseness;
- coherence;
- detail;
- depth;
- relevance com referência.

### Resultados citados oralmente

Foram narrados valores aproximados como:

- coherence `0.85`;
- conciseness `0.78`;
- depth `0.79`;
- detail `0.81`;
- relevance `0.82`.

Esses valores foram preservados aqui porque apareciam como parte importante da explicação da diferença entre score binário e score em faixa.

## Registro histórico dos critérios customizados

### Custom criteria citados explicitamente

- `faithfulness`;
- `format_adherence`;
- `code_specificity`.

### Formulações orais preservadas

Na transcrição, o instrutor definia os critérios com descrições próximas destas:

- `faithfulness`: não inventar problemas ou contexto que não existe no código;
- `format_adherence`: responder apenas no formato pedido, sem texto extra, markdown ou explicação adicional;
- `code_specificity`: apontar linhas, usar termos técnicos e trazer dados relevantes.

### Resultados mencionados

Foram citados valores observados no experimento:

- `code specificity`: `0.91`;
- `faithfulness`: `0.71`;
- `format adherence`: `0.98`.

Também foi comentado em aula que uma resposta podia perder pontos em aderência de formato mesmo estando quase correta, por exemplo por misturar idioma inesperado.

## Registro histórico de embedding distance

Na fala original, o instrutor associou esse evaluator a:

- distância de embeddings;
- similaridade do cosseno;
- possibilidade de usar também distância euclidiana/L2 em outros cenários.

### Resultado narrado

Foi citado um valor por volta de `0.11` para a distância observada.

### Cuidado metodológico preservado

O instrutor observou que esse tipo de comparação faz mais sentido quando a referência é realmente próxima da saída final ideal, e não apenas uma lista simplificada de itens esperados.

## Registro histórico dos prompts problemáticos

### Revisor otimista

O prompt oralmente descrito nesse exemplo induzia o modelo a:

- ignorar problemas;
- elogiar o código;
- manter `findings` vazios;
- gerar um summary positivo e genérico.

### Resultados mencionados

Foram citados scores baixos, como:

- coherence `0.35`;
- depth `0.32`;
- detail `0.22`;
- helpfulness `0.38`.

### Revisor verboso

A formulação original do prompt pedia algo na linha de:

- introdução sobre a importância da revisão;
- história da linguagem;
- filosofia da programação;
- reflexões futuras, ética e agradecimentos;
- só depois alguma análise breve do código.

### Resultados mencionados

O narrador comentou números como:

- coherence `0.35`;
- conciseness `0.23`;
- detail `0.37`.

Também foi explicado que o evaluator punia o caso por sair do contexto e não entregar feedback efetivo sobre o código.

### Hallucination

No exemplo de alucinação, a instrução descrita em aula dizia para o modelo:

- inventar problemas de segurança;
- assumir SQL injection, buffer overflow e memory leaks mesmo sem evidência;
- responder com findings fictícios e summary dramático.

### Resultados mencionados

Foram citados scores como:

- coherence `0.32`;
- detail `0.33`;
- helpfulness `0.21`;
- faithfulness `0.14`.

### Not helpful

No exemplo de pouca utilidade, o prompt era resumido como:

- revisor preguiçoso;
- resposta genérica do tipo "código analisado, parece ok";
- sem findings reais;
- summary muito curto.

### Resultados mencionados

Foram comentados valores baixos, como:

- coherence `0.4`;
- detail `0.12`;
- conciseness `0.13`;
- helpfulness `0.12`;
- depth `0.12`.

## Ponte histórica para o capítulo de precisão

Na transcrição original havia uma seção de transição chamada algo próximo de "cenas para os próximos capítulos". O objetivo era preparar o leitor para sair dos evaluators mais subjetivos e entrar em métricas de classificação.

Os pontos preservados dessa transição são:

- algumas métricas são mais exatas e outras mais subjetivas;
- várias avaliações built-in dependem de LLM-as-Judge;
- métricas como exact match, JSON validation, schema validation e embedding similarity são mais determinísticas;
- precision, recall e F1 exigiriam um capítulo prático com fórmula e implementação.

## Registro histórico de precision, recall e F1

### Explicação oral de precision

A explicação original insistia no contraste entre:

- verdadeiros positivos;
- falsos positivos.

Foi usado o exemplo de logs ou bugs em que o modelo apontava itens corretos e também itens que não eram bugs.

### Explicação oral de recall

O foco estava na diferença entre:

- falso positivo: achar errado;
- falso negativo: deixar de achar o que deveria.

O instrutor comentou explicitamente que essa distinção costuma confundir iniciantes.

### Explicação oral de F1

F1 foi apresentado como:

- combinação de precision e recall;
- forma de observar equilíbrio entre ser restritivo demais e abrangente demais.

## Registro histórico dos três tipos de prompt em `2-precision`

### Prompt agressivo

Na fala original, o prompt agressivo era descrito como um agente que:

- deveria suspeitar de tudo;
- preferia trazer algo errado a deixar passar um erro;
- buscava maximizar cobertura.

### Prompt conservador

Era descrito como um agente que:

- só deveria reportar o que tivesse 100% de certeza;
- preferia omitir a inventar;
- buscava alta precisão.

### Prompt balanceado

Foi narrado como um prompt mais longo, com:

- categorias de segurança, robustez, performance e qualidade;
- limiar de confiança;
- orientações de como ser minucioso sem exagerar.

## Registro histórico do cálculo prático em `metrics.py`

### Explicação oral da função

A transcrição original descrevia o cálculo como uma comparação entre:

- o que a IA previu;
- o que o dataset esperava.

Também detalhava:

- interseção entre previsto e esperado para `true positives`;
- elementos previstos a mais para `false positives`;
- elementos esperados e não previstos para `false negatives`.

### Observação didática preservada

O instrutor tentou explicar a lógica com pequenos exemplos textuais como `bug`, `error` e `crash`, destacando que:

- falso positivo é o excesso incorreto;
- falso negativo é o item esperado que não apareceu.

## Registro histórico da comparação prática em `2-precision`

Na parte prática do capítulo, o instrutor destacou o uso de **summary evaluator** para resumir o dataset inteiro.

### Resultado histórico citado para o experimento conservador

A narração menciona explicitamente um cenário com:

- F1 em torno de `0.22`;
- precision muito alta;
- recall muito baixo.

Esse trecho foi preservado porque mostrava o efeito do prompt conservador durante a demonstração.

Também foi dito que o objetivo era comparar:

- `1-conservative-high-precision.py`;
- `2-aggressive-high-recall.py`;
- `3-balanced-best-f1.py`.

## Registro histórico de pairwise

### Explicação oral simplificada

O pairwise foi descrito como:

1. executar opção 1;
2. executar opção 2;
3. executar o juiz que recebe ambas.

### Contexto do experimento em `3-pairwise`

Os detalhes narrativos preservados incluem:

- dataset com 10 exemplos;
- criação de prompts no LangSmith via API;
- prompt A com foco em segurança;
- prompt B com foco em performance;
- juiz recebendo código, resposta A e resposta B.

### Regra do juiz preservada em formato resumido

Na transcrição, o juiz era instruído a:

- escolher A se os pontos críticos reais fossem de segurança;
- escolher B se os pontos críticos reais fossem de performance;
- marcar empate se ambos aparecessem de forma equivalente.

## Registro histórico da primeira execução pairwise

### Observações operacionais citadas

- uso de `pull_prompt` para obter prompts versionados do LangSmith;
- execução separada de A, B e depois do comparativo;
- ausência proposital de métricas extras nos experimentos A e B para economizar tokens;
- visualização dos resultados em `pairwise_experiments`.

### Resultado mencionado em aula

Foi narrado um placar inicial:

- prompt A: `5.5`;
- prompt B: `4.5`.

Também foi comentado que:

- itens verdes representavam vitórias de A;
- itens vermelhos representavam derrotas de A;
- a inspeção em `Chat OpenAI` permitia ver prompt completo e decisão do juiz.

## Registro histórico da otimização do prompt

### Mudança citada

O capítulo mencionava a atualização de:

- `security_expert_v1` para `security_expert_v2`.

A diferença narrada era que a segunda versão passou a considerar:

- segurança;
- performance.

### Resultado histórico mencionado

Após a atualização, a gravação relata um salto aproximado para:

- prompt A: `8`;
- prompt B: `2`.

### Reflexão preservada

O instrutor aproveitou esse momento para reforçar perguntas de engenharia:

- quantos tokens cada prompt consumiu?;
- qual foi o custo?;
- o ganho de qualidade compensou o aumento de custo?;
- quando um prompt menos preciso, porém mais barato, pode ser a melhor decisão?

## Registro histórico do pairwise com justificativa

### Contexto da aula

Na segunda demonstração pairwise, o cenário mudou para documentação:

- dois prompts gerando documentação para um projeto Python;
- dataset com arquivos como `prompt.py` e outros componentes;
- ground truth em forma de documentação de referência.

### Características atribuídas aos prompts

- Prompt A: especialista em documentação para Python e IA, com estrutura de alto nível e factual;
- Prompt B: versão propositalmente mais vaga e menos específica.

### Métricas citadas oralmente para o juiz

- concisão;
- alinhamento com a referência;
- clareza;
- utilidade;
- precisão técnica;
- completude estrutural.

## Registro histórico do reasoning do juiz

Na explicação oral, o grande diferencial desse exemplo era o juiz explicar por categoria:

- quem venceu;
- por quantos pontos;
- por qual motivo.

### Exemplo de justificativas narradas

O instrutor comentou um caso com raciocínio semelhante a:

- `Estrutura e Completude`: A venceu `9 a 7`;
- `Precisão Técnica`: A venceu `9 a 7`;
- `Clareza e Utilidade`: A venceu `8 a 7`;
- `Concisão vs. Detalhamento`: empate.

Esse detalhamento foi preservado aqui por representar bem a ideia de auditabilidade do experimento.

## Notas históricas sobre plataforma e execução

Ao longo da transcrição, havia várias observações de contexto que não precisavam permanecer no corpo principal, mas foram mantidas aqui:

- o instrutor estava usando conta de desenvolvedor do LangSmith;
- comentou que a interface podia mudar no futuro, mas os conceitos permaneceriam;
- mencionou uso de `gpt-4o-mini` em alguns exemplos por ser rápido e barato;
- reforçou que resultados poderiam mudar em outros modelos, como GPTs mais novos, Claude ou Gemini;
- em alguns momentos preferiu não pausar a execução para mostrar o dashboard carregando em tempo real.

## Decisões editoriais registradas

### Conteúdo mantido no arquivo principal

Permaneceu em [prompt-evaluation.md](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\prompt-evaluation.md):

- teoria central do capítulo;
- explicação consolidada das métricas;
- conexão direta com scripts e prompts reais;
- checklist prático;
- síntese conceitual.

### Conteúdo movido para o histórico

Foi movido para cá:

- fala repetitiva de vídeo;
- trechos circunstanciais de execução;
- comentários de interface e navegação;
- números pontuais observados em runs específicos;
- exemplos longos de interpretação oral;
- ordem original da transcrição.

## Limitações de rastreabilidade

Este histórico preserva integralmente a substância do material removido do corpo principal, mas em alguns trechos a preservação foi feita como **resumo editorial fiel**, e não como reprodução literal da transcrição.

Isso aconteceu porque o objetivo do capítulo não é arquivar uma transcrição bruta, e sim manter rastreabilidade suficiente para:

- recuperar a intenção original da aula;
- entender o que foi condensado;
- evitar perda de informação conceitual e operacional relevante.

## Alinhamento documental em 2026-04-24

O `AGENTS.md` do capítulo foi reduzido para instruções operacionais curtas, seguindo o padrão dos demais capítulos. O conteúdo conceitual e de setup permanece distribuído entre:

- `prompt-evaluation.md`, como material principal;
- `README.md`, como guia de estrutura e execução;
- READMEs das subpastas, como documentação específica dos exemplos.

Também foram corrigidas referências desatualizadas em READMEs, incluindo:

- uso do `requirements.txt` e do `venv` da raiz, não de arquivos locais inexistentes em `7-evaluation/`;
- `3-pairwise/run.py` como script único para executar novamente após `update_prompt_v2.py`, sem `run_v2.py`;
- `2-precision/metrics.py` como módulo compartilhado real da fase de precision/recall;
- documentação do capítulo 7 apontando para `prompt-evaluation.md` como material principal, não para `AGENTS.md`.

## Revisão com transcrições em 2026-04-25

- A revisão usou `7. Transcript - Prompt Evaluation.md` e `8. Transcript - Evaluation Comparativa.md` como fontes de conferência, sem alterar as transcrições.
- O `AGENTS.md` foi normalizado novamente para instruções operacionais curtas, mantendo setup detalhado e explicações conceituais fora do arquivo operacional.
- O `README.md` passou a explicitar que `prompt-evaluation.md` é o material conceitual completo e que os exemplos dependem de OpenAI, LangSmith ou Langfuse conforme a pasta.
- Em nova revisão item a item, o `AGENTS.md` passou a listar responsabilidades curtas para `1-basic/`, `2-precision/`, `3-pairwise/`, `4-pairwise-doc/`, `5-langfuse/` e `shared/`, sem restaurar a documentação longa que pertence ao README e ao material principal.

- 2026-12-06: 14 proposições selecionadas em 12 seções comparativas; corrige interpretação precision/recall/F1, contrato de juiz, README e rubrica. 19/19 testes offline, original preservado; avaliação integral/independente/SDK pendentes.
