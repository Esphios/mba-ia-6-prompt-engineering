# Verificação factual direcionada — 06/12/2026

Base: dc9f1b1ce40b12d89adcf6405a2b82e6b1b3864f. Quatro cópias editoriais de transcrições, três grupos de capítulos. Fontes originais intactas. Não é inventário exaustivo.

| ID | Seção do original | Achado e consequência | Fonte / evidência |
|---|---|---|---|
| PE-01 | Registry e estrutura de pastas | Registro podia declarar ID/versão distintos do conteúdo e resolver caminho externo. Corrigido no registry e na aula. | Python pathlib e testes locais |
| PE-02 | Query2Doc | Não se limita a busca léxica. | [Wang et al.](https://aclanthology.org/2023.emnlp-main.585/) |
| PE-03 | Hyde vs Query2Doc | Documento hipotético não é fonte de verdade. | [Gao et al.](https://aclanthology.org/2023.acl-long.99/) |
| PE-04 | ITER-RETGEN | Refinamento isolado não reproduz recuperação e geração iterativas do artigo. | [Shao et al.](https://aclanthology.org/2023.findings-emnlp.620/) |
| PE-05 | Métricas e tipos de avaliação | Agregação exige dados completos e erros separados. | [LangSmith](https://docs.langchain.com/langsmith/evaluation-types) |
| PE-06 | Calculando as métricas | zip trunca, IDs podem divergir, Run não é dict; contagem é microagregada de conjuntos. Corrigido helper. | Python zip e regressão |
| PE-07 | F1 | Baixo F1 não implica desequilíbrio. Passagem numérica 0,61 e 0,07 não resulta em 0,65; áudio ausente. | Fórmula e [scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html) |
| PE-08 | Entendendo Pairwise Evaluator vs Evaluation | Juízo inválido não é empate. Corrigido parser da decisão. | Contrato do prompt e regressão |

## Testes executados

Python 3.13.5, PyYAML 6.0.3. Antes: 6/18 passam, 12 falham. Depois: 18/18 passam em tests/test_factual_regressions.py. Suíte estática existente de registry: 8/8. Stubs de SDK/modelo; nenhuma chamada remota, sem uso de credenciais. Blobs de origem conferidos contra arquivos locais normalizados LF. Blobs corrigidos e suíte conferidos contra os testados localmente:

- 7-evaluation/2-precision/metrics.py: 615a0fdec4a2d18738006bba34e2bc81addeaf93
- 7-evaluation/3-pairwise/pairwise_helpers.py: 6e4d03d83ce96d3afba6b72803451a3b543d9e14
- 5-gerenciamento-e-versionamento-de-prompts/src/prompt_registry.py: 1844192404c61c45b9582c4f9da239a3764b46a6
- tests/test_factual_regressions.py: 41d97d8445f4d31d32c1d7bb887d015f0e8812ac

O teste de pareamento por ID rejeita divergência; não demonstra cobertura de runs ausentes em ambas as listas, nem comportamento de repetição do SDK. Validação de schema completo, critérios de juiz, versões fixadas dos prompts remotos, 4-pairwise-doc e demais integrações permanecem pendentes. Não houve avaliação independente ou auditoria integral de todas as afirmações. Não inventar números pretendidos na transcrição.

## Experimento de recuperação (incremento)

Python 3.13.5: `python 6-prompt-enriquecido/4-retrieval-comparison.py`, cinco testes aprovados. Blob 9c2f7380af1a87536662ed866e5de1f9d235d92f corresponde ao arquivo executado. Corpus e expansão sintéticos; ranking lexical por sobreposição de termos; recall@1 0→1 (expansão útil), 1→0 (desvio). Não reproduz os artigos ou mede desempenho real de LLM, BM25 ou embeddings.


## Incremento: capítulos 1–4 (06/12/2026)

Verificação direcionada, não inventário integral. Quatro transcrições Markdown anotadas e uma aula de origem HTML com notas ancoradas por timestamp no texto principal. SHA da fonte 59e7b38576dec12b35feeabd3ec40b2da99b89d1. Originais intactos.

| ID | Capítulo / proposição | Evidência e consequência |
|---|---|---|
| PE-09 | 1-tipos-de-prompts: Conceitos básicos de Chain of Thought | Explicação produzida não é trilha causal garantida do raciocínio interno. A pesquisa de Turpin et al. demonstra explicações não fiéis. Para modelos de raciocínio, a orientação atual da OpenAI desaconselha pedir CoT explicitamente. [Pesquisa](https://proceedings.neurips.cc/paper_files/paper/2023/hash/ed3fea9033a80fea1376299fa7863f4a-Abstract.html); [documentação](https://developers.openai.com/api/docs/guides/reasoning-best-practices). |
| PE-10 | 1-tipos-de-prompts: CoT com Self-consistency | O método publicado amostra múltiplas trajetórias e agrega respostas finais. Três caminhos solicitados em uma resposta não equivalem a amostras separadas; consenso não certifica fatos. [Wang et al.](https://arxiv.org/abs/2203.11171). |
| PE-11 | 1-tipos-de-prompts: Explorando diversos caminhos com Tree of Thought | Distinguir geração de alternativas em uma chamada e busca de estados com avaliação, exploração e retrocesso do método original. [Yao et al.](https://arxiv.org/abs/2305.10601). |
| PE-12 | 1-tipos-de-prompts: Skeleton of Thought e resultados incríveis | SoT original inclui expansão paralela dos pontos; outline por si só não demonstra economia de latência. [Ning et al.](https://arxiv.org/abs/2307.15337). |
| PE-13 | 1-tipos-de-prompts: Conceitos básicos do ReAct | ReAct depende de ações e observações provenientes do ambiente. Um texto com esses rótulos sem execução não fornece evidência de ação. [Yao et al.](https://arxiv.org/abs/2210.03629). |
| PE-14 | 2-conceitos-importantes: Context Window vs memória, custo e latência | Não inferir custo quadrático de geração a partir de atenção densa: KV cache e arquitetura alteram trabalho efetivo. Estimativas por palavras não são tokens medidos. Janela e limite de saída são distintos; consulte especificação do modelo e contabilize a saída. |
| PE-15 | 2-conceitos-importantes: Prompt Caching | Prefixo recorrente é candidato a cache, sujeito a elegibilidade, retenção e disponibilidade do provedor. Não é cache de respostas nem economia garantida. [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching). |
| PE-16 | 2-conceitos-importantes: Batch Prompting | Agrupar itens no prompt difere da Batch API assíncrona. [OpenAI](https://developers.openai.com/api/docs/guides/batch). A identidade, completude e esquema de cada resultado devem ser validados; JSONL e IDs solicitados no prompt não garantem isso. |
| PE-17 | 3-estrutura-basica-dos-prompts: Uma simples correção de Bug | Solicitar versão mais recente no prompt não garante dependência correta nem compatibilidade. Confira documentação, versão instalada, lockfile e testes. A afirmação de resolver 100% não deve ser entendida como garantia. |
| PE-18 | 3-estrutura-basica-dos-prompts: System vs User Prompt | A separação de papéis melhora organização; não torna a aplicação imune a injeção. Na OpenAI, developer tem autoridade acima de user, e dados recuperados não têm autoridade própria. Valide autorização de ferramentas em código e mantenha dados não confiáveis fora das instruções privilegiadas. [Model Spec](https://model-spec.openai.com/); [Guardrails](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals). |
| PE-19 | 4-prompts-e-workflow-de-agentes: Visão geral do workflow de um projeto | Contexto separado depende do runtime; não implica isolamento de filesystem, rede, credenciais ou permissões. O Claude Code documenta subagentes com contexto próprio, mas operações de escrita precisam de escopos e controles explícitos. [Claude Code](https://code.claude.com/docs/en/how-claude-code-works). |
| PE-20 | 4-prompts-e-workflow-de-agentes: Workflow Specification Prompt | Cobertura de todos os componentes listados não comprova completude do inventário inicial. Valide o conjunto esperado, resultados, hashes, dependências e falhas; não confunda execução de agente com tarefa aceita. |
| PE-21 | 4-prompts-e-workflow-de-agentes: Role Specification como Orquestrador | Manifesto é registro de estado operacional, não fonte de verdade sobre o código ou resultado do teste. Reconciliar status com artefatos; evitar escritas concorrentes e estados parcialmente registrados. |
| PE-22 | 4.1: 35:56–36:08 | Manifesto não garante retomada; reconciliar estado, artefatos e efeitos. |
| PE-23 | 4.1: 45:59 | Limite de iterações não implica aprovação; script verifica cabeçalhos, não veracidade. |
| PE-24 | 4.1: 52:06–52:59 | Disponibilidade de subagentes depende do runtime e versão; não confirmar estado atual de Gemini/Copilot sem fonte. |

Regressão de batch prompting: Python 3.13.5, teste `python 2-conceitos-importantes/examples/test_batch_results.py` na raiz. Baseline 0/9 (inclui ausência de confirmação positiva); após correção 9/9. Mock somente da fronteira do modelo e helpers de impressão/estimativa, script real executado via runpy. Blob original cdf27817268c734c41cf447e93fe4fea2ade6db4; script e suíte publicados coincidem com hashes testados: 815423e5fc26405043ba0b5db4082d6eb0a38a9c, d7f3861826377b059e837db432a73496d4286590. Validação estrutural não certifica conteúdo, segurança ou operação autorizada. Sem chamadas remotas. As notas sobre atenção densa e contexto não são medição de desempenho. Aulas e scripts adicionais permanecem sujeitos a verificação integral e parecer independente.

## Incremento: evaluation comparativa

[Registro detalhado](factual-review-evaluation-comparativa.md): 14 proposições em 12 seções, correção efetiva do helper e rubrica; 19/19 regressões offline. Não é revisão integral ou integração LangSmith.

## Incremento: fundamentos de evaluation

[Registro detalhado](factual-review-evaluation-basica.md): revisão direcionada, 18/18 regressões offline de schema; integração, upload seguro e dependências fixadas pendentes.

## Incremento: segurança de upload

[Contrato e evidência](factual-review-dataset-upload.md): 22/22 regressões offline, pré-validação e criação sem substituição automática. Concorrência, falhas parciais, reset e integração permanecem pendentes.

## Incremento: proteção de reset

[Contrato e evidência](factual-review-dataset-reset.md): 10/10 testes offline; dry-run padrão, confirmação nome/UUID, nenhum prompt deletado implicitamente. Integração e recuperação pendentes.

## Incremento: contratos de evaluation Langfuse

[Registro e evidência](factual-review-langfuse-evaluation.md): 30/30 testes novos, 19/19 anteriores reexecutados. Corrige score recall-only, juiz inválido e conversão de prompt; compartilhamento de rubrica entre plataformas. Integrações, proveniência de prompts remotos e avaliação independente pendentes.
