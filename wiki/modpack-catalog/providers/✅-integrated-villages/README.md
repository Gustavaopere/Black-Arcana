# Integrated Villages - 1.4.0+1.21.1-neoforge (physical installed, drift note)

Status: `PHYSICAL_ID_CONFIRMED (1.4.0) / PRIOR CATALOG WAS 1.3.3 / ZERO_SEMANTIC_WORLDGEN_PROFILE STRUCTURALLY PRESERVED / +0 STRICT / NOT RE-CERTIFIED / FAIL-CLOSED`

## Installed physical authority (local modpack, this pass)

- Current JAR (installed): `integrated_villages-1.4.0-1.21.1-neoforge.jar`;
- mod id (neoforge.mods.toml): `integrated_villages`;
- runtime version (neoforge.mods.toml): `1.4.0+1.21.1-neoforge`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `0914c0c8e3ed79b9c79cc17cc14c43d93d9e75e3`;
- physical size: 4882325 bytes;
- license (neoforge.mods.toml): "All rights reserved";
- deps (neoforge.mods.toml): `integrated_api [1.10.0,)` (required, AFTER, BOTH), `create` (mandatory), `supplementaries` (mandatory);
- mixins config: `integrated_villages-common.mixins.json`.

Hash/size computed locally (read-only). neoforge.mods.toml extracted read-only.

## Structural observation for 1.4.0 (fail-closed, this pass; NOT the 1.3.3 EXACT workflow closure)

- bounded archive inventory: **1736 entries / 14 class files / 1704 data files / 3 assets**;
- data buckets (JSON): 14 advancements, 163 loot tables, 70 tags, 467 worldgen, 4 `integrated_villages_pool_additions`, 1 `integrated_structure_spawners`, 1 `integrated_pieces_spawn_counts`, 12 `integrated_workstations`;
- the 14 classes are javap-verified as worldgen/integration only: `IntegratedVillages` / `IntegratedVillagesNeoforge` (mod lifecycle), `ConfigModule` / `ConfigModuleNeoforge` / `ConfigGeneralNeoforge` / `IntegratedVillagesConfigNeoforge` (config keys `disableVanillaVillages`, `activateCreateContraptions`), `StructureModdedLootImporter` (loot-table import map), `DisableVanillaVillagesMixin` (structure-set selection injection), `LocateVillagesCommandMixin` (`/locate` command override), `PoolAdditionMergerManager` (+ nested) (structure template-pool merger);
- no spell/ritual/rite/ability/combat class or registry surface found.

The 1.4.0 profile is therefore structurally consistent with the prior `ZERO_SEMANTIC_WORLDGEN_INTEGRATION` reading, but the 1.3.3 EXACT publisher-artifact workflow closure does not re-certify 1.4.0.

## Drift from prior catalog (1.3.3)

The prior repo catalog documented `1.3.3+1.21.1-neoforge` (SHA-1 `4ba7360abf671b1f0f40c43c590977da2048490e`, 1441 entries, `ZERO_SEMANTIC_WORLDGEN_INTEGRATION`, +0 strict, NON-MERGE evidence closure on main). Installed is **1.4.0** (different SHA-1 / size / version). The 1.3.3 EXACT workflow audit is **NOT re-verified** for 1.4.0.

## Prior 1.3.3 catalog (kept below as historical, not re-certified for 1.4.0)

# Integrated Villages - 1.3.3+1.21.1-neoforge

Status: `✅ CATALOGED / EXACT PHYSICAL=PUBLISHER ARTIFACT / ZERO_SEMANTIC_WORLDGEN_INTEGRATION / +0 STRICT / RUNTIME QA SEPARATE`

## Physical identity

- JAR: `integrated_villages-1.3.3+1.21.1-neoforge.jar`;
- mod id: `integrated_villages`;
- runtime: `1.3.3+1.21.1-neoforge`;
- physical SHA-1: `4ba7360abf671b1f0f40c43c590977da2048490e`;
- CurseForge project/file: `661376 / 8161672`.

## Exact semantic boundary

The hash-matched artifact is overwhelmingly data/worldgen content:

- provider resources: 1441;
- assets: 1;
- data files: 1440;
- buckets: 13 advancements, 1 integrated structure-spawner entry, 4 pool additions, 153 loot tables, 754 structures, 64 tags and 451 worldgen files;
- semantic-action-like spell/ritual/rite/ability paths/classes: **0 / 0**.

The fact that the sibling taxonomy path includes `Magic` reflects modpack categorization/integrations, not an independent Integrated Villages spell catalog.

**Semantic contribution: +0 — `ZERO_SEMANTIC_WORLDGEN_INTEGRATION`.**

See [exact audit](EXACT-1.3.3-ZERO-SEMANTIC-AUDIT.md).

## Authority boundary

Integrated Villages owns its village/worldgen data and integration placement. Ars Nouveau, Iron's Spells and other magical mods referenced inside structures remain owners of their own blocks, entities, spells and progression.

## Result

**✅ Cataloged.** Exact worldgen/integration provider, zero independent semantic magic actions.
