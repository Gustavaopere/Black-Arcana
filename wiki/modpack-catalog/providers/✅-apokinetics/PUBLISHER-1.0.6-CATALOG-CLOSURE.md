# Publisher Artifact Catalog Closure — Create: Apokinetics 1.0.6

CATALOG_PUBLISHER_ARTIFACT_SCOPE_ONLY
version=1.0.6
artifact_sha1=8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68
artifact_sha256=ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb
artifact_size_bytes=1323324
installed_artifact_identity=NOT_VERIFIED
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED

## Scope

This file closes the **publisher artifact static catalog scope** for the 1.0.6 publisher artifact (`apokinetics-1.0.6.jar`, CurseForge project `1606442` file `8790422`; SHA-1/SHA-256 exact per [EXACT-1.0.6-BINARY-SEMANTIC-AUDIT.md](EXACT-1.0.6-BINARY-SEMANTIC-AUDIT.md)). It does **not** certify source parity, installed-artifact identity (the local MODS_PATH copy is 1.0.12 — divergence documented below), mutating hooks, runtime behavior, or physical QA.

## Canonical universe (17 objects)

The documented provider universe is sealed per card in [INDEX.md](INDEX.md) and the PERK-READY ledger; all 17 cards carry COMPLETE_PERK_READY at 1.0.6 with SHA-exact publisher artifact evidence (evidence grade SHA_EXACT_BINARY_BEHAVIOR; ledger provider entry `universe_closed=true`, `object_count=17`, claim scope STATIC_TECHNICAL_CATALOG_ONLY):

- 12 machine gem capability types (Velocity, Equilibrium, Precision, Yielding, Impact, Extension, Ignition, Frostwork, Flowing, Conveyance, Momentum, Rupture);
- 1 Rotation behavior card;
- 4 machine system cards (Factory Locator, Factory Scanner, Kinetic Pylon, Machine Sockets);
- **Total: 17**

## Grounded semantic closure (resources/registries/evidence)

- Bounded archive inventory for the exact 1.0.6 publisher artifact: 459 entries = 396 non-directory files (273 class files + 123 non-class files, of which 120 are provider resources and 3 are packaging files: 2 META-INF + 1 mixin config) + 63 directory entries; all member SHA-256 and byte counts are frozen in [PUBLISHER-1.0.6-CATALOG-MANIFEST.json](PUBLISHER-1.0.6-CATALOG-MANIFEST.json).
- Exact-artifact identity gate: EXACT-1.0.6-BINARY-SEMANTIC-AUDIT.md records publisher SHA-1 `8af4fc7f…` equality with the physical sibling artifact (CI audit run 36079263855 SUCCESS), the 273-class roster, the 120-provider-resource shape and 0 embedded jar-in-jar libraries. At closure time the exact artifact was re-fetched through an independent route (Modrinth CDN, project `jRFvnLpf`, version `En6Zf987`) whose server-side-rendered SHA-1 matches the pinned ledger SHA-1, and both pinned digests and the size were re-verified on the local copy (record: `scratch/apok-106/record.json`, outside the catalog).
- The 17 cards are covered by their per-card static contracts and [EXACT-1.0.6-CAUSAL-EVIDENCE.md](EXACT-1.0.6-CAUSAL-EVIDENCE.md); the bounded audit observed zero spell/glyph/ritual/rite registry/resource/API surface (semantic delta +0), consistent with the machine/gem/table/pylon/socket support surface. No new object was promoted without evidence. Archive classes/resources not mapped as separate semantic objects remain outside the object denominator by design.

## Inclusions / exclusions

- Included: the 17 canonical static object contracts listed in the index/ledger, sealed against the 1.0.6 publisher artifact.
- Excluded from closure claims: the installed 1.0.12 MODS_PATH copy (divergence documented below, not certified), mutating hooks, runtime dispatch safety, installed modpack/config identity, physical QA, and any class not evidenced as a distinct relevant semantic object.
- No mutation, no runtime hook, no gameplay implementation.

## Installed-artifact divergence (out of scope)

- The local MODS_PATH copy is `apokinetics-1.0.12.jar` (1,409,968 bytes; SHA-256 `057428b8dfeac1f9d1ad20ba66320e4c11f1e39999eb5c07cddbdbff1d4b73f8`), a different version from the cataloged 1.0.6 publisher artifact; re-verified at closure time. It is documented for traceability only and is not part of this closure; `installed_artifact_identity` remains NOT_VERIFIED against 1.0.6.

## Limits

- physical_qa=NOT_TESTED
- mutating_hook=NOT_VERIFIED
- installed_artifact_identity=NOT_VERIFIED
- Provider-wide gameplay/runtime parity is not claimed.
