# Revisão factual: estrutura básica de prompts

07/12/2026, incremento 80. Base e5cec8fd732107f166124c5b1ef9e6b93a69e833; original `3f1fe81588b60bfa907feb7686faf39ccf04acd1`. Nove seções da transcrição lidas; lição, cinco scripts, helper e guias confrontados. Desenhos citados na narração não disponíveis na transcrição, não inventar conteúdo visual. Comparações de provedores são relatos, não benchmark.

| Grupo / âncora | Conclusão e consequência |
|---|---|
| P01 Estruturação, 00:01–01:47 | METODOLOGIA: estrutura dependente da tarefa; nenhuma receita universal. |
| P02 Bug, 00:17–03:39 | QUALIFICAÇÃO: correção > para >= é caso hipotético com contrato de 18 anos; não prova ausência de regressão. |
| P03 Bug, 03:39–05:37 | QUALIFICAÇÃO: escopo e revisão do diff reduzem ruído; tempo de review narrado é exemplo, não medição. |
| P04 Bug, 05:37–08:00 | RELATO: experiência Sonnet 3/4 e nomes de famílias não estabelece comportamento universal por versão; fixar ID, configuração e regressões. |
| P05 Bug, 08:29–10:10 | CORREÇÃO: limites textuais não são barreira de comportamento ou segurança; ferramentas, permissões e testes precisam impor limites. |
| P06 Lixo, 00:29–04:21 | QUALIFICAÇÃO: falhas de versões, contexto e interrupções podem ter várias causas; não atribuir tudo ao prompt. |
| P07 Lixo, 05:05–07:05 | CORREÇÃO: verificar documentação da versão efetiva, manifesto e lockfile; latest não é garantia e não autoriza upgrade. |
| P08 Lixo, 07:05–09:16 | QUALIFICAÇÃO: tamanho de arquivo é heurística; reconciliar estado ao interromper; não concluir tarefa revogada. |
| P09 Lixo, 09:38–10:50 | QUALIFICAÇÃO: regras versionadas podem ajudar, não são treinamento; novo chat pode carregar memória conforme ferramenta. |
| P10 Lixo, 10:50–12:03 | CORREÇÃO: exemplo few-shot orienta comportamento; pedir próxima etapa é workflow, não necessariamente CoT; formato de saída não equivale a Skeleton-of-Thought. |
| P11 Lixo, 12:33–15:28 | METODOLOGIA: prompts como ativos versionados; mais contexto pode introduzir conflito, sem garantia de qualidade. |
| P12 Desenvolvimento, 00:22–01:13 | QUALIFICAÇÃO: usar contexto suficiente sob orçamento mesmo em tarefa pontual; medir benefício. |
| P13 Desenvolvimento, 01:31–01:49 | CORREÇÃO: GPT-5 API 400.000 contexto e 128.000 max output, não cerca de 500.000; não implica alta performance. Gemini varia por ID e API. [GPT-5](https://developers.openai.com/api/docs/models/gpt-5), [Gemini](https://ai.google.dev/gemini-api/docs/models). |
| P14 Desenvolvimento, 01:49–03:42 | QUALIFICAÇÃO: preços/planos de assinatura narrados históricos, não uso ilimitado; API e assinatura têm condições distintas. [Claude Code](https://code.claude.com/docs/en/costs). |
| P15 Desenvolvimento, 04:23–05:53 | RELATO: comparações e 1.000 requests/dia, 60/min são datadas e dependem de acesso, plano e quota. [Gemini CLI](https://geminicli.com/docs/resources/quota-and-pricing/). |
| P16 Desenvolvimento, 06:14–08:02 | QUALIFICAÇÃO: recorte modular ajuda, verificar dependências transitivas e contratos; não enviar fonte privada sem autorização. |
| P17 Escala, 00:13–01:56 | CORREÇÃO: novo chat perde contexto não reintroduzido; tarefa pontual também tem custos e privacidade. |
| P18 Escala, 01:56–03:51 | QUALIFICAÇÃO: custo/latência dependem de modelo, tarifa, cache, output, ferramentas, retries e throughput; não assumir preço por token para toda API. |
| P19 Trade-offs, 00:01–01:58 | CORREÇÃO: zero-shot baseline, não escolha automática; validar JSON sintático por parser determinístico. |
| P20 Trade-offs, 01:58–03:11 | QUALIFICAÇÃO: few-shot pode melhorar formato e domínio, não garante resultado, custo ou latência. |
| P21 Trade-offs, 03:32–05:54 | CORREÇÃO: 86→90 = 4 pontos percentuais; US$ 12k−10k /4 = US$ 500/mês por ponto. Se acurácia binária, erro 14→10, redução relativa 28,6%. Hipótese sem dataset ou confiança estatística. |
| P22 System/User, 00:53–02:23 | QUALIFICAÇÃO: autoridade depende de API/role; no Model Spec developer acima de user, system plataforma; prompt não garante segurança. [Model Spec](https://model-spec.openai.com/). |
| P23 System/User, 02:23–03:42 | CORREÇÃO: software/agente que fornece conteúdo não adquire autoridade automaticamente; separar dados, ferramentas e instruções. |
| P24 Estruturado, 00:53–02:46 | QUALIFICAÇÃO: persona e objetivo declaram papel/escopo, não competência ou permissões. |
| P25 Estruturado, 03:09–05:37 | CORREÇÃO: delimitadores e JSON não garantem segurança/formato; validar schema, recusas/incompletude, semântica e autorização. [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs). |
| P26 Estruturado, 05:37–07:11 | CORREÇÃO: critérios de npm test exigem ambiente real e execução; Node 18 EOL, não assumir automaticamente. [Node](https://nodejs.org/en/about/previous-releases). |
| P27 Estruturado, 07:35–10:00 | CORREÇÃO: contrato disjunto candidato/erro, saída não executada; não inventar teste aprovado nem eliminar erro. |
| P28 Estruturado, 10:17–11:26; Regras de ouro | METODOLOGIA: versionar prompts, adaptar checklist, avaliar comportamento representativo. |
| P29 Exemplos 1,2,4 | QUALIFICAÇÃO: textos de propostas/saída, não patch aplicado, teste executado ou prova de melhoria por papel/few-shot. |
| P30 Exemplo 3 | CORREÇÃO: original imprimia qualquer saída sem validar JSON, status ou schema; agora candidato textual exato ou falha declarada. Função JS tem coerção de tipos, contrato de inválidos não especificado; não inventar critério. |
| P31 Exemplo 5 e utils | CORREÇÃO: uma chamada por variante sem gabarito/controle de cache não mede qualidade/preço; duração invoke não é workflow completo. Helper e scripts imprimem conteúdo; não usar segredos. |

## Evidência test-first

Python 3.13.5. Baseline script exato conferido por git hash-object `79b4e3b5d4127e5ac78a3f00031ad2fd9c454580`. Testes escritos antes da correção. `python test_structured_result.py`: RED exit 1, 3 métodos, 15 falhas (14 subcasos inválidos e erro declarado), 1 cenário válido PASS; GREEN exit 0, 3 métodos, 16/16 cenários, py_compile exit 0. São 15 falhas inéditas no contrato deste script (não recontar o candidato de controle). Total curricular 840 (825+15). Fronteira LLM simulada só nos testes; execução real do script por runpy. Hashes: código `cb56773d3758376856034516dd0e0d5430b4249f`, testes `4138f5ce9fe9ce8cc31e83cf3497932cea2d8b01`. Status ok não comprova qualidade, sintaxe JS, cobertura, execução, aprovação, autorização ou finish_reason do provedor; parser não é produção, tamanho/timeout e metadata/refusal explícitos ainda necessários na integração. Sem chamadas pagas, SDK/Node/Jest, gravação ou execução de saída. Demais scripts: ajustes editoriais de interpretação, não nova execução. Original preservado. Independência, áudio, verificação exaustiva e runtime pendentes.
