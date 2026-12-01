# ADR-0002: Shared Database Multi-Tenancy

## Status

Accepted

## Context

NexusERP must support multiple independent organisations
while maintaining strict data isolation.

## Decision

We will use a shared PostgreSQL database with tenant
identifiers on organisation-owned records.

Tenant access will be validated against authenticated
organisation memberships.

PostgreSQL Row-Level Security will provide an additional
layer of protection for tenant-scoped tables.

## Alternatives Considered

1. Separate database for every organisation.
2. Separate database schema for every organisation.

## Rationale

A shared database reduces operational complexity and
simplifies migrations, backups and deployment.

## Risks

Incorrect tenant filtering could expose confidential
information belonging to another organisation.

## Mitigation

- Mandatory tenant context validation.
- Tenant-scoped database queries.
- Row-Level Security.
- Tenant-aware database constraints.
- Cross-tenant integration tests.
