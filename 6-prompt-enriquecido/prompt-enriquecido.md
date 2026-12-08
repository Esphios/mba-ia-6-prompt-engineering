# Capítulo 6: Prompt Enriquecido

Este capítulo trata de duas frentes complementares:

- enriquecer a pergunta do usuário antes da execução;
- expandir iterativamente a resposta quando a primeira versão ainda está rasa.

O objetivo é reduzir ambiguidade, melhorar recuperação de contexto e aumentar a chance de acertar já na primeira interação. Na árvore atual do capítulo, os exemplos executáveis estão na raiz. Não existe uma pasta `examples/` neste diretório.

## Visão geral do capítulo

Quando um usuário faz uma pergunta vaga, incompleta ou mal formulada, a aplicação tende a gastar mais tempo, mais chamadas de modelo e mais tokens até chegar a uma resposta satisfatória. O enriquecimento do prompt existe justamente para atacar esse problema.

Em termos práticos, o capítulo mostra duas linhas de trabalho:

- reformular a entrada do usuário para deixá-la mais útil;
- usar iteração para preencher lacunas e ampliar a resposta.

## Mapa do capítulo na árvore atual

| Arquivo | Papel no capítulo | Observações |
| --- | --- | --- |
| `0-No-expansion.py` | Linha de base sem enriquecimento | Faz uma única chamada ao LLM e imprime a resposta. |
| `1-ITER_RETGEN.py` | Expansão iterativa de resposta | Usa marcadores `[MISSING: ...]`, gera consultas, recupera notas de um corpus local, preenche lacunas e expande. |
| `2-query-enrichment.py` | Enriquecimento interativo da pergunta | Coleta clarificações até formar uma query mais completa. |
| `prompt-enriquecido.md` | Material de estudo | Resume teoria e conecta com os arquivos reais. |

## Quando enriquecer um prompt

O enriquecimento é útil principalmente nestes cenários:

- Consulta vaga ou ambígua.
  Exemplo: `Python e LangChain`.
- Falta de contexto relevante.
  Exemplo: `Como criar uma API em Python?`
- Necessidade de controlar o formato da saída.
  Exemplo: pedir Markdown, JSON ou uma estrutura específica.
- Redução de risco de premissas incorretas.
  Exemplo: reescrever perguntas que já chegam com pressupostos errados.
- Personalização.
  Exemplo: adaptar a resposta ao perfil, linguagem dominante ou histórico do usuário.

Em todos esses casos, a lógica é a mesma: transformar uma pergunta fraca em uma entrada mais densa, específica e útil para o sistema.

Exemplos:

- pergunta fraca: `Python e LangChain`
- pergunta enriquecida: `Explique como usar LangChain em Python para construir um pipeline simples de RAG, incluindo loaders, splitters, embeddings e retrieval. Responda em Markdown para um desenvolvedor intermediário.`

- pergunta fraca: `Review my PR`
- pergunta enriquecida: `Revise o PR 184 do repositório payments-api na branch feature/refund-timeout, com foco em regressões, cobertura de testes, compatibilidade com o style guide do time e riscos de timeout em integrações externas.`

## Fluxo básico de enriquecimento

Nem sempre a pergunta do usuário precisa ir diretamente para o modelo principal. Uma arquitetura comum insere uma camada intermediária responsável por enriquecer a solicitação antes da resposta final.

```mermaid
flowchart LR
    A[Solicitação do usuário] --> B{Camada de enriquecimento}
    B -->|Regras ou cache| C[Prompt enriquecido]
    B -->|LLM menor| C
    C --> D[LLM principal, retrieval ou ferramenta]
    D --> E[Resposta final]
```

Pontos importantes:

- A camada de enriquecimento pode ser um LLM menor, mais barato e mais rápido.
- Em cenários repetitivos, regras, palavras-chave e cache podem substituir uma chamada extra de modelo.
- Cada chamada adicional tem custo e latência próprios; o efeito total depende de paralelismo, cache, tamanho e redução de retrabalho.
- Em aplicações com IA, arquitetura de prompts é parte da arquitetura do sistema.

## Técnicas teóricas abordadas

### Query2Doc

Query2Doc gera um mini-documento neutro a partir da pergunta do usuário para enriquecer a consulta antes da busca. A expansão pode enriquecer a recuperação esparsa (por exemplo BM25) e a densa; ambas são avaliadas no artigo original. O exemplo do curso ilustra apenas geração do texto auxiliar para busca léxica, não mede retrieval.

Ideia central:

- o modelo não responde diretamente ao usuário;
- ele gera um texto auxiliar;
- esse texto é concatenado à pergunta original para melhorar a recuperação de documentos.

Esse material adicional deve ser informativo e neutro, porque serve como suporte para busca, não como resposta final.

Exemplo:

- pergunta original: `Como cachear prompt em aplicações com IA?`
- mini-documento auxiliar: `Prompt caching é uma técnica para reutilizar partes recorrentes de instruções, como system prompts, documentos-base e formatos de saída, reduzindo custo e latência em aplicações com LLMs.`

Esse texto extra aumenta o vocabulário útil para a busca sem precisar virar resposta final para o usuário.

### HyDE

HyDE significa `Hypothetical Document Embeddings`. A lógica é parecida com Query2Doc, mas o objetivo muda: em vez de gerar um texto neutro para enriquecer vocabulário, gera-se um documento hipotético parecido com uma resposta real para apoiar busca semântica.

Nesse caso:

- o documento hipotético é usado para gerar embeddings;
- a busca acontece em um banco vetorial;
- a resposta final deve se apoiar em evidências recuperadas e verificadas, não do documento hipotético em si.

Exemplo:

- pergunta original: `Como funciona sliding window em agentes?`
- documento hipotético gerado: `Sliding window mantém apenas a porção mais recente do histórico ativo de uma conversa, deslocando mensagens antigas para fora do contexto imediato e preservando o essencial por resumo ou recuperação posterior.`

Esse documento serve para produzir um embedding mais rico para retrieval semântico.

### Query2Doc vs HyDE

| Aspecto | Query2Doc | HyDE |
| --- | --- | --- |
| Foco do artigo | Expansão para busca esparsa e densa | Recuperação densa via documento hipotético |
| Tipo de texto gerado | Mini-documento neutro e explicativo | Resposta hipotética plausível |
| Uso típico | BM25, Elastic, Lucene | Vetores, embeddings, dense retrieval |
| Papel do texto gerado | Expandir vocabulário | Expandir contexto semântico |
| Vai para o usuário final? | Não deveria | Não deveria |

### ITER-RETGEN

ITER-RETGEN, no artigo original, alterna recuperação de documentos de um corpus e geração: a resposta anterior auxilia a recuperação seguinte. Um ciclo somente de identificação de lacunas e reescrita por LLM é uma adaptação didática de refinamento, não reprodução completa do método. Em vez de aceitar uma primeira resposta superficial, o sistema cria um rascunho com lacunas, transforma essas lacunas em novos pontos de investigação e volta ao texto para deixá-lo mais completo.

Fluxo conceitual:

```mermaid
flowchart TD
    A[Pergunta inicial] --> B[Draft com marcadores MISSING]
    B --> C[Gerar gaps ou perguntas]
    C --> D[Recuperar notas do corpus]
    D --> E[Refinar draft]
    E --> F{Ainda há lacunas?}
    F -- Sim --> C
    F -- Não --> G[Resposta expandida]
```

A adaptação didática usa quatro prompts e uma etapa de recuperação independente:

- `Draft`: cria a primeira resposta com lacunas explícitas.
- `Query`: transforma lacunas em consultas de busca.
- `Retrieve`: busca notas por sobreposição lexical em um corpus local.
- `Fill`: seleciona uma passagem recuperada e o código insere seu conteúdo e fonte na lacuna.
- `Expansion`: adiciona novas lacunas quando o resultado ficou curto demais.

## Relação entre teoria e implementação atual

Nem toda técnica conceitual tem um script dedicado neste capítulo. A relação entre conceito e implementação é esta:

| Conceito | Situação no capítulo atual |
| --- | --- |
| Enriquecimento de query | Implementado em `2-query-enrichment.py` |
| Expansão iterativa de resposta | Implementado em `1-ITER_RETGEN.py` |
| Linha de base sem enriquecimento | Implementado em `0-No-expansion.py` |
| Query2Doc | Demonstrado em `3-query2doc-vs-hyde.py` |
| HyDE | Demonstrado em `3-query2doc-vs-hyde.py` |
| Retrieval externo com Elastic, web ou banco vetorial | Conceito citado, sem integração real nos scripts atuais |

O ponto mais importante aqui é não confundir teoria com implementação. O código do capítulo é didático e simplifica vários aspectos.

## Exemplo 1: `0-No-expansion.py`

Este arquivo funciona como linha de base.

O que ele faz:

- carrega variáveis de ambiente com `load_dotenv()`;
- inicializa o modelo com `init_chat_model("openai:gpt-4o-mini", temperature=0.7)`;
- monta um `PromptTemplate` simples;
- executa a pergunta fixa `Explain about the LangChain and LangGraph`;
- imprime a resposta e o tamanho do texto retornado.

O valor pedagógico do arquivo está em mostrar o comportamento sem qualquer etapa de reformulação ou iteração.

Leitura prática:

- o usuário faz uma pergunta relativamente ampla;
- o sistema envia essa pergunta quase crua ao modelo;
- a resposta pode sair correta, mas tende a refletir exatamente o nível de vagueza da entrada.

## Exemplo 2: `1-ITER_RETGEN.py`

Este é o exemplo mais importante para expansão iterativa de resposta.

### Estrutura do script

O arquivo define quatro prompts:

- `draft_prompt`: gera um rascunho inicial com até cinco marcadores `[MISSING: ...]`.
- `query_prompt`: gera uma consulta por lacuna, sem inventar respostas.
- `fill_prompt`: seleciona uma passagem recuperada por ID; o código preenche uma lacuna distinta por rodada, preservando as demais.
- `expansion_prompt`: pode adicionar lacunas quando os marcadores explícitos se esgotam; isso não comprova completude.

Depois, o script cria uma chain para cada prompt e usa a função `iter_retgen_multi()` para controlar o loop.

### O que a função principal faz

O fluxo de `iter_retgen_multi(question, max_iters=10, target_completeness=0.95)` é:

1. gerar um draft inicial;
2. contar quantos marcadores `[MISSING:` existem;
3. enquanto houver gaps ou espaço para expansão:
4. gerar consultas a partir do draft;
5. recuperar notas de fonte do corpus local e apresentá-las ao modelo;
6. selecionar uma passagem por ID e inserir seu texto e URL em uma lacuna;
7. medir progresso;
8. interromper se não houver avanço em três iterações seguidas ou ao atingir o limite.

### Ponto de atenção sobre a implementação atual

O exemplo recupera notas de um corpus local pequeno sobre LangChain e LangGraph, com URLs de documentação oficial. A busca lexical é real; o corpus é estático, não uma consulta à web. O modelo cria consultas e escolhe IDs entre as passagens retornadas. O código insere o conteúdo recuperado sem permitir a fabricação de IDs. Sem passagem selecionada, a lacuna permanece. A seleção pode ser semanticamente inadequada e a prosa inicial continua não verificada. Trata-se de adaptação didática com preenchimento extrativo, não reprodução do algoritmo publicado nem verificação factual completa.

Exemplo conceitual de evolução:

1. pergunta inicial: `Explique LangChain e LangGraph`
2. draft inicial: texto curto com marcadores como `[MISSING: diferenças de responsabilidade]`
3. nova rodada: o sistema gera perguntas a partir dessas lacunas
4. preenchimento: a resposta volta maior e mais específica
5. expansão opcional: novas lacunas podem surgir; somente as cobertas pelo corpus podem ser preenchidas

### Observações úteis

- O script é propositalmente verboso para facilitar debug e acompanhamento da execução.
- O parâmetro `target_completeness` existe na assinatura, mas o encerramento prático depende do número de gaps e da falta de progresso.
- Como há múltiplas chamadas ao LLM, custo e latência crescem rapidamente.

## Exemplo 3: `2-query-enrichment.py`

Este arquivo demonstra enriquecimento interativo da pergunta do usuário.

### Ideia central

O cenário didático é revisão de pull request. A pergunta original pode vir vaga, como `Review my PR`. O sistema então pede clarificações até reunir contexto suficiente para montar uma pergunta muito mais específica.

### Componentes principais

- `EnrichmentConfig`: define modelo, temperatura, número máximo de rodadas e a lista de informações obrigatórias.
- `EnrichedQuery`: modelo Pydantic com `is_complex`, `sub_queries`, `clarifications` e `entities`.
- `QueryEnricher`: cria uma chain para estruturar a análise em JSON e outra para reescrever a pergunta em linguagem natural.
- `EnrichmentSession`: faz o loop interativo com o usuário.
- `QueryEnrichmentApp`: ponto de entrada da aplicação.

### Informações obrigatórias no exemplo atual

O script exige seis campos para o cenário de revisão de PR:

- PR ID
- repository
- branch
- concerns
- style guide
- test requirements

São requisitos configuráveis do exemplo, não requisitos universais. O programa registra confirmações explícitas, mesmo quando um campo já aparece na pergunta inicial; não usa a lista de clarificações do modelo como prova de completude. Ao atingir o limite ou interromper a coleta, registra status parcial.

### Como o fluxo funciona

1. o usuário entra com uma pergunta inicial;
2. a saída textual do LLM é analisada por JSON estrito, rejeitando chaves duplicadas, e validada com Pydantic v2;
3. a sessão usa perguntas contextuais do modelo associadas a IDs de campos configurados; se a sugestão faltar ou for ambígua, usa a pergunta de configuração;
4. a pergunta é reconstruída com o contexto acumulado;
5. registra os campos confirmados, faltantes e status; a reescrita é uma sugestão que deve ser conferida com a intenção original.

### Ponto de atenção sobre o exemplo

O script ilustra bem a técnica, mas ainda é um exemplo local e autocontido:

- não consulta um sistema real de pull requests;
- não aciona ferramentas externas;
- não executa a revisão propriamente dita;
- apenas transforma a pergunta em uma query melhor.

Outro detalhe prático: o prompt e as mensagens de terminal do script estão em inglês, mesmo que a explicação conceitual aqui esteja em pt-BR.

Exemplo de transformação de consulta:

- entrada inicial: `Review my PR`
- após as rodadas de clarificação: `Review pull request 184 in repository payments-api on branch feature/refund-timeout. Focus on regression risk, missing tests, style-guide violations and timeout handling in outbound HTTP calls.`

Esse é o tipo de salto de qualidade que justifica a etapa intermediária de enriquecimento.

## Exemplo 4: `3-query2doc-vs-hyde.py`

Este arquivo compara Query2Doc e HyDE na mesma consulta.

O que ele faz:

- recebe a pergunta `Como cachear prompt em aplicações com IA?`;
- chama o LLM com um prompt de Query2Doc para gerar um mini-documento neutro;
- chama o LLM com um prompt de HyDE para gerar um documento hipotético;
- imprime os dois textos lado a lado com a indicação de uso esperado.

A diferença prática é o tipo de texto gerado:

- Query2Doc favorece vocabulário neutro para busca léxica;
- HyDE favorece uma resposta hipotética mais parecida com um documento ideal para busca semântica.

O script não integra Elastic, BM25, banco vetorial ou embeddings. Ele demonstra a etapa de geração que alimentaria esses mecanismos em uma aplicação completa.

## Comandos atuais do capítulo

Os comandos que correspondem aos arquivos reais desta pasta são:

```bash
python 0-No-expansion.py
python 1-ITER_RETGEN.py
python 2-query-enrichment.py
python 3-query2doc-vs-hyde.py
```

Para executar os exemplos, você precisa de `OPENAI_API_KEY` disponível no ambiente.

## Síntese para revisão

- Enriquecer pergunta e expandir resposta são técnicas diferentes.
- Contexto adicional pode ajudar ou provocar desvio de consulta; compare qualidade, custo e latência ponta a ponta.
- Nem todo enriquecimento precisa de LLM; regras e cache também podem resolver parte do problema.
- O script `3-query2doc-vs-hyde.py` gera textos auxiliares, mas não executa recuperação léxica nem vetorial. A demonstração não estabelece ganho de recall.
- `1-ITER_RETGEN.py` mostra o loop de refinamento com recuperação lexical local, sem busca externa ou vetorial.
- `2-query-enrichment.py` mostra como transformar uma solicitação vaga em uma pergunta operacionalizável.

Regra prática:

- se o problema principal é a pergunta ruim, enriqueça a entrada;
- se o problema principal é a resposta curta ou rasa, itere sobre a saída;
- se ambos acontecem juntos, provavelmente o sistema precisa das duas camadas.


## Referências primárias e verificação

- [Query2doc, Wang et al. (2023)](https://aclanthology.org/2023.emnlp-main.585/).
- [HyDE, Gao et al. (2023)](https://aclanthology.org/2023.acl-long.99/).
- [ITER-RETGEN, Shao et al. (2023)](https://aclanthology.org/2023.findings-emnlp.620/).

Compare pergunta original e texto auxiliar usando o mesmo corpus e conjunto de relevância; calcule recall@k e registre custo adicional. Não trate o texto hipotético como fonte factual. O [experimento controlado](4-retrieval-comparison.py) executa essa comparação em corpus sintético com contagem de termos compartilhados, sem LLM, embeddings ou BM25. Execute `python 6-prompt-enriquecido/4-retrieval-comparison.py` a partir da raiz. Cinco testes passaram: expansão útil recuperou o documento relevante (recall@1 de 0 para 1); expansão desviada deslocou o documento relevante (1 para 0). Esses resultados são de casos construídos, não estimativas de desempenho dos métodos publicados. Leia a [transcrição anotada](transcricao-revisada.md).

## Revisão factual e limites de execução (2026-12-07)

- Preserve a intenção original. Não transforme uma pergunta sobre Python em Go/REST/CRUD sem confirmação; os exemplos de PR, repositório e branch são fictícios e só entram após confirmação. Personalização depende de contexto autorizado, atualizado e relevante, não implica treinamento do modelo.
- Query2doc (Wang et al.) avalia expansão em retrieval esparso e denso. O artigo usa pseudo-documentos e exemplos few-shot; o mini-documento neutro deste capítulo é uma escolha didática. BM25 pondera frequência de termos, raridade e normalização de comprimento; não é mera contagem.
- HyDE (Gao et al.) gera documentos hipotéticos, representa-os com encoder e recupera documentos reais próximos; concatenar obrigatoriamente a pergunta original não é definição do método. Zero-shot refere-se à recuperação sem treinamento supervisionado de relevância para a tarefa-alvo, não à ausência de modelos treinados.
- ITER-RETGEN (Shao et al.) alterna recuperação e geração; marcadores [MISSING: ...] e quatro prompts são uma adaptação local. A versão narrada do LangChain é explicitamente indicada como desatualizada na própria aula. Não reutilize como fato nem interprete a substituição do marcador como validação.
- Nenhum documento recuperado é automaticamente verdadeiro. Verifique fonte, data, permissões, relevância e conflitos; texto hipotético não é evidência. Cache de respostas e reescritas precisa respeitar tenant, permissões, versão e expiração.
- No baseline, o modelo configurado é gpt-4o-mini, não uma designação genérica GPT-4.0. A razão de caracteres do rascunho pela pergunta não mede tokens, ganho sobre a resposta baseline ou qualidade. Temperatura não garante criatividade.
- O limite de iterações é explícito; target_completeness permanece apenas por compatibilidade, sem medir completude. O preenchimento não aceita novos marcadores; expansão é uma etapa separada e limitada. A saída permanece não verificada mesmo sem marcadores.
- O código de enriquecimento valida estrutura, não semântica, identidade, autorização ou cobertura de testes real. A coleta determinística de campos confirmados é deliberadamente conservadora: não confia na extração do LLM; complete significa somente que campos configurados receberam texto não vazio. A reescrita ainda pode desviar da intenção.
- Os scripts 3 e 4 demonstram, respectivamente, geração de textos auxiliares com modelo e ranking lexical sintético. Nenhum reproduz os pipelines completos dos artigos. Não há execução de PR nem autorização de ferramentas. O script 4 inclui recuperação lexical sobre corpus sintético.
- Teste offline, na raiz do capítulo: `python -m unittest -v test_iter_retgen_teaching test_enrichment_guards` (Python 3.13.5, Pydantic 2.13.5 no ambiente testado). LangChain e modelo são substituídos por doubles; não há chamadas externas. Ver [registro factual](../docs/factual-review-enriched-prompt.md).

## Correção de regressão didática (2026-12-08)

O caminho positivo voltou a ser obrigatório: duas lacunas cobertas pelo corpus devem produzir duas rodadas com recuperação e preenchimento observáveis; lacunas desconhecidas e IDs inventados não são aceitos. As perguntas contextuais do modelo voltaram a influenciar a interação sem substituir a confirmação explícita. Em teste offline, 17 casos passaram com doubles de modelo e LangChain. Os quatro arquivos testados tiveram seus hashes Git conferidos com o branch remoto. A execução real com o provedor e a avaliação independente continuam pendentes.
