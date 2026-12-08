# Revisão factual: prompts e workflows de agentes

07/12/2026, incremento 99. Original 4. Transcript - Prompt para execução de agentes workflows.md, blob 6756321f7770a07a2ebf44c0e60abee328395f1b, 129847 bytes. 11 seções lidas; quatro definições de agentes, comando e dois guias reconciliados. Subaula HTML 4.1 é unidade separada. Áudio, telas e relatórios históricos não recuperados; sem execução de agentes ou parecer independente.

| Seção/âncora | Grupo de proposições, consequência e correção |
|---|---|
| 1 · 00:01–01:39 | Taxonomia e clareza são heurísticas, não garantias de segurança ou qualidade; testar casos representativos. |
| 2 · 02:32–04:25; 13:10–19:16 | CVE significa Common Vulnerabilities and Exposures. Inventário direto exclui riscos transitivos; separar versão declarada, resolução e instalação. Sem advisory confirmado, não atribuir CVE/severidade. Um ano sem release não prova abandono. Context7 e Firecrawl recuperam informação, não são autoridade. |
| 3 · 01:11–02:14; 03:17–05:22; 06:52–07:19 | Preferência de idioma e achados históricos não são resultados reproduzidos. Pin direto não fixa toda a árvore. LiteLLM é hipótese de normalização do nome, não validação de vulnerabilidade sem relatório original. |
| 4 · 01:19–08:50 | Claude Code usa .claude/agents/ e YAML; exemplos não são gatilhos determinísticos. Descrição com dois-pontos seguidos de espaço exige quoting/bloco; três exemplos corrigidos. Codex usa TOML. |
| 5 · 01:15–08:49; 12:22–14:34 | Markdown é instrução interpretada pelo host, não binário. Comandos antigos continuam compatíveis com skills; argumentos em texto não são parser de flags seguro. Esforço/ênfase não garantem cumprimento. Não inferir causa de fallback ou vulnerabilidades históricas. |
| 6 · 00:39–05:00 | Workflow Specification e Role Specification são categorias didáticas. Disponibilidade e efeitos dependem do host, permissões e versão. |
| 7 · 03:12–07:40; 09:40–11:35 | Compactação pode perder detalhe; subagentes normalmente têm contexto próprio, forks podem herdar contexto. Manifesto não é snapshot da memória ou efeitos externos. Fluxo programado pode impor transições sem tornar inferência determinística. Coordenador gera README. |
| 8 · 04:10–08:20; 09:03–09:46; 12:17–15:44; 16:25–20:57 | Janela depende do modelo/host; análise parcial não certifica arquitetura completa. Definir unidade de acoplamento e distinguir arestas observadas/inferidas. Não ler segredos. Dois-pontos em nomes de arquivos são inválidos no Windows. |
| 9 · 01:14–03:31; 05:05–07:33 | Extrair regras com arquivo/linha e escopo; não inferir intenção de negócio como fato. Exemplos de pagamento são fictícios. Cobertura quantitativa exige medição, não apenas testes existentes. |
| 10 · 03:59–06:40; 08:48–09:44; 13:11–16:22; 18:38–20:53 | Barra inicial é identificador relativo à raiz, não caminho absoluto do SO. Orquestrador inicializa, registra serialmente e finaliza. Cobertura por ID; paralelismo limitado, retries finitos e falhas explícitas. Task renomeado Agent em v2.1.63. |
| 11 · 05:27–08:39; 13:17–14:59 | Registro cedo não impede corrida. Escritor único efetivo, serialização, identidade e validação são necessários; diff não é lock. Manifesto é evidência reconciliável, não restauração automática. |

## Referências e limitações

- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents): YAML, descrição, contextos/forks, Task/Agent e alias; seleção probabilística.
- [Claude Code skills](https://code.claude.com/docs/en/skills): comandos legados e disable-model-invocation; não é garantia de permissões.
- [Codex subagents](https://developers.openai.com/codex/subagents): TOML e concorrência; não certifica ferramentas históricas.
- [YAML 1.2.2, plain style](https://yaml.org/spec/1.2.2/#733-plain-style): colon seguido de espaço não permitido em plain scalar; bloco dobrado preserva descrição.
- [CVE Program](https://www.cve.org/), [Debian tracker](https://security-tracker.debian.org/tracker/CVE-2023-1234): ID exemplificado não sustenta alegação sobre lodash. Removida atribuição não verificada; exemplos de versão passaram a ser sintéticos.
- [npm audit](https://docs.npmjs.com/cli/npm-audit/): árvore de dependências e metavulnerabilidades, inventário direto não é auditoria integral.
- [Microsoft Win32 naming](https://learn.microsoft.com/en-us/windows/desktop/fileio/naming-a-file): dois-pontos reservados nos nomes de arquivos.
- Regras de caminho, orçamento, retomada e registro são contratos textuais, não mecanismos executados. Sem prova de confinamento, concorrência, qualidade dos relatórios ou dispatch real.

## Regressão reproduzida
Python 3.13.5, PyYAML 6.0.3. Três casos de prefixo de frontmatter de dependency-auditor, architectural-analyzer e component-deep-analyzer, com a sequência literal Examples: <example>Context: no campo description. RED 0/3 ScannerError; GREEN 3/3 ao usar bloco dobrado (description: >- e linha indentada), com name e conteúdo do prefixo preservados. Teste local de prefixos, não arquivo integral nem parser Claude Code. Verificação por igualdade textual da linha completa da descrição antes/depois no remoto. Três casos com mesma causa; nenhuma simulação de dispatch.

Status PENDING: proposições atômicas, exemplos restantes, renderização, integração e parecer independente ainda requerem verificação.
