# Sequence Diagrams

This document serves as an index for sequence diagrams describing the most important flows in the system.

For creation, maintenance, and style rules, see [GUIDELINES.md](./GUIDELINES.md).

## Organization

The documentation can be organized by business domain.
Files prefixed with `flow-` may bundle:

- a high-level diagram of the use case
- one or more detailed diagrams of the central parts of the flow

## Flow Examples

### Main Flows

- [Authentication Flow](./flow-authentication.md): login, token validation, and session renewal.
- [Entity Creation Flow](./flow-entity-creation.md): persistence of a new primary entity.
- [Checkout Flow](./flow-checkout.md): cart validation, payment, and confirmation.

### Integrations and Background

- [Data Synchronization](./data-synchronization.md): jobs or workers that consume external APIs.
- [Report Generation](./report-generation.md): queuing, processing, and notification.
- [Cleanup Job](./data-cleanup-job.md): data expiration and cleanup.

### Queries and Specific Operations

- [Paginated Search](./paginated-search.md): listing with filters and pagination.
- [Password Reset](./password-reset.md): token issuance and secure credential exchange.
