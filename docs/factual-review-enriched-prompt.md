# Revisão factual: enriquecimento de prompts

Incremento 83, 2026-12-07. Original imutável: `6-prompt-enriquecido/6. Transcript - Query reformulation e prompt enrichment.md`, blob `d5ff48fbfd02ae3a07cc08bda0b652129e65f5f7`, 71.399 bytes. Leitura das dez seções e confronto com material principal e cinco scripts. Os grupos abaixo não equivalem a verificação independente de toda proposição ou da fidelidade ao áudio.

| Seção e intervalo | Grupos de afirmações e tratamento |
|---|---|
| Introdução 00:00–02:09 | Ambiguidade/retrabalho; custo de repetição; reescrita versus retrieval; economia é hipótese a medir. |
| Necessidades 00:25–05:07 | Inferência de intenção; mudança Python/Go/REST/CRUD; controle de formato não prova schema; falsa premissa Python 2012 exige verificação. |
| Necessidades 05:30–09:45 | Sinônimos e recuperação; risco de desvio; contexto pessoal autorizado e relevante; memória/reformulação não significam treinamento. |
| Fluxo básico 00:01–05:26 | Dois modelos como opção; custo e latência não universais; regras/cache com escopo e expiração; métricas ponta a ponta; interceptação de segurança separada. |
| Query2Doc 00:24–06:19 | Pseudo-documento; BM25/Lucene e não contagem simples; few-shot e retrieval esparso/denso; neutralidade não obrigatória; evidência é o documento verificado, não o gerado. |
| HyDE 00:00–11:14 | Encoder de documentos hipotéticos; concatenação não obrigatória; significado de zero-shot; diferenças entre prompts didáticos; relevância não implica verdade, risco de desvio. |
| ITER-RETGEN 00:11–05:24 | Alternância recuperação/geração no artigo; marcadores e quatro prompts são adaptação; expansão não prova qualidade. |
| Resposta simples 01:22–03:39 | Modelo configurado gpt-4o-mini; temperatura não garante criatividade; uma chamada sem streaming; caracteres não são tokens. |
| Prática ITER parte 1 00:55–06:42 | Quatro prompts; cinco marcadores são instrução, não limite garantido; geração de sugestões não é consulta externa; preservar lacunas sem evidência. |
| Prática ITER parte 2 00:37–10:41 | Limite e argumento legado; preview de dez não restringe saída do modelo; piora conta como ausência de progresso; versão desatualizada admitida; zero lacunas não valida; razão rascunho/pergunta não mede ganho sobre baseline. |
| Enriquecimento prático 01:17–18:13 | Seis campos configuráveis; schema não verifica fatos; confirmação independente; limite e saída parcial; is_complex não controla execução; 80% de cobertura é exemplo de requisito; não executa revisão; preservar intenção e autorização. |

## Fontes primárias

- Wang et al., Query2doc: https://aclanthology.org/2023.emnlp-main.585/
- Gao et al., HyDE: https://aclanthology.org/2023.acl-long.99/
- Shao et al., ITER-RETGEN: https://aclanthology.org/2023.findings-emnlp.620/
- Pydantic strict mode: https://docs.pydantic.dev/latest/concepts/strict_mode/
- Python JSON decoder: https://docs.python.org/3/library/json.html
- LangChain JsonOutputParser: https://reference.langchain.com/python/langchain-core/output_parsers/json/JsonOutputParser

## Evidência

Baseline: 1-ITER_RETGEN.py `1d5adfcab5315493cac0273cdb7d21ccf0784891`; 2-query-enrichment.py `b44b73b468eba6abd6ea0e885f98cade5b90648c`. Ambos conferidos por hash. Suite: `c008d41b2de8c84d924e271504576e4025c423f3`. Red: 11 falhas, 1 controle aprovado. Green: 12/12. Candidatos verificados por hash: `8c2818fed20a5cd87ce3e44788c2eb3b8fee5bf3` e `f37609de1886315b805ef3769557f66dc7472ecc`. Python 3.13.5; Pydantic 2.13.5. A suíte substitui LangChain, dotenv e modelo por doubles e executa a lógica real; não verifica integração com SDK/API, fidelidade da reescrita ou exatidão factual. Cinco cenários lexicais do incremento anterior preservados, não contados novamente. Sem chamadas pagas.

Decisão conservadora: exigir confirmação explícita por campo, inclusive informações presentes na pergunta inicial. Não alterar critérios históricos nem o original. Nenhuma aprovação independente. Integração real e checagem de todas as proposições e referências de versão continuam pendentes.
