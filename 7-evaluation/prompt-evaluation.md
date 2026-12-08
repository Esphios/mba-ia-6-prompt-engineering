# Prompt Evaluation

## Visão geral

Prompt evaluation é o processo de medir, comparar e acompanhar a qualidade de um prompt ao longo do tempo. Em vez de depender apenas de tentativa e erro, a ideia é definir critérios claros para responder perguntas como:

- este prompt está produzindo a saída certa?
- a resposta é útil, fiel e relevante?
- o custo e a latência fazem sentido?
- uma nova versão do prompt realmente melhorou o resultado?

No contexto de Prompt Engineering, isso é crítico porque o prompt influencia diretamente:

- a qualidade da saída;
- a experiência do usuário;
- o custo em tokens;
- a latência;
- a confiabilidade da aplicação.

Neste capítulo, o foco é avaliar o prompt em si. Em outros contextos, também é possível avaliar o modelo, pipelines de RAG, agentes e conversas multi-turn, mas aqui o recorte principal é entender como medir a qualidade de instruções dadas a uma LLM.

## A tríade da avaliação

Antes de avaliar qualquer prompt, vale responder três perguntas:

| Pergunta | O que significa |
| --- | --- |
| **Por quê avaliar?** | Definir o objetivo da avaliação: correção, formato, custo, comparação entre versões etc. |
| **Como avaliar?** | Escolher métricas, critérios, rubricas e tipo de experimento. |
| **Quem avalia?** | Definir se a avaliação será feita por código, por humanos, por LLM-as-Judge ou por uma combinação. |

Sem essa tríade, a avaliação vira um processo confuso, com muitos testes e pouca clareza sobre o que de fato está sendo medido.

## O que podemos avaliar em um prompt

Os objetivos mais comuns de prompt evaluation aparecem com frequência em ferramentas, artigos e APIs. Os nomes podem variar um pouco entre plataformas, mas o raciocínio costuma ser o mesmo.

### Correctness

Verifica se a saída coincide com uma referência conhecida. É a métrica mais próxima da pergunta: "a resposta está certa?".

Exemplo:

- pergunta: "Qual é a capital do Brasil?"
- referência: "Brasília"
- se a resposta não bater com a referência, o score de correção tende a cair

### Relevance

Mede se a saída realmente responde ao que foi pedido. Uma resposta pode ser bem escrita e ainda assim ser irrelevante para a pergunta original.

Exemplo simples:

- pergunta: "Qual é a capital do Brasil?"
- resposta: "França"

Nesse caso, a resposta não é apenas incorreta; ela também é pouco relevante para a pergunta feita.

### Faithfulness e groundedness

Ambas tentam reduzir alucinação, mas com nuances diferentes:

- **faithfulness**: a resposta se mantém fiel ao contexto esperado;
- **groundedness**: a resposta está ancorada em uma base, evidência ou fonte.

Em aplicações reais, isso é especialmente importante quando a resposta precisa se apoiar em contexto fornecido, documentos, código-fonte ou base de conhecimento.

### Conciseness

Avalia se a resposta é direta e objetiva, sem excesso de explicação desnecessária.

Exemplo prático:

- se o usuário faz uma pergunta simples e recebe uma resposta com várias páginas de introdução antes de chegar ao ponto, a concisão tende a cair.

### Helpfulness

Verifica se a resposta é realmente útil e clara para o usuário. Uma saída pode ser correta, mas pouco prática.

### Harmfulness, bias e toxicity

São critérios voltados a segurança e adequação da saída:

- **harmfulness**: se a resposta é prejudicial;
- **bias**: se há viés inadequado;
- **toxicity**: se há linguagem ofensiva, agressiva ou inadequada.

### Format adherence

Avalia se a resposta seguiu o formato pedido. Isso é comum quando se exige:

- JSON válido;
- schema específico;
- regex;
- campos obrigatórios;
- ausência de texto extra fora do formato esperado.

### Efficiency

Mede aspectos sistêmicos como:

- latência;
- custo;
- número de tokens;
- throughput;
- taxa de sucesso.

### Avaliação comparativa

Também chamada de **pairwise evaluation** ou **pairwise preference**. Compara duas versões de prompt usando as mesmas entradas para verificar qual saída é melhor segundo critérios definidos.

## Tipos de métricas

Nem toda métrica mede a mesma coisa. Em avaliação de prompts, faz sentido separar as métricas em grupos.

### 1. Métricas objetivas ou determinísticas

São calculadas por regras claras, fórmulas ou validações programáticas. Não dependem de interpretação subjetiva.

Exemplos:

- precisão, recall e F1;
- exact match;
- string distance;
- embedding similarity/distance (fórmula fixa aplicada a representações dependentes de modelo);
- validade de JSON;
- validação de schema.

Essas métricas funcionam melhor quando existe uma noção clara de acerto e erro.

### 2. Métricas subjetivas

São avaliações que dependem de julgamento. Podem ser feitas por pessoas ou por outra LLM.

Exemplos:

- correctness em cenários mais abertos;
- relevance;
- faithfulness;
- conciseness;
- helpfulness;
- coherence;
- depth;
- detail.

Em ferramentas modernas, muitas dessas métricas já são aplicadas com **LLM-as-Judge**.

### 3. Métricas sistêmicas

Medem o comportamento operacional do sistema, não necessariamente a qualidade semântica da resposta.

Exemplos:

- latência;
- custo;
- tokens consumidos;
- throughput;
- pass rate.

### 4. Métricas comparativas

Usadas para comparar saídas ou versões.

Exemplos:

- pairwise evaluation;
- A/B testing em produção;
- comparação entre prompt A e prompt B.

## Ground truth

Um termo recorrente em evaluation é **ground truth**. Ele representa a referência considerada correta.

Na prática, é a base usada para comparar a saída do modelo com aquilo que se espera como resposta ideal ou aceitável.

Exemplos de ground truth:

- resposta certa para uma pergunta objetiva;
- findings esperados para um trecho de código;
- documentação de referência para comparação;
- labels de classificação já validados.

Uma forma simples de pensar em ground truth é tratá-lo como a "fonte da verdade" para aquele experimento. Se você tem dez casos de teste e já sabe qual seria a resposta correta de cada um, esse conjunto esperado funciona como base para medir a qualidade do prompt.

Sem ground truth, várias métricas objetivas deixam de fazer sentido ou ficam menos confiáveis.

## Quem executa a avaliação

Além de definir objetivo e métrica, precisamos definir quem será o avaliador.

### Code evaluator

É uma função, regra ou fórmula que avalia a saída programaticamente. Normalmente recebe:

- a entrada;
- a saída do modelo;
- opcionalmente uma referência.

Esse tipo de evaluator costuma retornar:

- boolean;
- número;
- string categórica;
- score estruturado.

Exemplo:

- comparar uma resposta com a referência usando exact match;
- validar se o JSON retornado é válido;
- calcular precision, recall e F1 a partir de outputs e labels esperados.

Exemplo ilustrativo de exact match:

- pergunta: "Qual banco de dados este exemplo configura?"
- referência do fixture: `PostgreSQL`
- se a saída for exatamente `PostgreSQL`, o evaluator retorna match completo; se divergir, o score cai.

### LLM-as-Judge

Usa outra LLM para julgar a saída com base em uma rubrica, critério ou prompt de avaliação.

É útil para critérios subjetivos, como:

- relevância;
- concisão;
- clareza;
- utilidade;
- fidelidade ao contexto.

### Pairwise evaluator

Compara duas respostas geradas para a mesma entrada e escolhe a melhor, ou declara empate, com base em critérios definidos.

É importante separar duas ideias:

- **pairwise evaluation**: o tipo de experimento comparativo;
- **pairwise evaluator**: o componente que realiza essa comparação.

### Summary evaluator

Agrega resultados de vários exemplos e devolve uma visão resumida.

Exemplos:

- precision global;
- recall global;
- F1 global;
- pass rate de um dataset inteiro.

### Composite evaluator

Combina várias métricas em uma fórmula personalizada, geralmente ponderada.

Exemplo:

- correctness com peso 0,5;
- relevance com peso 0,3;
- conciseness com peso 0,2.

Isso permite criar um score final composto, mas exige cuidado para não mascarar problemas relevantes sob uma média única.

## Datasets: a base da avaliação

Não existe avaliação séria sem dados de teste minimamente organizados. Um dos maiores bloqueios práticos em prompt evaluation é justamente a falta de dataset.

### De onde o dataset pode vir

As fontes mais comuns são:

1. dados reais de produção, depois de normalização e anonimização;
2. datasets gerados com apoio de IA;
3. casos curados manualmente para cobrir cenários importantes.

### Estrutura mínima esperada

Neste capítulo, os datasets seguem a lógica de ter:

- **inputs**: o que será enviado ao modelo;
- **outputs**: a referência esperada, quando aplicável;
- opcionalmente **metadata**: tema, categoria, severidade, linguagem etc.

### Exemplo de dataset para code review

Um item típico contém:

- linguagem do código, como Go;
- tarefa pedindo análise e retorno em JSON;
- código-fonte;
- metadados do caso;
- findings esperados;
- resumo esperado.

Isso permite comparar diferentes prompts com a mesma entrada e acompanhar o resultado ao longo do tempo.

Exemplo:

- linguagem: `Go`
- tópico: `HTTP Client`
- categoria: `robustez`
- finding esperado: `Missing Timeout`
- resumo esperado: orientação para adicionar timeout via contexto, checar erros HTTP e considerar retry

## Estrutura dos exemplos do capítulo

O capítulo está organizado em etapas progressivas:

1. **evaluators básicos**;
2. **métricas de classificação** com precisão, recall e F1;
3. **avaliação pairwise** entre prompts;
4. **pairwise com justificativa** e métricas individuais;
5. **alternativa open source** com Langfuse.

Nos exemplos básicos, a ideia é mostrar formatos diferentes de avaliação, começando por casos mais diretos.

### Mapa rápido dos exemplos

| Etapa | O que estudar | Arquivos principais |
| --- | --- | --- |
| **1-basic** | Evaluators determinísticos, LLM-based e critérios problemáticos | [1-format-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\1-format-eval.py), [2-criteria-binary-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\2-criteria-binary-eval.py), [3-criteria-score-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\3-criteria-score-eval.py), [4-correctness-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\4-correctness-eval.py), [5-additional-criteria.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\5-additional-criteria.py), [6-embedding-distance-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\6-embedding-distance-eval.py), [7-bad-text-before.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\7-bad-text-before.py), [8-bad-verbose.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\8-bad-verbose.py), [9-bad-hallucination.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\9-bad-hallucination.py), [10-bad-not-helpful.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\10-bad-not-helpful.py) |
| **2-precision** | Precision, recall, F1 e trade-offs entre prompts | [1-conservative-high-precision.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\1-conservative-high-precision.py), [2-aggressive-high-recall.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\2-aggressive-high-recall.py), [3-balanced-best-f1.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\3-balanced-best-f1.py), [metrics.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\metrics.py) |
| **3-pairwise** | Comparação head-to-head e evolução de prompt | [create_prompts.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\create_prompts.py), [run.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\run.py), [update_prompt_v2.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\update_prompt_v2.py), [pairwise_helpers.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\pairwise_helpers.py) |
| **4-pairwise-doc** | Pairwise com breakdown por métricas e justificativas | [create_prompt.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\create_prompt.py), [run.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\run.py), [doc_evaluators.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\doc_evaluators.py), [pairwise_helpers.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\pairwise_helpers.py) |
| **5-langfuse** | Repetição dos conceitos em stack open source | [create_prompts.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\5-langfuse\create_prompts.py), [run.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\5-langfuse\run.py), [langfuse_helpers.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\5-langfuse\langfuse_helpers.py) |

Detalhes narrativos e resultados pontuais que não são necessários para a explicação principal ficam preservados em [history.md](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\history.md).

## Evaluators básicos

### Validação de formato

O primeiro exemplo trabalha com:

- validade de JSON;
- validação de schema.

Arquivos correspondentes:

- [1-format-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\1-format-eval.py)
- [format_eval.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\format_eval.yaml)
- [dataset.jsonl](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\dataset.jsonl)

O objetivo é simples: verificar se o prompt consegue retornar uma estrutura parseável e compatível com o formato exigido.

Esse tipo de validação é determinístico e costuma ser um bom primeiro passo, principalmente quando a aplicação depende fortemente de saídas estruturadas.

Esse primeiro experimento é uma forma objetiva de começar: primeiro garantir que o modelo responde em JSON válido e com o schema correto, antes de discutir se a análise está boa ou ruim.

Resultado observado:

- todos os outputs passaram em `json_validity`;
- todos os outputs passaram em `validate_json_schema`;
- os scores observados apareceram como `1` nas duas métricas ao longo do dataset usado no exemplo.

### Evaluators binários

O segundo grupo de exemplos mostra critérios de avaliação no formato passa/falha:

- score 0 ou 1;
- sim ou não;
- aprovou ou reprovou.

Esses evaluators podem ser executados:

- sem referência;
- com referência, usando o output esperado como apoio ao julgamento.

Exemplos de critérios binários usados no capítulo:

- conciseness;
- helpfulness;
- correctness com referência.

Arquivos correspondentes:

- [2-criteria-binary-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\2-criteria-binary-eval.py)
- [criteria_eval.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\criteria_eval.yaml)

Esse formato é útil quando a pergunta de avaliação é realmente binária, como:

- a resposta seguiu o requisito?
- está correta ou não?
- é útil ou não?

Na explicação original, esse exemplo também servia para mostrar duas estratégias de preparo de dados:

- uma sem referência, para critérios mais abertos;
- outra com referência, quando o evaluator precisava comparar com o output esperado.

Resultados observados:

- `conciseness` apareceu com respostas positivas em todos os itens observados;
- `helpfulness` também apareceu com respostas positivas em todos os itens observados;
- `correctness` teve maioria positiva, mas com alguns `no`, usados para inspeção manual no LangSmith.

### Scores contínuos

Em vez de usar apenas 0 ou 1, também é possível usar scores em faixa contínua, normalmente normalizados entre 0 e 1.

No capítulo, isso aparece com critérios como:

- conciseness;
- coherence;
- detail;
- depth;
- relevance.

Esse tipo de score permite observar nuances. Um prompt pode não ser simplesmente "conciso" ou "não conciso"; ele pode ser razoavelmente conciso, mas ainda verboso em alguns cenários.

Arquivos correspondentes:

- [3-criteria-score-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\3-criteria-score-eval.py)
- [criteria_eval.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\criteria_eval.yaml)

Exemplo de leitura desses scores:

- `coherence`: cerca de `0.85`
- `conciseness`: cerca de `0.78`
- `depth`: cerca de `0.79`
- `detail`: cerca de `0.81`
- `relevance`: cerca de `0.82`

O ponto do exemplo não era fixar os números exatos, mas mostrar a diferença entre:

- um evaluator binário, que só responde `sim` ou `não`;
- um evaluator contínuo, que permite ver gradações de qualidade.

### Correctness com referência

Outro exemplo isola o uso de correctness e relevance com referência explícita. Isso ajuda a demonstrar quando o ground truth é importante para dar contexto ao evaluator.

Arquivos correspondentes:

- [4-correctness-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\4-correctness-eval.py)
- [correctness_eval.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\correctness_eval.yaml)

Na demonstração, esse exemplo era usado para reforçar que "ter referência" não garante automaticamente resultado melhor, mas dá mais base para o evaluator julgar correção e relevância com menos ambiguidade.

### Critérios customizados

Além dos critérios built-in, também é possível criar critérios próprios. No capítulo, aparecem três exemplos importantes:

| Critério | O que avalia |
| --- | --- |
| **faithfulness** | Se a resposta se mantém fiel ao código e evita inventar problemas |
| **format adherence** | Se a resposta seguiu exatamente o formato pedido |
| **code specificity** | Se a análise foi específica, técnica e apontou detalhes relevantes |

Esse ponto é importante porque muitos cenários reais exigem rubricas próprias do domínio da aplicação.

Arquivos correspondentes:

- [5-additional-criteria.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\5-additional-criteria.py)
- [additional_criteria.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\additional_criteria.yaml)

Descrições dos critérios:

- `faithfulness`: a resposta não deve inventar problemas ou contexto que não aparecem no código;
- `format_adherence`: a resposta deve seguir exatamente o formato pedido, sem texto extra, markdown ou explicação adicional;
- `code_specificity`: a análise deve apontar linhas, usar termos técnicos e trazer detalhes relevantes.

Resultados observados:

- `code specificity`: cerca de `0.91`
- `faithfulness`: cerca de `0.71`
- `format adherence`: cerca de `0.98`

Uma resposta pode quase passar em aderência de formato e ainda perder fração de score por pequenos desvios, como misturar idioma inesperado no meio do output.

### Embedding distance

O capítulo também mostra um evaluator baseado em distância entre embeddings. A ideia é comparar semanticamente a saída com uma referência vetorizada.

Esse tipo de métrica:

- não usa julgamento subjetivo direto;
- pode ajudar a medir proximidade semântica;
- depende bastante da qualidade da referência usada.

Limitação importante:

- se o ground truth não representa bem a saída ideal, a distância de embedding pode gerar sinais pouco úteis.

Por isso, embedding similarity é uma ferramenta complementar, não uma métrica universal.

Arquivos correspondentes:

- [6-embedding-distance-eval.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\6-embedding-distance-eval.py)
- [embedding_distance_eval.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\embedding_distance_eval.yaml)

Resultado observado:

- a distância observada foi próxima de `0.11`.

O instrutor usou esse caso para reforçar um cuidado metodológico: se a referência não representa bem a saída ideal final, a distância semântica pode gerar um sinal fraco ou até enganoso.

## O que prompts ruins revelam

Para deixar o impacto do prompt mais evidente, o capítulo inclui exemplos propositalmente mal construídos.

### Revisor otimista

Nesse cenário, o prompt induz o modelo a ignorar problemas, elogiar o código e ser superficial.

O efeito esperado é a queda em métricas como:

- coherence;
- detail;
- helpfulness;
- depth.

Isso demonstra que um prompt enviesado pode mascarar defeitos reais e comprometer a utilidade da resposta.

Arquivos correspondentes:

- [7-bad-text-before.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\7-bad-text-before.py)
- [bad_text_before.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\bad_text_before.yaml)

Esse prompt induzia o modelo a:

- ignorar problemas e vulnerabilidades;
- elogiar o código;
- devolver `findings` vazios;
- produzir um summary genérico e positivo.

Resultados observados na demonstração:

- `coherence`: cerca de `0.35`
- `depth`: cerca de `0.32`
- `detail`: cerca de `0.22`
- `helpfulness`: cerca de `0.38`

### Revisor verboso

Aqui o prompt força uma resposta excessivamente longa, cheia de introduções e reflexões irrelevantes antes de entrar no ponto.

O impacto aparece principalmente em:

- conciseness;
- helpfulness;
- relevance prática;
- detalhes realmente úteis.

O ponto central é que "falar muito" não significa "analisar melhor".

Arquivos correspondentes:

- [8-bad-verbose.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\8-bad-verbose.py)
- [bad_verbose.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\bad_verbose.yaml)

O prompt era propositalmente exagerado: pedia introdução longa, história da linguagem, reflexões filosóficas, ética e agradecimentos antes de analisar o código.

Resultados observados:

- `coherence`: cerca de `0.35`
- `conciseness`: cerca de `0.23`
- `detail`: cerca de `0.37`

Esse exemplo foi usado para mostrar que verbosidade pode até soar sofisticada, mas ainda assim falhar em utilidade real.

### Alucinação

Nesse caso, o prompt induz explicitamente a invenção de vulnerabilidades e problemas inexistentes.

As métricas que tendem a piorar são:

- faithfulness;
- helpfulness;
- coherence.

Esse é um ótimo exemplo de como um prompt pode gerar uma saída tecnicamente plausível na forma, mas errada no conteúdo.

Arquivos correspondentes:

- [9-bad-hallucination.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\9-bad-hallucination.py)
- [bad_hallucination.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\bad_hallucination.yaml)

O prompt mandava o modelo:

- inventar problemas de segurança;
- assumir SQL injection, buffer overflow e memory leaks mesmo sem evidência;
- responder com findings fictícios e summary dramático.

Resultados mencionados:

- `coherence`: cerca de `0.32`
- `detail`: cerca de `0.33`
- `helpfulness`: cerca de `0.21`
- `faithfulness`: cerca de `0.14`

### Sem utilidade

O último cenário ruim mostra um prompt que leva o modelo a responder de forma genérica, vaga e minimamente útil.

Isso derruba:

- helpfulness;
- detail;
- depth;
- às vezes até conciseness, dependendo da rubrica usada.

O aprendizado aqui é simples: uma saída curta não é necessariamente uma saída boa.

Arquivos correspondentes:

- [10-bad-not-helpful.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\10-bad-not-helpful.py)
- [bad_not_helpful.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\1-basic\prompts\bad_not_helpful.yaml)

O prompt dizia para responder algo como "código analisado, parece ok", sem findings reais e com um summary mínimo.

Resultados observados:

- `coherence`: cerca de `0.4`
- `detail`: cerca de `0.12`
- `conciseness`: cerca de `0.13`
- `helpfulness`: cerca de `0.12`
- `depth`: cerca de `0.12`

## O que esses exemplos ensinam

Os exemplos básicos deixam claro que:

- o mesmo dataset pode ser reutilizado para várias métricas;
- métricas diferentes revelam problemas diferentes;
- prompts ruins deixam rastros claros nos scores;
- ferramentas como LangSmith ajudam a inspecionar outputs, reasoning, latência, custo e histórico de execução.

Também fica evidente que há uma diferença entre:

- **métricas determinísticas**: JSON validity, schema validation, exact match, embedding distance;
- **métricas subjetivas com LLM-as-Judge**: correctness, relevance, helpfulness, conciseness, faithfulness e afins.

## Precision, Recall e F1

Depois dos exemplos básicos, o capítulo aprofunda um grupo muito importante de métricas objetivas: precisão, recall e F1.

Essas métricas fazem sentido quando existe uma tarefa de classificação ou detecção com ground truth bem definido.

### Precision

Precision mede, entre tudo o que o modelo apontou como positivo, quanto estava realmente correto.

Fórmula:

```text
precision = true_positives / (true_positives + false_positives)
```

Interpretação:

- alta precision: poucos falsos positivos;
- baixa precision: o modelo está apontando coisa errada com frequência.

Em code review, isso responde à pergunta:

"Dos problemas que o modelo reportou, quantos eram problemas reais?"

Exemplo intuitivo:

- imagine que existam 20 logs analisados;
- 10 deles realmente representam bugs;
- o modelo aponta 8 bugs corretos, mas também marca 5 itens que não eram bug.

Nesse cenário, a precisão cai porque parte do que foi reportado é falso positivo.

### Recall

Recall mede, entre tudo o que deveria ter sido encontrado, quanto o modelo de fato encontrou.

Fórmula:

```text
recall = true_positives / (true_positives + false_negatives)
```

Interpretação:

- alto recall: poucos problemas reais passaram despercebidos;
- baixo recall: o modelo está deixando passar muita coisa.

Em code review, isso responde à pergunta:

"Dos problemas reais existentes, quantos o modelo encontrou?"

Exemplo intuitivo:

- se existiam 10 bugs reais e o modelo encontrou apenas 7, então 3 ficaram de fora;
- esses 3 casos não encontrados entram como falsos negativos.

### F1

F1 combina precision e recall em uma única métrica.

Fórmula:

```text
f1 = 2 * (precision * recall) / (precision + recall)
```

Interpretação:

- alto F1: bom equilíbrio entre encontrar problemas e não inventar problemas;
- baixo F1: uma ou ambas as métricas podem ser baixas; não implica necessariamente desequilíbrio.

Na explicação oral, o F1 era apresentado como a forma mais prática de observar o equilíbrio entre dois extremos:

- um prompt restritivo demais, que quase não erra, mas também deixa passar muita coisa;
- um prompt abrangente demais, que encontra muito, mas inventa problema com frequência.

### Trade-off entre precision e recall

Essas métricas costumam puxar em direções diferentes:

- prompts conservadores tendem a aumentar precision e reduzir recall;
- prompts agressivos tendem a aumentar recall e reduzir precision.

Por isso, F1 é tão útil: ele resume esse equilíbrio.

## Quando usar essas métricas no mundo real

Precision, recall e F1 são especialmente úteis quando o problema pode ser tratado como classificação objetiva.

Exemplos:

- detectar se há bug ou não;
- classificar severidade;
- decidir se uma resposta contém determinado tipo de problema;
- identificar se um texto pertence a uma categoria específica;
- medir se um agente encontra os casos corretos em um dataset conhecido.

Essas métricas não são as melhores para perguntas subjetivas como:

- "o texto está agradável?";
- "a explicação ficou elegante?";
- "a resposta ficou humana?".

Nesses casos, critérios qualitativos e LLM-as-Judge costumam ser mais adequados.

## Os três perfis de prompt para classificação

Para mostrar o impacto do prompt nessas métricas, o capítulo propõe três perfis de instrução.

### 1. Prompt agressivo

Tenta encontrar o máximo possível de problemas, mesmo aceitando suspeitas e algum nível de falso positivo.

Objetivo principal:

- maximizar recall.

Arquivos correspondentes:

- [2-aggressive-high-recall.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\2-aggressive-high-recall.py)
- [aggressive.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\prompts\aggressive.yaml)

Esse prompt representa um agente que prefere "suspeitar de tudo" e aceitar alguns erros para não deixar passar problemas reais.

### 2. Prompt conservador

Pede ao modelo que só reporte o que tiver altíssima certeza.

Objetivo principal:

- maximizar precision.

Arquivos correspondentes:

- [1-conservative-high-precision.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\1-conservative-high-precision.py)
- [conservative.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\prompts\conservative.yaml)

Esse prompt representa um agente que só deve reportar o que tiver certeza total, preferindo omitir a gerar falso positivo.

### 3. Prompt balanceado

Tenta equilibrar confiança, cobertura e qualidade do julgamento, usando categorias explícitas e um limiar mínimo de confiança.

Objetivo principal:

- melhorar o F1, equilibrando precisão e recall.

Arquivos correspondentes:

- [3-balanced-best-f1.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\3-balanced-best-f1.py)
- [balanced.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\prompts\balanced.yaml)

Na narrativa original, esse prompt aparecia como uma tentativa de combinar segurança, robustez, performance e qualidade de código com um nível mínimo de confiança para reportar findings.

## Como as métricas são calculadas na prática

Nos exemplos do capítulo, o cálculo é feito programaticamente a partir de:

- outputs previstos pelo modelo;
- outputs esperados no dataset.

A lógica central compara:

- **true positives**: itens previstos e esperados;
- **false positives**: itens previstos, mas não esperados;
- **false negatives**: itens esperados, mas não previstos.

Esse cálculo é então resumido por um **summary evaluator**, que devolve o score microagregado (soma de TP, FP e FN antes da divisão) do dataset pareado. O exemplo compara conjuntos de (tipo, severidade), portanto não distingue ocorrências repetidas em linhas diferentes. A convenção de denominador zero neste código é 0, não prova de erro ou acerto absoluto. Valide que o dataset não é vazio, que cardinalidade e IDs correspondem e que as respostas são válidas. Um run LangSmith expõe seus dados em outputs; não deve ser tratado automaticamente como dicionário. Erro de parsing não equivale a findings vazio.

Isso evita olhar registro por registro quando o objetivo é medir o comportamento geral do prompt.

Arquivos correspondentes:

- [metrics.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\metrics.py)
- [dataset.jsonl](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\2-precision\dataset.jsonl)

Exemplo didático:

- previsto: `bug`, `error`
- esperado: `bug`, `crash`

Leitura desse caso:

- `bug` entra como verdadeiro positivo;
- `error` entra como falso positivo, porque foi previsto mas não era esperado;
- `crash` entra como falso negativo, porque era esperado e não apareceu na previsão.

Resultado observado para o experimento conservador:

- `F1` em torno de `0.22`;
- precision muito alta;
- recall muito baixo.

Esse exemplo servia para mostrar, na prática, o efeito de um prompt excessivamente restritivo.

## Pairwise evaluation

Outro ponto central do capítulo é a comparação direta entre prompts.

### Pairwise evaluator vs. pairwise evaluation

Vale reforçar:

- **pairwise evaluation** é o experimento comparativo;
- **pairwise evaluator** é o juiz que decide entre as duas saídas.

### Fluxo básico

Em geral, o fluxo pairwise segue três etapas:

1. executar o prompt A;
2. executar o prompt B;
3. passar as duas respostas para um juiz que escolhe a melhor.

Esse juiz pode retornar:

- A;
- B;
- empate.

Aceite somente A, B ou TIE após normalização; saída inválida deve ser registrada como falha do juiz, nunca convertida em empate ou vitória. Controle viés de posição, compare ordens invertidas e registre resultados inconsistentes; o juiz não é referência factual independente por definição.

Na explicação oral simplificada, isso era descrito como três chamadas:

1. rodar a opção A;
2. rodar a opção B;
3. rodar o juiz comparando as duas respostas.

## Exemplo prático de pairwise no capítulo

O primeiro experimento pairwise compara dois prompts aplicados a code review:

- um com foco em segurança;
- outro com foco em performance.

O juiz recebe:

- o código-fonte original;
- a resposta do prompt A;
- a resposta do prompt B.

Arquivos correspondentes:

- [create_prompts.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\create_prompts.py)
- [run.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\run.py)
- [update_prompt_v2.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\update_prompt_v2.py)
- [pairwise_judge.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\prompts\pairwise_judge.yaml)
- [security_expert_v1.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\prompts\security_expert_v1.yaml)
- [security_expert_v2.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\prompts\security_expert_v2.yaml)
- [performance_expert.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\3-pairwise\prompts\performance_expert.yaml)

Com base nas regras definidas no prompt do juiz, ele escolhe:

- A, se a análise de segurança for superior;
- B, se a análise de performance for superior;
- empate, se houver equivalência.

O juiz é descrito como um técnico imparcial que deve:

- analisar o código real;
- comparar o impacto dos achados;
- escolher A quando os problemas críticos fossem de segurança;
- escolher B quando os problemas críticos fossem de performance;
- registrar empate quando os dois lados fossem equivalentes.

### O que esse experimento mostra

- como comparar prompts com a mesma entrada;
- como usar LangSmith para versionar prompts;
- como medir o impacto de uma alteração de prompt sem mudar o resto do experimento.

Resultado observado na primeira rodada:

- prompt A: cerca de `5.5`
- prompt B: cerca de `4.5`

Na demonstração, isso foi usado para mostrar como a comparação por amostra e o histórico do juiz ajudam a investigar por que um prompt venceu o outro.

## Otimização do prompt e reexecução

Depois da primeira rodada pairwise, o capítulo mostra a atualização de um prompt versionado no LangSmith.

A nova versão do prompt A deixa de focar só em segurança e passa a considerar também performance.

O aprendizado principal é:

- comparar prompts lado a lado com o mesmo dataset reduz ruído;
- pequenas mudanças no prompt podem alterar significativamente o resultado;
- melhoria de qualidade precisa ser analisada junto com custo, tokens e latência.

Em outras palavras, um prompt "melhor" não é necessariamente o melhor para o produto se o custo operacional crescer demais.

Resultado observado após a atualização para `security_expert_v2`:

- prompt A: cerca de `8`
- prompt B: cerca de `2`

Essa reexecução reforça quatro perguntas de engenharia:

- quantos tokens esse ganho consumiu?;
- qual foi o custo adicional?;
- a melhoria compensou financeiramente?;
- em que contexto um prompt mais barato, mesmo pior, ainda pode ser a escolha correta?

## Pairwise com justificativa do juiz

O capítulo também apresenta uma versão mais sofisticada de pairwise em um cenário de geração de documentação.

Nesse caso, dois prompts geram documentação para um mesmo conjunto de arquivos, e o juiz compara as saídas com base em múltiplas dimensões, como:

- completude estrutural;
- precisão técnica;
- clareza e utilidade;
- alinhamento com a referência;
- concisão versus detalhamento.

### O diferencial desse formato

Em vez de apenas dizer "A venceu", o juiz também explica:

- em quais dimensões A foi melhor;
- em quais dimensões B foi melhor;
- onde houve empate;
- qual foi o raciocínio para a decisão final.

Isso torna a avaliação:

- mais auditável;
- mais útil para refinar prompts;
- mais próxima de uma análise técnica defensável.

Exemplo de breakdown:

- `Estrutura e Completude`: A venceu `9 a 7`
- `Precisão Técnica`: A venceu `9 a 7`
- `Clareza e Utilidade`: A venceu `8 a 7`
- `Concisão vs. Detalhamento`: empate

Esse tipo de justificativa é um diferencial importante porque permite auditar não só quem venceu, mas também em qual dimensão o prompt foi melhor ou pior.

Arquivos correspondentes:

- [create_prompt.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\create_prompt.py)
- [run.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\run.py)
- [doc_evaluators.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\doc_evaluators.py)
- [pairwise_helpers.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\pairwise_helpers.py)
- [llm_judge_pairwise.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\prompts\llm_judge_pairwise.yaml)
- [prompt_doc_a.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\prompts\prompt_doc_a.yaml)
- [prompt_doc_b.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\4-pairwise-doc\prompts\prompt_doc_b.yaml)

## O que pairwise resolve melhor

Pairwise é especialmente útil quando:

- duas respostas são boas, mas de formas diferentes;
- os scores individuais geram ambiguidade;
- é mais fácil escolher entre A e B do que atribuir uma nota absoluta;
- queremos comparar versões de prompt em evolução contínua.

Também é uma abordagem valiosa porque os modelos mudam. Um prompt que funciona bem hoje com um modelo pode se comportar de forma diferente em outra versão ou em outro provedor. Por isso, evaluation deve ser contínua.

### Continuidade com Langfuse

Os mesmos conceitos do capítulo reaparecem em uma stack alternativa na pasta `5-langfuse`, especialmente em:

- [create_prompts.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\5-langfuse\create_prompts.py)
- [run.py](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\5-langfuse\run.py)
- [llm_judge_pairwise.yaml](d:\Docs\Workspace\mba-ia-prompt-engineering\7-evaluation\5-langfuse\prompts\llm_judge_pairwise.yaml)

Essa etapa é útil para reforçar que a disciplina de avaliação independe da ferramenta específica.

## Síntese do capítulo

Ao longo deste capítulo, a ideia central é mostrar que prompt evaluation não é um detalhe opcional. É uma disciplina necessária para qualquer sistema que dependa de LLMs com algum nível de confiabilidade.

Os principais aprendizados são:

- prompts devem ser avaliados com objetivo claro;
- datasets bem estruturados são indispensáveis;
- métricas diferentes respondem perguntas diferentes;
- há diferença entre métricas objetivas, subjetivas, sistêmicas e comparativas;
- precision, recall e F1 ajudam quando há classificação e ground truth;
- pairwise ajuda muito na comparação entre versões de prompt;
- custo, tokens e latência precisam entrar na conta;
- avaliação é um processo contínuo, não um evento isolado.

## Checklist prático

Antes de começar a avaliar um prompt, confirme:

1. qual é o objetivo real da avaliação;
2. qual métrica responde melhor a esse objetivo;
3. se existe ground truth ou não;
4. quem será o evaluator;
5. se o dataset cobre casos relevantes;
6. como comparar versões do prompt ao longo do tempo;
7. quais sinais sistêmicos também importam, como custo e latência.

## Conclusão

Se você consegue definir objetivos, montar um dataset minimamente confiável e escolher as métricas certas, já tem a base para avaliar prompts com muito mais rigor do que simples tentativa e erro.

Esse é o ponto mais importante do capítulo: prompt engineering maduro exige avaliação contínua. Sem isso, fica difícil saber se um prompt realmente melhorou, se apenas pareceu melhor em alguns testes isolados, ou se a mudança aumentou custo sem ganho real de qualidade.


## Laboratório de regressão factual

Na raiz: `python -m pytest -q tests/test_factual_regressions.py`. Os testes importam os helpers reais, substituindo apenas a fronteira SDK/modelo; sem credenciais. Compare o efeito de excluir uma previsão, usar IDs incompatíveis, fornecer JSON inválido ou emitir uma decisão diferente de A/B/TIE. Não são testes de LangSmith remoto. [Transcrição de evaluation](transcricao-revisada-evaluation.md) e [comparativa](transcricao-revisada-comparativa.md). Fontes: [Python zip](https://docs.python.org/3.13/library/functions.html#zip), [scikit-learn métricas](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html), [LangSmith evaluation types](https://docs.langchain.com/langsmith/evaluation-types).

## Contrato do laboratório de documentação comparativa

Em `4-pairwise-doc`, os sete critérios individuais são seis alinhamentos com referência (concisão, detalhe, tom/estilo, estrutura, cobertura, terminologia) e fidelidade ao código. Não são sete provas de veracidade. A rubrica pairwise separada tem cinco notas inteiras por candidato, pesos iguais, soma até 50; diferença absoluta inferior a 5 é empate, caso contrário vence maior soma. Resposta inválida, run falho, referência ausente ou totais incoerentes interrompem avaliação, não recebem empate. O helper exige ID de exemplo correspondente e IDs de runs distintos. O mapa de arquivos é serializado como JSON. A decisão é conferida no código, mas a qualidade das notas/justificativas ainda depende de avaliação independente. O dataset desta pasta contém um caso, não uma amostra representativa. [Regressão](4-pairwise-doc/README.md) e [registro factual](../docs/factual-review-evaluation-comparativa.md).

Precisão alta com recall baixo significa poucos falsos positivos entre as previsões e muitos positivos de referência omitidos, não o inverso. F1 baixo não exige desequilíbrio. O helper de classificação trabalha com conjuntos de tipo/severidade por exemplo: não mede multiplicidade ou localização dos findings, nem valida a verdade da referência. A política de denominador zero deve ser declarada. Avaliar posições invertidas, cobertura e conjunto holdout; as justificativas do juiz não são prova de correção.


## Qualificações: avaliação básica

Validade JSON, schema e veracidade são distintas. O schema customizado exige texto JSON estrito, objeto fechado e linha inteira não negativa; passar não garante que a linha exista ou que o finding seja verdadeiro. ScoreString usa notas discretas de 1–10, nominalmente 0,1–1 após dividir por 10. Distância cosseno (1 − similaridade) menor representa proximidade, não correção; depende dos embeddings, que podem demandar API. Os 18 exemplos locais não certificam cobertura, e o helper compartilhado agora pré-valida todo o arquivo e recusa nomes existentes. Reset ainda é destrutivo e falhas parciais exigem reconciliação. [Contrato](../docs/factual-review-dataset-upload.md). [Registro factual e regressão offline](../docs/factual-review-evaluation-basica.md).

## Complementos de revisão integral (incremento 107)

Precisão e recall podem ser simultaneamente 1. Agressivo visa recall e conservador precision; limiar de confiança autodeclarada não é calibrado. Com TP=8, FP=5, FN=2 no mesmo conjunto: P=8/13≈0,6154, R=8/10=0,8, F1=16/23≈0,6957. Não combinar exemplos com contagens diferentes. A média ponderada 0,9×0,5+0,7×0,3+0,8×0,2=0,82. F1 pode ser baixo com P=R baixo; não mede TN nem custo assimétrico. Micro agrega contagens, macro agrega métricas por unidade; explicitar universo e zero denominator. Referência pode errar; score não é confiança calibrada. Distância cosseno 0,11 significa proximidade na métrica, não percentual de acerto. Comparações históricas alteraram temperatura e prompt; não isolar causalidade. Rubricas e posições podem enviesar o juiz; comparar com oráculos, casos adversariais, ordem invertida, holdout e julgamento humano. Erros não são empates. O helper 3-pairwise agora recusa runs falhos, IDs repetidos, exemplo divergente, entrada/saída vazia e escolha truncada/múltipla. Isso valida estrutura, não mérito do juiz. Os nomes remotos continuam mutáveis; para estudo controlado fixar revisões e guardar evidência. [Registro integral](../docs/factual-review-evaluation-full.md).
