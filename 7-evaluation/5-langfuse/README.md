# 5-langfuse - Evaluation com Langfuse

Este diretório contém exemplos de evaluation usando **Langfuse** como alternativa ao LangSmith, replicando os conceitos dos diretórios anteriores.

## Estrutura

```
5-langfuse/
├── create_prompts.py         # Cria prompts no Langfuse
├── upload_dataset.py         # Faz upload do dataset2.jsonl (go-ds)
├── run.py                    # Executa pairwise evaluation
├── dataset.jsonl             # Dataset com exemplos
├── prompts/
│   ├── prompt_doc_a.yaml     # Prompt A: Documentação técnica
│   ├── prompt_doc_b.yaml     # Prompt B: Documentação alto nível
│   └── llm_judge_pairwise.yaml # Judge para comparação pairwise
└── README.md
```

## Configuração

### 1. Variáveis de Ambiente

Configure no `.env` na raiz do projeto:

```bash
# Langfuse Configuration
LANGFUSE_SECRET_KEY="sk-lf-..."
LANGFUSE_PUBLIC_KEY="pk-lf-..."
LANGFUSE_HOST="http://localhost:3000"  # ou https://cloud.langfuse.com

# OpenAI (para usar nos prompts)
OPENAI_API_KEY="sk-..."
```

### 2. Instalação

```bash
pip install langfuse openai pyyaml python-dotenv
```

### 3. Langfuse Server

**Opção A: Docker (Recomendado para desenvolvimento)**
```bash
# Clone o repo oficial
git clone https://github.com/langfuse/langfuse.git
cd langfuse

# Inicie com docker-compose
docker-compose up -d

# Acesse: http://localhost:3000
```

## Como Usar

### 1. Criar Prompts

```bash
python 5-langfuse/create_prompts.py
```

O script tenta criar quatro prompts no Langfuse (A, B, juiz e analisador Go); confirme cada criação no servidor.
- `prompt_doc_a`: Documentação técnica estruturada com detalhes de implementação
- `prompt_doc_b`: Documentação de alto nível sem especificidades técnicas

### 2. Upload Dataset

```bash
python 5-langfuse/upload_dataset.py
```

O script padrão cria `go-ds`, com 18 casos de code review Go em `dataset2.jsonl`, para `1-correctness-langfuse.py`. Para o fluxo pairwise de documentação em `run.py`, prepare separadamente `code-ds` com `dataset.jsonl` (um exemplo), ajustando explicitamente DATASET_FILE e DATASET_NAME do uploader. O helper recusa nome existente; não executar reset ou reupload automático. [Contrato](../../docs/factual-review-dataset-upload.md).

### 3. Run Pairwise Evaluation

```bash
python 5-langfuse/run.py
```

Isso executará:
- Carrega os 3 prompts do Langfuse (prompt_doc_a, prompt_doc_b, llm_judge_pairwise)
- Para cada item do dataset:
  1. Executa Prompt A → output_a
  2. Executa Prompt B → output_b
  3. Executa Pairwise Judge → compara A vs B
  4. Adiciona scores aos runs originais
- Invoca três chains por item; exige três trace IDs distintos antes de registrar scores

**Resultado:**
- Decision: A, B ou TIE somente após validar rubrica; erro não é empate
- Scores atribuídos aos traces
- Justificativas do juiz (não certificação factual independente)

### 4. Visualizar no Langfuse UI

**Prompts:**
1. Acesse http://localhost:3000 (ou seu Langfuse Cloud)
2. Navegue para **Prompts** no menu lateral
3. Você verá os 2 prompts criados com:
   - Labels: `production`, `documentation`
   - Config: `model: gpt-4o-mini`, `temperature: 0`
   - Versioning automático (se rodar novamente, cria nova versão)

**Dataset:**
1. Navegue para **Datasets** no menu lateral
2. Selecione `go-ds` ou `code-ds` conforme o fluxo preparado
3. Visualize os items com inputs, expected outputs e metadata

## Recursos

- [Langfuse Docs](https://langfuse.com/docs)
- [Langfuse Python SDK](https://langfuse.com/docs/sdk/python)
- [Prompt Management](https://langfuse.com/docs/prompt-management)
- [Evaluation Methods](https://langfuse.com/docs/evaluation/overview)

## Contratos corrigidos e testes offline

O fluxo Go mede quatro métricas de conjuntos de (tipo, severidade): precision, recall, F1 e exact_set_match. Denominador zero vale 0, e ambos vazios têm exact_set_match=1; duplicatas são colapsadas. O juiz de documentação usa cinco notas inteiras, pesos iguais, empate se diferença absoluta <5. Saídas inválidas, truncadas ou traces ausentes/duplicados interrompem avaliação antes dos scores do item. Use get_langchain_prompt para converter variáveis do SDK Langfuse, não o texto cru. O juiz local usa configuração de temperatura 0, sem garantia de repetibilidade. Antes de chamadas reais, revise versões dos prompts/labels, configuração, custo e dados. O teste offline não precisa de credenciais: python 7-evaluation/test_langfuse_contract.py na raiz. [Registro](../../docs/factual-review-langfuse-evaluation.md).
