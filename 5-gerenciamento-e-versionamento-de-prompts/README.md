# Capítulo 5: Gerenciamento e Versionamento de Prompts

Este capítulo discute prompt como ativo versionável de engenharia. Ele é importante porque conecta autoria de prompts, registry local, testes, colaboração em equipe e integração com plataforma externa.

## Estrutura da pasta

| Caminho | Papel |
| --- | --- |
| `gerenciamento-e-versionamento-de-prompts.md` | material principal do capítulo |
| `5. Transcript - Gestão e versionamento de prompt.md` | transcrição preservada para consulta e auditoria |
| `history.md` | memória editorial, contexto removido e decisões de organização |
| `src/` | implementação dos agentes e utilitários de registry/LangSmith |
| `prompts/` | prompts versionados e registry YAML |
| `tests/` | validação automatizada dos prompts |
| `AGENTS.md` | orientações curtas para agentes |

## O que estudar aqui

O capítulo aprofunda:

- diferença entre prompts de produtividade e prompts de produção;
- versionamento com Git;
- organização de repositório de prompts;
- documentação, categorização e links simbólicos para prompts de uso geral;
- registry local com YAML;
- testes e validação;
- push e pull de prompts com LangSmith.
- diferença entre `prompt tags`, tags de commit e versões efetivamente recuperáveis.
- cache e separação de responsabilidades quando a aplicação consome prompts externos.

Para a explicação completa, leia `gerenciamento-e-versionamento-de-prompts.md`.

## Como executar (da raiz do módulo)

Validação local, sem chave de API nem chamadas de modelo:

```powershell
python -m pytest -q 5-gerenciamento-e-versionamento-de-prompts/tests
```

Use ambiente virtual e dependências da raiz (`requirements.txt` e `.env.example`); não sobrescreva um arquivo .env existente. Os scripts em src são demonstrações de inferência (podem ter custo) ou publicação externa (push altera o serviço remoto). Não execute sem credenciais apropriadas, consentimento e destino conferido. O script de PR gera texto, não cria PR. A configuração atual do modelo nos scripts é explícita, não derivada do registry. O pull com :dev usa alias mutável; para reprodução use commit hash conferido. Consulte a documentação da versão instalada para LANGSMITH_API_KEY e configuração de endpoint/workspace.

## Importância do capítulo

Este é o capítulo que transforma prompt em artefato com ciclo de vida. Sem ele, o curso explicaria como escrever prompts, mas não como manter, testar e promover versões de forma disciplinada.
