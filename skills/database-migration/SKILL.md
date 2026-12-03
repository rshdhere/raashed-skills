---
name: database-migration
description: Plan, implement or review a database schema migration.
---

# Database Migration

1. Inspect the existing schema, migration history, deployment order and old readers and writers.
2. Plan compatible schema expansion, bounded resumable backfill, validation and eventual cleanup. Estimate lock and retry behavior.
3. Exercise the change on disposable data and document recovery and rollout checks before production execution.
