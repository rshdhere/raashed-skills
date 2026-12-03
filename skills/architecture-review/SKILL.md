---
name: architecture-review
description: Review a proposed design or change across package boundaries.
---

# Architecture Review

1. Map the current and proposed dependency edges from manifests and imports.
2. Follow one success and one failure path. Check ownership, cycles, compatibility and transaction boundaries.
3. Report each concrete risk with its path, triggering condition and smallest correction.
