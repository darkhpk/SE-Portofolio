# ADR-0003: Asynchronous Database Infrastructure

## Status

Accepted

## Context

NexusERP requires reliable database access for
concurrent HTTP requests and transactional business
operations.

The application also requires temporary data storage,
caching and infrastructure health monitoring.

## Decision

Use PostgreSQL as the primary relational database,
with SQLAlchemy's asynchronous ORM and Psycopg 3.

Use request-scoped database sessions and explicit
service-layer transaction boundaries.

Use Alembic for version-controlled schema migrations.

Use Redis for temporary data and caching.

## Alternatives Considered

- Synchronous SQLAlchemy.
- Direct SQL queries without an ORM.
- Automatic schema creation at application startup.
- Storing temporary cache data in PostgreSQL.

## Rationale

Asynchronous database access supports concurrent
I/O-bound workloads.

SQLAlchemy provides connection pooling, ORM mapping
and transaction management.

Alembic provides reproducible database schema changes.

Redis provides efficient temporary data storage.

## Consequences

Developers must manage asynchronous database
operations carefully.

Database migrations must be reviewed before execution.

Cache invalidation must be considered when introducing
cached business data.

## Risk Mitigation

- Database connection pooling.
- Explicit transaction boundaries.
- Dependency timeouts.
- Separate liveness and readiness checks.
- Isolated integration test databases.
- Dedicated migration service.
