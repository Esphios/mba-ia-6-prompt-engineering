# AGENTS.md

## Escopo

Esta pasta contém exemplos executáveis da seção 4.1 sobre Project State, workflows de análise e modernização de legados.

## Orientações

- Preserve os exemplos como demonstrações tangíveis, não como anotações de transcrição executáveis.
- Use pt-BR em documentação Markdown, com acentos e capitalização correta.
- Mantenha cada script focado em um conceito observável.
- `examples/generated/` é saída temporária dos scripts e pode ser recriada.
- O exemplo com LLM deve continuar seguro para rodar sem credenciais, pulando a chamada quando `RUN_LLM` ou `OPENAI_API_KEY` não estiverem definidos.
