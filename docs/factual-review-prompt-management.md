# Revisão factual: gerenciamento e versionamento de prompts (incremento 90)

07/12/2026. Base 0e1fca073449a1484d28925dd9b5c93e1cda12df. Original 5-gerenciamento-e-versionamento-de-prompts/5. Transcript - Gestão e versionamento de prompt.md, blob d34d3e3fd7ea96a3ee8aba6a3461500f049d8260, 88.173 bytes. 17 seções, 34 grupos lidos; comparação com registry, três versões históricas, fixtures, cinco scripts e testes. Não inventário atômico nem parecer independente.

| Grupo | Seção / âncora | Conclusão |
|---|---|---|
| PM-01 | Versionamento de prompts 00:01–00:48 | Separar produtividade e comportamento da aplicação; prompt é artefato versionável. |
| PM-02 | Versionamento de prompts 00:48–01:17 | Revisão e promoção dependem do risco. |
| PM-03 | Prompts para produtividade em equipe 00:21–02:32 | Trabalho colaborativo com review e casos representativos. |
| PM-04 | Prompts para produtividade em equipe 02:52–04:24 | Avaliação não é garantia universal de produtividade. |
| PM-05 | Gestão e controle de versão 00:00–03:09 | Links simbólicos não são sandbox; gitignore não remove rastreamento. |
| PM-06 | Gestão e controle de versão 03:26–06:35 | Escopo, destino e descoberta de instruções variam por ferramenta. |
| PM-07 | Documentação e categorização 00:30–03:12 | Índice, finalidade e contrato de uso. |
| PM-08 | Documentação e categorização 03:41–09:45 | Categorias úteis; ganhos percentuais narrados não são benchmark. |
| PM-09 | Prompts utilizados por projetos de IA 00:01–05:32 | SemVer exige contrato; não reescrever release. |
| PM-10 | Prompts utilizados por projetos de IA 05:58–10:28 | Separar políticas de runtime, versão e qualidade. |
| PM-11 | Registry e estrutura de pastas 00:23–02:21 | Registro resolve ID/caminho/versão; validar consistência. |
| PM-12 | Registry e estrutura de pastas 02:41–04:07 | Metadado model não controla os scripts atuais. |
| PM-13 | Visão geral com prompt.yaml 00:01–01:32 | _type: prompt é convenção do exemplo LangChain. |
| PM-14 | Visão geral com prompt.yaml 02:02–03:35 | Template deve ter placeholders e variáveis coerentes. |
| PM-15 | Executando testes automatizados 00:45–03:47 | Validação estrutural não mede modelo. |
| PM-16 | Executando testes automatizados 04:15–08:39 | Corrigir falhas silenciosas de fixtures, entradas e placeholders. |
| PM-17 | Exemplo prático com Agent Code Reviewer 00:30–02:31 | Revisão proposta não é autoridade de aprovação. |
| PM-18 | Exemplo prático com Agent Code Reviewer 02:52–04:34 | Inferência externa e dados reais exigem controle; não testada. |
| PM-19 | Exemplo com PR e outras considerações 00:01–01:43 | Descrição de PR, não criação de PR. |
| PM-20 | Exemplo com PR e outras considerações 02:10–03:05 | Incompatibilidade v1.0.1 corrigida em v1.0.2 candidata. |
| PM-21 | Soluções de terceiros para gestão 00:28–03:15 | Separação de autoria e consumo; controle de acesso. |
| PM-22 | Soluções de terceiros para gestão 03:42–06:54 | Plataforma não substitui contratos e avaliação. |
| PM-23 | Langsmith Prompt Hub 00:01–02:31 | Catálogo público/privado; verificar origem e acesso. |
| PM-24 | Langsmith Prompt Hub 02:59–04:08 | Não executar manifestos/configurações públicas sem revisão. |
| PM-25 | Entendendo Langsmith 00:01–01:30 | Recursos e UI dependem de versão/plano. |
| PM-26 | Entendendo Langsmith 01:51–02:36 | Telemetria minimizada e políticas de retenção. |
| PM-27 | Criando prompt via interface 00:01–02:44 | Registro de prompt e autorização de autoria. |
| PM-28 | Criando prompt via interface 03:12–06:50 | Tela e métricas históricas não comprovam versão atual. |
| PM-29 | Fazendo push de um prompt 00:31–03:39 | Push altera serviço remoto; exige autorização. |
| PM-30 | Fazendo push de um prompt 04:04–07:28 | Deduplicação depende do serviço; preservar identidade retornada. |
| PM-31 | Fazendo pull e controle de versão 00:28–03:35 | Tags de prompt vs commit tags; aliases mutáveis. |
| PM-32 | Fazendo pull e controle de versão 04:02–07:22 | Fixar commit hash e resolver cache/rollback por revisão. |
| PM-33 | Concluindo 00:10–01:37 | Separar curadoria de responsabilidade técnica. |
| PM-34 | Concluindo 02:00–03:06 | Rollout exige avaliação representativa e revisão independente. |

## Fontes primárias

- https://semver.org/ (contrato público e imutabilidade de releases)
- https://docs.python.org/3/library/string.html#format-string-syntax (Formatter, campos e escapes)
- https://reference.langchain.com/python/langsmith/client/ (pull/push, versão, parâmetros e confiança)
- https://docs.langchain.com/langsmith/manage-prompts (gestão de prompts e commits)
- https://git-scm.com/docs/gitignore (arquivos já rastreados)

## Regressão verificável

Python 3.13.5 / PyYAML 6.0.3 / pytest 9.0.2. Baselines exatos: registry.py 1844192404c61c45b9582c4f9da239a3764b46a6, registry.yaml f85a23a6caf66f52a58c1d26ca7b5349e407b184, template PR v1.0.1 e0930dc7ae42c6febbbde5fe871bfb3111ebdde2, template reviewer 2c96c4e4d3cf1b5cfec378d5dc0b8cd7338fd38b, test_prompts.py f318aac26d611f525e118e86f427907032a2b8b9. Teste de registry RED 1/13 (12 falhas), GREEN 13/13; runner estático RED 1/9 (8 falhas), GREEN 9/9. Com fixtures históricas conferidas por SHA, conjunto dos três arquivos: 30/30. Comando da raiz: python -m pytest -q 5-gerenciamento-e-versionamento-de-prompts/tests. 20 novos casos com falhas reproduzidas e corrigidas; dois controles não recontados; oito funções legadas não recontadas. Total curricular 893.

Escopo: validação offline, sem LangChain/LangSmith SDK instalado ou modelo, sem deploy, sem chamadas pagas e sem publicação externa. Defaults explícitos do runner espelham dataclasses atuais, não contrato genérico; futura alteração requer sincronização. Não se executou suíte raiz inteira neste incremento. Não se alterou texto histórico ou versões antigas. v1.0.2 é candidata local exclusivamente, não release aprovado. Validação de confiança, execução concorrente/TOCTOU, API, cache, avaliação semântica, áudio e parecer independente pendentes. Divergência de modelo nos scripts documentada, não alterada sem avaliação. Testes estáticos não são prova de qualidade de LLM.
