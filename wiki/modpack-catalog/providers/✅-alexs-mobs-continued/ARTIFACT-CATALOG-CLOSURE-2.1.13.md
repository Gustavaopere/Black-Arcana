# Artifact Catalog Closure — Alex's Mobs Continued 2.1.13 (publisher artifact)

CATALOG_PUBLISHER_ARTIFACT_SCOPE_ONLY
version=2.1.13
artifact_sha1=50ddafdf3d12b33331e4eecb4ab514ae451baadd
artifact_sha256=eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8
artifact_size_bytes=27452738
installed_artifact_identity=NOT_VERIFIED
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED

## Scope

This file closes the **publisher artifact static catalog scope** for the 2.1.13 publisher artifact (alexsmobs-2.1.13-neoforge+1.21.1.jar, CurseForge publisher file 8856498, SHA-1/SHA-256 exact per EXACT-2.1.13-ARTIFACT-AUDIT.md). It does **not** certify source parity, installed-artifact identity (the installed MODS_PATH copy is 2.3.0, divergence documented in ARTIFACT-VERSION-DIVERGENCE-2.3.0.md), mutating hooks, runtime behavior, or physical QA.

## Canonical universe (159 objects)

The documented provider universe is sealed per card in [INDEX.md](INDEX.md) and the PERK-READY ledger; all 159 cards carry COMPLETE_PERK_READY at 2.1.13 with SHA-exact publisher artifact evidence (evidence grade SHA_EXACT_BINARY_BEHAVIOR; ledger bijection verified by the canonical index gates):

- 22 actions
- 9 blocks
- 2 damage types
- 19 effects
- 4 enchantments
- 83 entities
- 13 equipment
- 2 items
- 4 loot modifiers
- 1 potion
- **Total: 159**

## Grounded semantic closure (resources/registries/evidence)

- Bounded archive inventory for the exact 2.1.13 publisher artifact: 5,584 entries = 1,270 class files + 4,144 non-class resource files + 170 directory entries; all member SHA-256 and byte counts are frozen in ARTIFACT-CATALOG-MANIFEST-2.1.13.json (5,414 artifact files; directories inventoried separately).
- Exact-artifact identity gate: EXACT-2.1.13-ARTIFACT-AUDIT.md records publisher SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd equality (CI audit run 36949047824 SUCCESS) and the bounded archive inventory. EXACT-CARVER-EXECUTION-2.1.13.md seals the 1,270-class roster and the dimensional carver/portal/tile/transmutation static bodies.
- Actions, effects, enchantments, equipment, items, loot modifiers, potions, damage types and the 83 entity cards are covered by the canonical per-card contracts and their referenced exact evidence; no new object was promoted without evidence. Archive classes/resources not mapped as separate semantic objects remain outside the object denominator by design.

## Inclusions / exclusions

- Included: the 159 canonical static object contracts listed in the index/ledger, sealed against the 2.1.13 publisher artifact.
- Excluded from closure claims: the installed 2.3.0 copy (divergence documented, not certified), mutating hooks, runtime dispatch safety, installed modpack/config identity, physical QA, and any class not evidenced as a distinct relevant semantic object.
- No mutation, no runtime hook, no gameplay implementation.

## Limits

- physical_qa=NOT_TESTED
- mutating_hook=NOT_VERIFIED
- installed_artifact_identity=NOT_VERIFIED
- Provider-wide gameplay/runtime parity is not claimed.
