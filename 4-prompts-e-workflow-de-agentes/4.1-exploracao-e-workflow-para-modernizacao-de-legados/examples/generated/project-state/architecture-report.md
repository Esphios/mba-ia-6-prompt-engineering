
# Relatório Arquitetural

## Visão geral

O projeto `legacy-crm-suite` é um monolito CRM com módulos de faturamento,
clientes, pedidos e utilitários compartilhados.

## Inventário de componentes

- **Billing**: Emissão de faturas, impostos e conciliação de pagamentos. Risco: alto.
- **CRM**: Perfil de clientes, ownership comercial e sincronização com HubSpot. Risco: alto.
- **Orders**: Checkout, promoções, envio e solicitações de reembolso. Risco: médio.
- **Shared**: Service locator, helpers de banco, datas e dinheiro. Risco: crítico.

## Riscos iniciais

- `Shared` é usado por todos os demais componentes.
- `Billing` lê dados de CRM e participa do fluxo financeiro.
- `Orders` depende de `Billing`, o que exige cuidado antes de separar checkout e faturamento.
