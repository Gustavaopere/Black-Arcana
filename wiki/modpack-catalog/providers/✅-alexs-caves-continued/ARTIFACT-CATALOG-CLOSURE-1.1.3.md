# Artifact Catalog Closure — Alex's Caves 1.1.3 (publisher artifact)

CATALOG_PUBLISHER_ARTIFACT_SCOPE_ONLY
version=1.1.3
artifact_sha1=830099d350b8e80860a952e8491714ff7d78d957
artifact_sha256=3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d
artifact_size_bytes=75290877
installed_artifact_identity=NOT_VERIFIED
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED

## Scope

This file closes the **publisher artifact static catalog scope** for lexscaves-1.1.3-neoforge+1.21.1.jar (MODS_PATH physical artifact, SHA-256 exact). It does **not** certify source parity, installed-artifact identity beyond the audited file, mutating hooks, runtime behavior, or physical QA.

## Canonical universe (196 objects)

The canonical documented universe is the 196-object index sealed on 1.0.10 and revalidated per object for 1.1.3 in CERTIFICATION-1.1.3-PER-OBJECT.md:

- 8 actions
- 11 damage types
- 8 effects
- 51 enchantments
- 9 equipment
- 81 items
- 12 potions
- 16 systems
- **Total: 196**

Per-object 1.1.3 states: **77** STATIC_CERTIFIED_1_1_3_CAUSAL_EQUIV + **119** STATIC_CERTIFIED_1_1_3_UNCHANGED_BY_REFERENCED_EVIDENCE = **196/196** (0 pending).

## Grounded semantic closure (resources/registries/evidence)

- Enchantments: **51/51** enchantment JSON resources in data/alexscaves/enchantment/*.json have corresponding canonical cards (independent manifest/index comparison reused; no reinvestigation).
- Damage types: **11/11** damage type JSON resources in data/alexscaves/damage_type/*.json have corresponding canonical cards (independent manifest/index comparison reused). data/alexscaves/tags/damage_type/deep_one_ignores.json is a **damage-type tag** (1 tag file), not a 12th damage type object.
- Other resource/registry surface (inventory-only, not promoted to semantic objects): data/alexscaves/recipes 497 JSONs, loot_table 407, dvancement 146, 	ags 174 total, ssets/.../models/item 574, ssets/.../blockstates 354, class files 1564 (outer 1192) — inventoried in ARTIFACT-CATALOG-MANIFEST-1.1.3.json; these are not treated as separate canonical semantic objects without per-object contract evidence.
- Actions/effects/equipment/items/potions/systems (8/8/9/81/12/16): covered by the canonical 1.0.10 index and per-object 1.1.3 revalidation/certification records (CROSS-VERSION-REVALIDATION-1.0.10-1.1.3.md, REVALIDATION-LOT-*.md, EVIDENCE-MANIFEST-1.1.3.json, and referenced 1.0.10 exact contracts). No new object was promoted without evidence.
- Conversion Crucible historical seal preserved: ctions/conversion-crucible-biome-conversion.md remains the 1.0.10 exact-evidence sealed ficha (unchanged historical seal). The 1.1.3 causal owner-class revalidation is recorded in complementary evidence (CERTIFICATION-1.1.3-PER-OBJECT.md row + REVALIDATION-LOT-1-UNCHANGED-TRIAGE-1.1.3.md / EVIDENCE-MANIFEST-1.1.3.json), preserving traceability without mutating the 1.0.10 seal.

## Inclusions / exclusions

- Included: the 196 canonical static object contracts listed in the index/certification register, with per-object 1.1.3 evidence state.
- Excluded from closure claims: mutating hooks, runtime dispatch safety, installed modpack/config identity, physical QA, client-only rendering/animation internals, and any non-documented class not evidenced as a distinct relevant semantic object. Archive classes/resources not mapped as separate semantic objects remain outside the object denominator by design.
- No mutation, no runtime hook, no gameplay implementation.

## Limits

- physical_qa=NOT_TESTED
- mutating_hook=NOT_VERIFIED
- installed_artifact_identity=NOT_VERIFIED
- Provider-wide gameplay/runtime parity is not claimed.
