# Artifact Entity Catalog Closure - Alex's Caves 1.0.10 (publisher artifact)

CATALOG_PUBLISHER_ARTIFACT_SCOPE_ONLY
version=1.0.10
artifact_sha1=6960b299a39a039ac8a5eb9b07be4ad0e3e0a570
artifact_sha256=36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c
artifact_size_bytes=75279314
installed_artifact_identity=DIVERGENT (modlist/installed reference observed as 1.1.3; target artifact for this closure is local 1.0.10 SHA-exact)
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED

## Scope

This file closes the **entity static catalog scope (Nível 2)** for `alexscaves-1.0.10-neoforge+1.21.1.jar` (SHA-256 exact). It does **not** certify runtime hooks, mutation safety, physical QA, or gameplay parity beyond static evidence.

## Canonical entity universe (43 creatures)

- Registry source: `EXACT-ENTITY-REGISTRY-1.0.10.json` (`entities`, 43 entries).
- Fichas N2: 43/43 in `entities/` (one per registry creature key).
- Ledger: 43/43 `objects` entries under `✅-alexs-caves-continued/entities/*.md` with `COMPLETE_PERK_READY` / `SHA_EXACT_BINARY_BEHAVIOR`.
- Lotes de evidência: `EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-1.md` .. `LOTE-7.md` (javap/trace/digest SHA-exact).

## Modlist/installed divergence reconciliation

- Modlist official reference for provider 005 is 1.1.3; installed/modlist artifact identity differs from the local target analyzed here.
- Target of this entity closure is **1.0.10** (local JAR, SHA-256 exact above). No version equivalence is inferred.
- Historical 1.1.3 certifications remain historical records; where per-class SHA comparison shows `equal`/identical, that is recorded as evidence only (not a blanket equivalence claim).

## Limits

- physical_qa=NOT_TESTED
- mutating_hook=NOT_VERIFIED
- NO_MUTATION
- This closure covers entity creature contracts only; non-creature object families remain governed by their own closure/certification records.