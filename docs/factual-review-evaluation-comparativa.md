# Revisão factual direcionada: evaluation comparativa

06/12/2026. Original preservado, blob 22f43c858dd2710699b79a0b9967294554317bda; 14 proposições selecionadas em 12 seções. Não é cobertura exaustiva. Fontes: [scikit-learn precision/recall/F1](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html), [LangSmith tipos de avaliação](https://docs.langchain.com/langsmith/evaluation-types), [Zheng et al. LLM-as-Judge](https://arxiv.org/abs/2306.05685). Dependências do curso: langsmith 0.4.32, langchain 0.3.27, openai 2.1.0; docs atuais não comprovam integração histórica.

| Seção | Âncora original | Resultado | Correção |
|---|---|---|---|
| 1 | a precisão dele provavelmente diminuiu bastante | CORREÇÃO | Se detectou 5 de 10 bugs reais e nenhum falso positivo, precisão = 1 e recall = 0,5; a quantidade omitida sozinha não reduz precisão. |
| 2 | quanto maior o recall | QUALIFICAÇÃO | Recall mede cobertura dos positivos; aumentar recall pode elevar falsos positivos, e custo de erro depende do caso. |
| 3 | dividido por 0,61 mais 0,07 | CORREÇÃO | 0,61 e 0,07 geram F1 ≈ 0,1256; 0,61 e 0,7 geram ≈ 0,6519. Não reconstruir áudio. |
| 4 | se tem o F1 baixo, é que ele tem um desequilíbrio | CORREÇÃO | P=R=0,1 produz F1=0,1 sem desequilíbrio. F1 mede média harmônica, não dispersão. |
| 5 | esse cara tem a intenção de ter um recall mais alto | CORREÇÃO | O prompt conservador visa precision, não recall; agressivo visa recall. Não garantir que a intenção produz a métrica desejada. |
| 5 | 80% ou mais de confiança | QUALIFICAÇÃO | Confiança solicitada no prompt não é probabilidade calibrada. Medir empiricamente no conjunto separado. |
| 6 | se não for, dá 0 aqui para eles | QUALIFICAÇÃO | Denominador zero exige política explícita; zero é convenção do helper, não definição matemática. Conjuntos tipo/severidade colapsam ocorrências repetidas; microagregação não mede localização ou correção factual. |
| 7 | a gente pegou praticamente todos os bugs que tinham | CORREÇÃO | Precision 1, recall 0,13 indica poucos positivos de referência encontrados e nenhum falso positivo nas categorias contadas, não alta cobertura com muitos falsos positivos. F1 ~0,230; valores arredondados e tela indisponível. |
| 8 | são três requisições | QUALIFICAÇÃO | Três chamadas por par é esquema mínimo de duas gerações e um julgamento, sem repetição, retries ou outros evaluators. A/B online difere de pairwise offline. |
| 9 | a resposta vai poder ser A, B ou empate | CONFIRMADO COM QUALIFICAÇÃO | Empate válido distinto de erro de parse, falha do modelo ou dados ausentes. |
| 10 | dando um pull prompt | QUALIFICAÇÃO | Nome mutável não fixa versão. Registrar commit do prompt, dataset, modelo e parâmetros; mesma entrada não garante mesma execução. |
| 11 | o A tem que ganhar com uma vantagem maior | QUALIFICAÇÃO | Hipótese a testar, não resultado garantido. Selecionar versão por conjunto de desenvolvimento e medir em holdout; registrar erros e vieses. |
| 12 | somando pontos, para ver quem vai ganhar | CORREÇÃO | Rubrica original soma cinco notas 0–10 mas também menciona peso maior e desempate contraditório. Fixado contrato não ponderado, diferença absoluta <5 empate; >=5 vencedor por soma. |
| 12 | ele vai justificar | QUALIFICAÇÃO | Justificativa gerada é explicação auditável como texto, não trilha causal ou prova de verdade. Julgamento pode sofrer viés de posição, verbosidade e autopreferência. |

## Código e evidência

Helper original c0a1beb10695d6e4020a0d99046db6added84843: retorno desconhecido e JSON inválido podiam virar empate ou vitória; não validava IDs, falhas, cinco dimensões, totais ou referência. YAML original b94e30692a8a359a069aa9a3954d1134f9eab71b misturava soma, pesos e desempate. README descrevia seis critérios diferentes dos sete reais do doc_evaluators.py (1afd214d740845d5cff2b2c3355fc94b0c7c4141). Dataset 33466d8f7a4a0addc40281b271051a1f88070bf0 contém um item com mapa de arquivos. Regra editorial escolhida: pesos iguais, inteiros 0–10, diferença absoluta <5 empate, >=5 vencedor; sem desempate por justificativa. Não alterar critérios de entrega dos desafios.

Python 3.13.5, unittest: baseline final 3/19 métodos passam, 16 falham (20 falhas incluindo subtestes); versão intermediária 18/19 (mapa de arquivos não suportado); corrigida 19/19. Hash do helper original local conferido; blobs corrigidos e teste conferidos: ed78d63754ff5edeeac28c60ebdd32957a307191 e e0de525ecd7c5d436e01d63e0d83292665723674. Stubs de SDK, cliente/modelo e parser legado (json.loads no lugar do helper permissivo real; comportamento exato de erro do parser antigo não certificado). Novo helper usa JSON estrito local. Sem SDK real, chamadas, avaliação de viés, integração LangSmith ou avaliação independente. Não afirmar qualidade factual com base na consistência da rubrica. Política de pesos não é requisito de desafio. Justificativas são texto não confiável, não prova de raciocínio interno.
