
# Componente: CRM

## Objetivo

Gerencia dados de clientes e integração com HubSpot.

## Riscos

Pode afetar vendas e campanhas.

## Arquivos analisados

- `app/CRM/Customer.php`
- `app/CRM/HubspotSync.php`
- `app/CRM/OwnerAssignment.php`

## Dependências internas

- `Shared`
- `redis`

## Integrações externas

- `hubspot`
- `email-marketing`

## Testes encontrados

- `tests/legacy/customer_owner_assignment_test.php`

## Itens não verificados

- versão exata da API do HubSpot
- cobertura total de testes
