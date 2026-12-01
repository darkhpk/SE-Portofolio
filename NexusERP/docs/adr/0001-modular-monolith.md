# ADR-0001: Adopt a Modular Monolithic Architecture

## Status

Accepted

## Context

NexusERP contains multiple business domains, including
inventory, sales, finance and organisation management.

The initial application will be developed and maintained
by a small development team.

## Decision

We will implement the backend as a modular monolith
using FastAPI and PostgreSQL.

Each business domain will contain its own API routes,
services, repositories, schemas and database models.

## Alternatives Considered

1. Microservices architecture.
2. Traditional monolithic architecture without
   explicit module boundaries.

## Rationale

A modular monolith provides:

- Reduced infrastructure complexity.
- Simpler database transactions.
- Easier development and testing.
- Clear business domain boundaries.
- Lower deployment and maintenance costs.

## Consequences

All backend modules initially share one application
deployment and database infrastructure.

Module boundaries must be enforced through code design
and documented interfaces.

Modules may be extracted into independent services if
future scalability requirements justify the change.
