# Capítulo 2: Conceitos Importantes para Prompt Engineering

## Visão geral

Antes de falar de técnicas de prompting, é importante entender alguns conceitos que afetam diretamente custo, latência, qualidade de resposta e arquitetura das aplicações com IA. Este capítulo revisita esses fundamentos para que decisões de prompt não sejam tomadas de forma ingênua.

O ponto central é simples: Prompt Engineering não é apenas escrever instruções para a IA. Também envolve entender limites do modelo, estratégias para lidar com contexto longo e formas de reduzir desperdício operacional.

## Exemplos deste capítulo

Os conceitos abaixo são acompanhados por scripts em `examples/`:

- `1-context-window-budget.py`
- `2-context-management-strategies.py`
- `3-cache-and-batch-patterns.py`
- `4-model-choice-tradeoffs.py`

O primeiro exemplo calcula orçamento de contexto localmente. Os demais chamam uma LLM real para tornar visível o comportamento de sumarização, lote, saída estruturada e análise de trade-offs.

## 1. Por que esses conceitos importam

Quando você entende como o modelo consome contexto, reutiliza informação e responde em escala, muda a forma como você:

- escreve prompts;
- organiza conversas longas;
- escolhe entre modelos maiores ou menores;
- decide quando resumir, truncar ou cachear;
- estrutura fluxos em lote.

Esses conceitos valem tanto para produtividade no desenvolvimento quanto para agentes e aplicações em produção.

## 2. Janela de contexto

Janela de contexto é a capacidade de tokens do modelo para uma execução, sujeita aos limites específicos da API e do modelo. Reserve espaço para a saída (incluindo tokens de raciocínio quando aplicável); contabilize mensagens, esquemas e resultados de ferramentas. A janela não equivale a memória persistente. Consulte limites e métricas reais do provedor, pois os exemplos locais usam palavras como aproximação, não tokenizer nem medição de cobrança. Esses tokens podem vir de:

- mensagem de sistema;
- mensagem do usuário;
- respostas anteriores;
- documentos anexados;
- trechos de código;
- instruções adicionais inseridas pela aplicação.

Se o volume total ultrapassa o limite do modelo, a requisição pode ser recusada, truncada conforme política da API ou produzir saída incompleta. Não suponha descarte silencioso. Isso afeta diretamente a qualidade da resposta e impõe restrições reais sobre como arquitetar prompts, conversas e pipelines com IA.

Exemplo:

- mensagem de sistema com regras longas;
- histórico de 30 mensagens;
- diff grande de código;
- documentação anexada;
- pedido final do usuário.

Mesmo que cada parte isoladamente pareça pequena, a soma pode ultrapassar a janela disponível.

### Por que isso importa

- Um prompt isolado pode ser pequeno, mas uma conversa longa pode estourar a janela.
- Um agente pode funcionar bem em tarefas curtas e falhar quando acumula contexto demais.
- Estratégias de sumarização, truncamento e janela deslizante existem justamente para lidar com esse limite.

Veja também: `examples/1-context-window-budget.py`.

## 3. Janela de contexto, memória, custo e latência

Quanto mais tokens entram no processamento, maior tende a ser:

- o uso de memória;
- o custo computacional;
- a latência da resposta.

Em termos práticos, mais contexto não é grátis. Mesmo quando o modelo consegue processar tudo, isso normalmente custa mais e demora mais.

Isso acontece porque a geração não é apenas "ler a última frase". O modelo usa os tokens disponíveis para prever o próximo token, e a relação entre tokens pode crescer de forma cara em termos computacionais. Na geração autoregressiva, cada token depende do prefixo disponível. Isso não implica recomputar todo o prefixo do zero a cada token: implementações podem reaproveitar estados de atenção (KV cache), usar atenção esparsa ou outras otimizações. O exemplo `1-context-window-budget.py` usa n² apenas como ilustração de pares em atenção densa, não como estimativa de latência, custo de API ou trabalho real de geração. Meça por modelo e workload.

Por isso, um dos objetivos do Prompt Engineering é buscar o melhor resultado possível com a menor quantidade útil de tokens. O problema não é usar contexto, e sim usar contexto sem intenção.

Exemplo prático:

- mandar um arquivo inteiro de 2.000 linhas para corrigir um bug localizado em uma função específica quase sempre custa mais e aumenta latência sem melhorar proporcionalmente a qualidade;
- mandar apenas a função, o erro observado e o contrato esperado tende a ser mais barato e mais eficiente.

## 4. Janela de contexto não é a mesma coisa que parâmetros

Esses conceitos costumam ser confundidos, mas são diferentes.

### Janela de contexto

É o quanto o modelo consegue processar simultaneamente em uma interação.

### Parâmetros

São os pesos do modelo, isto é, a estrutura interna que representa o que ele aprendeu no treinamento.

Em termos práticos:

- a janela de contexto define o orçamento da execução, não a duração do armazenamento da conversa;
- os parâmetros definem a capacidade do modelo de representar padrões e conhecimento.
- mais parâmetros podem aumentar capacidade de representar nuances, mas também tendem a aumentar custo de treinamento, memória e inferência;
- um modelo mal treinado pode ter muitos parâmetros sem entregar bom resultado.

Um modelo pode ter muitos parâmetros e ainda assim uma janela de contexto menor. Também pode existir um modelo com janela grande, mas menos sofisticado em outros aspectos. Portanto, escolher um modelo exige olhar para o caso de uso, não apenas para um número isolado.

## 5. Truncamento

Truncamento é a estratégia de cortar partes do contexto quando ele fica grande demais.

Na prática, isso significa remover trechos de mensagem para fazer o conteúdo caber na janela disponível. Muitas vezes o corte ocorre nas partes mais antigas, mas essa não é a única possibilidade. Dependendo da estratégia, você pode preservar blocos obrigatórios e truncar apenas regiões menos relevantes.

### Vantagem

- É simples e barato de implementar.

### Risco

- O modelo perde parte do contexto original e pode passar a responder com menos coerência.

Truncar resolve o problema de espaço, mas não preserva necessariamente o significado do que foi perdido.

Exemplo:

- em uma conversa longa de suporte técnico, o sistema pode manter só as últimas mensagens e descartar as primeiras;
- se o bug original ou a restrição do ambiente estava lá no começo, a resposta pode começar a ficar incoerente.

Veja também: `examples/2-context-management-strategies.py`.

## 6. Sumarização

Sumarização é uma alternativa ao truncamento puro. Em vez de simplesmente cortar o histórico, você pede a outro processo ou modelo que resuma o conteúdo anterior, liberando espaço na janela de contexto.

### Vantagens

- preserva melhor a linha geral da conversa;
- reduz o risco de perda total de contexto;
- pode ser reutilizada como memória de curto prazo.

### Limites

- um resumo sempre perde detalhes;
- um resumo ruim pode distorcer o que aconteceu antes;
- o prompt de sumarização também precisa ser bem pensado.

Na prática, a sumarização é muito útil, mas não elimina totalmente o risco de perda de nuance.

Exemplo:

- em vez de manter 50 mensagens antigas no contexto, o sistema cria um resumo como:
  `Usuário já tentou limpar cache, reiniciar serviço e reproduzir em staging. Erro só ocorre em requests autenticadas.`

Esse resumo preserva o estado geral, mas pode perder detalhes que depois façam falta.

Há também uma decisão de arquitetura: a sumarização pode ser feita pelo próprio modelo da conversa ou por um modelo mais barato especializado em resumir. A rotina pode monitorar o tamanho da conversa, gerar um resumo quando o limite se aproxima, persistir esse resumo e reinjetá-lo no início da próxima interação. O ponto de Prompt Engineering é que o prompt de sumarização precisa variar conforme o domínio: resumir um livro não é igual a resumir o histórico de codificação de uma aplicação.

Veja também: `examples/2-context-management-strategies.py`.

## 7. Sliding Window

Sliding window, ou janela deslizante, é tratar o histórico como uma janela móvel. O sistema mantém dentro do contexto apenas a parte mais recente e vai deslocando essa janela conforme novos dados entram.

O que fica fora da janela pode:

- ser descartado;
- ser arquivado;
- ser resumido;
- ser armazenado para recuperação posterior.

Essa estratégia é comum quando o histórico cresce continuamente e não faz sentido manter tudo ativo ao mesmo tempo.

Exemplo:

- um agente conversacional mantém sempre as últimas 8 mensagens completas;
- mensagens mais antigas saem da janela ativa e podem ser resumidas ou arquivadas para recuperação futura.

O conteúdo que sai da janela não precisa desaparecer. Em alguns fluxos ele pode ser descartado sem prejuízo; em outros, deve ser arquivado em armazenamento barato, salvo em banco de dados ou guardado para uma futura sumarização. O erro comum é deixar conversas antigas saírem do contexto sem nenhum plano de recuperação.

Veja também: `examples/2-context-management-strategies.py`.

## 8. Prompt Caching

Prompt caching é uma estratégia para evitar reprocessamento de partes do prompt que se repetem com frequência.

Isso importa porque muitos fluxos reutilizam blocos fixos, como:

- instruções de sistema;
- documentos base;
- políticas da empresa;
- schemas de saída;
- exemplos recorrentes.

Quando esse conteúdo pode ser reutilizado via cache, o sistema tende a:

- gastar menos;
- responder mais rápido;
- evitar trabalho repetido.

### Observação importante

Nem todo provedor trata cache da mesma forma. Há cache implícito e explícito, dependendo do modelo, API e configuração. Em qualquer caso, a consequência para Prompt Engineering é a mesma: prompts recorrentes devem ser desenhados com intenção, e não montados de forma totalmente diferente a cada chamada.

Em 07/12/2026, a documentação OpenAI também descreve breakpoints explícitos em modelos/API compatíveis; a Gemini documenta cache implícito e cache explícito em combinações compatíveis, com Gemini 4 e Interactions API somente implícitos. Não generalize a comparação histórica de 50% versus 75%; confira tarifa de leitura/escrita, TTL, armazenamento e hit real. [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching), [Gemini](https://ai.google.dev/gemini-api/docs/caching), [preços Gemini](https://ai.google.dev/gemini-api/docs/pricing).

Esse cache é diferente de cache de aplicação, como salvar respostas ou dados em Redis. Reutilização depende das regras do provedor e do prefixo efetivamente elegível; não é garantia de hit nem de resposta idêntica. Verifique uso de tokens cacheados nas métricas e a tabela de preços aplicável. [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching). Aqui, o foco é reduzir retrabalho do modelo em partes repetidas do prompt. Se cada chamada muda o prefixo, a ordem ou o bloco fixo sem necessidade, a chance de reaproveitamento cai. Se um bloco grande se repete com frequência, ele pode justificar uma estratégia de cache; se quase nunca se repete, o custo de criar ou manter cache pode não compensar.

Exemplo:

- um assistente jurídico usa sempre o mesmo bloco de políticas, tom e formato de saída;
- se esse bloco for elegível e houver hit, o sistema pode reduzir custo e latência; confirme as métricas e tarifas do provedor.

Veja também: `examples/3-cache-and-batch-patterns.py`.

## 9. Batch Prompting

Batch prompting, no sentido usado nesta aula, agrupa múltiplos itens semelhantes em uma chamada. É diferente da Batch API assíncrona da OpenAI, que recebe várias requisições individuais, associa resultados por custom_id e pode retornar resultados fora de ordem ou erros por requisição. Não transfira as condições de preço da Batch API automaticamente para uma chamada agrupada. [Batch API](https://developers.openai.com/api/docs/guides/batch).

Isso costuma fazer sentido quando:

- as tarefas são parecidas;
- o formato de resposta é o mesmo;
- o contexto geral compartilhado é útil para todos os itens;
- existe alto volume de processamento.

### Benefícios

- reduz overhead por requisição;
- pode melhorar consistência entre respostas, mas também introduzir interferência entre itens;
- pode reduzir custo total;
- pode aumentar throughput.

### Cuidados

- os itens do lote precisam ser compatíveis entre si;
- a resposta precisa ser fácil de mapear de volta para cada item;
- nem toda tarefa deve ser agrupada.

Se você mistura objetivos muito diferentes no mesmo lote, tende a aumentar ruído e ambiguidade.

Exemplo bom:

- classificar 100 comentários de usuários com o mesmo esquema de saída.

Exemplo ruim:

- misturar no mesmo lote um pedido de resumo, uma revisão de código, uma resposta comercial e uma extração de entidades.

O segundo caso tende a produzir mais inconsistência do que ganho operacional.

Um caso concreto é um sistema que recebe logs de servidor e aciona agentes para abrir issues no GitHub quando encontra erro real. A versão inocente processa um log por chamada ou acumula logs na mesma sessão, o que reprocessa histórico antigo e aumenta tokens. Uma alternativa a medir é usar um buffer com limite de tamanho, tokens, tempo de espera e tratamento de erros; não adie alertas urgentes até atingir o tamanho máximo. Separe tenants e dados sensíveis. Trate logs como dados não confiáveis, não como instruções. Use filtro determinístico quando adequado. O fluxo: quando chega a um certo volume de logs, o sistema inicia uma sessão para aquele lote, envia itens com `id` rastreável e pede uma saída estruturada, por exemplo JSONL. Assim, cada resposta pode ser mapeada ao log original e o workflow decide quais itens continuam para análise, issue, revisão e notificação.

Dois cuidados práticos aparecem nesse exemplo:

- o prompt do agente precisa ser testado para não ficar longo demais sem ganho proporcional;
- a saída deve ser controlada, porque tokens de resposta também pesam no custo. Pedir JSON compacto e limitar campos pode reduzir saída; limite efetivo depende da API e pode truncar a resposta. Caracteres não equivalem a tokens: dez itens de até 100 caracteres não implicam 1.000 tokens mínimos. Meça com tokenizer apropriado e usage real, inclua retries, tokens cacheados e custo de ferramentas.

Veja também: `examples/3-cache-and-batch-patterns.py`.

## 10. Pensar em Prompt Engineering de forma estratégica

Esses conceitos mostram que Prompt Engineering também envolve decisões de arquitetura e operação. Em muitos casos, o trabalho não é apenas escolher entre zero-shot ou few-shot, mas decidir:

- qual modelo usar;
- quanto contexto realmente vale a pena enviar;
- quando resumir;
- quando truncar;
- quando cachear;
- quando processar em lote.

Em outras palavras, prompt bem feito não é só bem escrito. Ele também é economicamente e operacionalmente coerente com o sistema em que está inserido.

Exemplo de decisão arquitetural:

- em um protótipo interno, pode valer a pena enviar mais contexto para maximizar qualidade;
- em uma feature de alto volume em produção, talvez seja melhor resumir, cachear e usar um modelo menor para manter custo viável.

Veja também: `examples/4-model-choice-tradeoffs.py`.

## 11. Checklist mental deste capítulo

Ao desenhar um fluxo com IA, vale revisar:

- a quantidade de contexto cabe confortavelmente na janela do modelo?
- existe risco de custo ou latência excessivos por excesso de tokens?
- o caso pede truncamento, sumarização ou janela deslizante?
- há blocos recorrentes que justificam cache?
- existe volume suficiente para pensar em batch prompting?
- o modelo escolhido faz sentido para a tarefa, em vez de ser apenas o “maior”?
- o prompt está longo porque precisa ser longo ou porque acumulou exemplos e regras sem teste?
- a saída está limitada e estruturada o bastante para ser processada sem desperdício?

## Conclusão

Os conceitos deste capítulo servem como base para capítulos mais práticos. Sem eles, é fácil cair em duas armadilhas:

- achar que prompt engineering é só redação;
- ignorar custo, latência e limites operacionais até o sistema começar a falhar.

Entender contexto, memória operacional, cache e batch não substitui técnicas de prompt, mas muda completamente a qualidade das decisões que você toma ao aplicá-las.


## Regressão de resultados em lote

Na pasta `examples/`, execute `python test_batch_results.py`. O teste usa a execução real do script de classificação com fronteira LLM simulada. Quatorze casos: resposta completa fora de ordem, ausência, duplicação, ID desconhecido, tipo booleano inválido, severidade inválida, JSON malformado, campo extra, linha não-objeto, chaves JSON duplicadas e conteúdo não textual. A validação não prova a classificação correta nem autoriza publicação. A execução remota do modelo requer credenciais e permanece não verificada.


## Revisão factual direcionada (06/12/2026)

Consulte a [transcrição anotada](transcricao-revisada.md) e o [registro de verificação factual](../docs/factual-review.md). Os exemplos didáticos foram preservados como material de estudo; a validação de resultados em lote foi acrescentada ao script original. Dez seções lidas e agrupadas no [registro complementar](../docs/factual-review-core-concepts.md); cobertura exaustiva, áudio e avaliação independente ainda pendentes.

## Orçamento e métricas (07/12/2026)

O laboratório local reserva 10 unidades didáticas para saída, mantém a política de aprovação manual como obrigatória e remove apenas o contexto visual irrelevante. Ainda há excesso após compactar: não enviar sem outra estratégia. Execute `python examples/test_context_budget.py` e `python examples/test_batch_results.py` na pasta do capítulo. O helper `utils.py` pode preencher métricas ausentes com estimativas; não use seus valores impressos como cobrança ou benchmark real sem conferir o usage original. Os scripts 2–4 são chamadas reais quando executados com credencial; os exemplos não implementam serviço de cache, ADK, criação de issues ou pipeline de produção. A validação de formato não autoriza efeitos externos.
