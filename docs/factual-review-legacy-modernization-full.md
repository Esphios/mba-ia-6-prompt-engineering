# Revisão factual integral: exploração e modernização de legados (4.1)

- Incremento 106, 07/12/2026. Fonte original: Transcript - Exploração e Workflow para Modernização de Legados.html, blob 738ac077782d5de61977de3272707740ac15f6da, 158180 bytes. Lido o texto exposto pelo conector (2256 linhas, 00:00–02:27:59), inclusive Q&A; não é validação do áudio, HTML visual ou projeto privado original.
- Subaula distinta da transcrição Markdown de 4.0. Original preservado; complementos registrados aqui, no guia e nos exemplos. Os exemplos CRM são fictícios.
- READ_AND_GROUPED não é aprovação independente nem inventário atômico exaustivo.

| Âncora aproximada | Revisão / evidência necessária |
| --- | --- |
| 03:46–09:33 | Project State orienta priorização, mas não garante visão completa. Seis fases são heurística. Monolito pode ter múltiplas bases; autonomia de dados é propriedade de contratos e ownership, não necessariamente instância física por serviço. Coexistência com base compartilhada exige compatibilidade, migração/backfill, reconciliação, rollback e decommission gates. Microserviços não são destino obrigatório. |
| 11:46–20:16 | Context window e máximo de saída são limites distintos e específicos de modelo/host. Ambiguidade não cresce necessariamente de forma monotônica; workflow explícito não garante consistência nem qualidade. Identificar escopo, versão e desconhecidos. |
| 22:29–31:58 | Prompt mais tools é descrição simplificada. Especialização não garante ganho ou equivalência manual/automática. Contextos de subagentes e estado compartilhado variam conforme framework; isolamento de contexto não é sandbox nem autorização. |
| 32:28–37:48 | Manifesto não restaura contexto nem desfaz efeito externo. Exigir run ID, commit, estados, artefato verificável, escritor único ou coordenação, persistência atômica, revalidação e reconciliação de efeitos. |
| 39:07–46:25 | Cobertura exige identidade exata do inventário sem duplicatas; quantidade de relatórios não prova completude. Paralelismo limitado por dependências, capacidade e orçamento. Revisão que esgota orçamento com pendências deve terminar incompleta. Revisor independente não é autor revisando a si mesmo. |
| 47:12–55:44 | Três estruturas de prompt são padrões de trabalho, não garantias. Permissões impostas em runtime. Gemini CLI documenta subagentes atualmente; indisponibilidade narrada é histórica. |
| 56:42–01:10:54 | Amostragem produz hipóteses, não certifica inventário completo ou ausência de risco. Validar relatórios contra fontes; definir unidade/direção do acoplamento e fronteira externa. SPOF exige topologia, dependências e redundância observáveis. Consentimento para enviar código. |
| 01:11:26–01:14:32 | Pandas crítico, versões ADK 1.0/1.13 e demais números são relatos históricos não confirmáveis aqui. Vulnerabilidade exige identidade, versão resolvida/transitiva, advisory e condições de exploração; latest não implica correção. |
| 01:15:16–01:25:18 | Regra inferida não é regra confirmada; citar arquivo, linha e commit, consultar especialistas. Não encontrar testes na pasta não significa inexistência; cobertura exige execução, configuração e denominador. C4 tem níveis contexto, containers, componentes e código; não exige todos os diagramas. CRM privado não reproduzido. |
| 01:26:11–01:42:58 | Distinguir coordenação e registro operacional. Argumentos de diretório/ignore e palavras de esforço não garantem segurança ou completude. Validar IDs e caminhos, existência, conteúdo e contenção; evitar traversal, symlinks não autorizados, segredos e ferramentas com efeitos desnecessários. |
| 01:43:31–01:52:18 | Preservar evidências anteriores, não apagar pasta automaticamente. Duração, preços e limites são históricos, não promessa atual. Subagentes podem perder qualidade e exceder orçamento; allowlist não substitui sandbox e autorização de efeitos. |
| 01:54:36–02:00:41 | Iterar prompts com casos de teste e condições negativas; não substituir validação executável por instrução. Agente/subagente e modo agente têm semânticas de produto/versão distintas. |
| 02:01:29–02:04:26 | Correta a recomendação de combinar análise estática e agentes, não reinventar SonarQube via prompt. Scanner autorizado, registrar versão, regras, commit, escopo, resultados e gate real; issue detectada não é cobertura total. |
| 02:05:19–02:07:43 | Contexto separado não garante ausência de gargalo de memória ou limites de concorrência. Usar fila/batches, deadlines, checkpoints e medição; distinguir recursos locais, janela e quotas remotas. |
| 02:08:02–02:11:54 | Diff incremental ajuda, mas pode não mostrar mudanças em configuração, dependências, geração, runtime ou arquivos não rastreados. Definir base/head e reconciliar docs. Conventional Commits é convenção de mensagem, não prova de alteração correta; commit/push exigem escopo autorizado. |
| 02:12:10–02:13:57 | Afirmação absoluta de janela única/ausência de subagentes Gemini CLI desatualizada; documentação oficial descreve subagentes locais e remotos. MCP não determina por si só como serviço remoto mantém contexto. |
| 02:14:25–02:17:17 | Avaliação não é apenas repetir prompt; definir dataset, oráculo, versões, parâmetros, critérios de negócio, adversariais e variabilidade. Métricas binárias/judge conforme tarefa, não prova universal. Não reconstruir nomes ambíguos sem áudio. |
| 02:17:25–02:21:55 | Comparações Claude Code/Codex/Gemini/Cursor são opiniões históricas, não benchmark controlado. Capacidades evoluem; testar versão/configuração reais. Preços e superioridade não atualizados como ranking. |
| 02:22:16–02:25:05 | n8n possui histórico de execuções; retenção e auditabilidade ponta a ponta exigem configuração e controles. Não declarar impossibilidade de orquestrar agentes nem equivalência com tools de coding host. Grafos/checkpoints não tornam LLM determinístico. |
| 02:25:12–02:27:59 | Prompts são parte da engenharia; qualidade depende também de código, ferramentas, dados, políticas, avaliação, execução e observabilidade. |

## Referências primárias (consulta 07/12/2026)

- [AWS: Strangler fig](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/strangler-fig.html), [persistência](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/faq.html) e [branch by abstraction](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-decomposing-monoliths/branch-by-abstraction.html).
- [Gemini CLI subagents](https://geminicli.com/docs/core/subagents/), [policy engine](https://geminicli.com/docs/core/policy-engine/), [OpenAI multi-agent API](https://developers.openai.com/api/docs/guides/responses-multi-agent) (contrato API, não prova de execução da CLI); revisão do guia Codex no incremento 99.
- [C4](https://c4model.com/) e [n8n executions](https://docs.n8n.io/workflows/executions/all-executions/).

## Confronto com exemplos executáveis

1. Architecture prompt: auditoria por substrings e flag de papéis mede presença de critérios, não factualidade, resultado ou causalidade. Resposta opcional LLM não é avaliação independente.
2. Artifact builder: fixture fixa, relatórios/riscos parcialmente hardcoded, diretório reutilizado, paths dependentes do host, status e quantidade não comprovam identidade, hashes, retomada, concorrência ou conteúdo. Validação final 7/7 específica da fixture. Não apresentar como orquestrador de produção.
3. Priority score: pesos e recomendações são heurística sintética, não probabilidade ou ordem de migração validada. Ca/Ce dependem de unidade e arestas únicas; duplicatas, nomes desconhecidos e inputs fora do domínio não são validados. Não usar ranking real sem validar grafo, ranges, evidências e critérios.
4. Bounded review: corrigido gate que aceitava menções inline, títulos prefixados, corpos vazios, duplicatas e títulos em code fences; pendência agora retorna SystemExit antes da revisão opcional. Formato didático H2 exato e texto não vazio, não parser Markdown geral, sem verificação de fatos, placeholders, provenance ou independência. Seção ambígua permanece pendência.
5. Utils e README: execução opcional consome API se habilitada (incluindo .env carregado); teste usou stub offline explícito. Scripts escrevem arquivos, podem manter restos anteriores.

## Regressão reproduzida

Python 3.13.5; baseline integral conferido por git hash-object 4c40c8a50777a408f978f9f4254d21c3c3c303af; candidato e49e58e73c49ebb5c5b76ee40ae65b064e7c2b4b; suíte 7dcf2a6d14be9c7cff46dbcfc94dfb2dda5a7680. RED 2/8, GREEN 8/8, seis falhas reproduzidas corrigidas; dois controles excluídos do acumulado. Utils substituído por stub local de I/O e apresentação, LLM mockado; teste executa evaluate e main reais, não integração do SDK. Relatório incompleto preservado. Nenhuma chamada externa, mudança de código privado ou aprovação independente.
