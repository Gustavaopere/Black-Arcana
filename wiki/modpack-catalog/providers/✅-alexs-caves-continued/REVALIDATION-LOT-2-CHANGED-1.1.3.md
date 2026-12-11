# Alex's Caves 1.1.3 Differential Revalidation — Lot 2 (CHANGED Objects)

**Status:** Causal revalidation evidence recorded for Lot 2 CHANGED objects; per-object 1.1.3 static certification recorded in `CERTIFICATION-1.1.3-PER-OBJECT.md` (complementary, no 1.0.10 seal changes).
**Base SHA:** `fddd6387b` (origin/main, includes PR #1338 and Alshanex certifications)
**Branch:** `catalog/opencode-alexscaves-113-lot2-causal`
**Date:** 2026-12-04 (certification register updated 2026-12-07)

## Objectives

1. **Correct differential revalidation methodology:** Move from shared-contract whole-set triage to per-object causal-chain evidence.
2. **Revalidate Lot 2 CHANGED objects:** 75 objects requiring causal comparison between 1.0.10 and 1.1.3.
3. **Preserve 1.0.10 seals:** Maintain historical contracts; add complementary 1.1.3 evidence where provable.
4. **Update indexes/ledger:** Reflect per-object outcomes (eligible-for-reanchoring / proven causal equivalence / statically certified 1.1.3 / pending).

## Methodology (Corrected)

### Per-Object Causal Chain Analysis

For each object:
1. **Identify causal chain:** Use historical ficha + shared evidence contracts (classes, methods, resources, consumers).
2. **Compare by path+hash:** Materially relevant elements only; not entire manifest.
3. **Class-hash change ≠ functional change:** Compare methods/descriptors/instructions/formulas/parameters.
4. **Resource presence check:** Manifest absence ≠ JAR absence; verify ZIP directly when needed.
5. **Differentiate absence:** Resource absent from manifest vs effectively absent from JAR.
6. **Record 1.1.3 contracts:** Complementary evidence, not duplicate universe.

### Lot Selection

- **Lot 1 (COMPLETED):** 17 UNCHANGED_BY_HASH objects (PR #1338, already merged).
- **Lot 2 (ACTIVE):** 75 CHANGED objects from cross-version triage.
- **Selection criteria:** Alphabetical, coherent batch size 10–20 reference (flexible).

## Objects (CHANGED)

### Actions (3)
- `actions/sea-staff-water-bolt.md`
- `actions/sugar-staff-hex-cast.md`
- `actions/sugar-staff-peppermint-cast.md`

### Damage Types (6)
- `damage-types/dark-arrow.md`
- `damage-types/desolate-dagger.md`
- `damage-types/forsaken-sonic-boom.md`
- `damage-types/gumball.md`
- `damage-types/spirit-dinosaur.md`
- `damage-types/tremorzilla-beam.md`

### Enchantments (38)
- `enchantments/arrow-inducting.md`
- `enchantments/bonking.md`
- `enchantments/bouncing-bolt.md`
- `enchantments/bouncy-ball.md`
- `enchantments/charting-call.md`
- `enchantments/chomping-spirit.md`
- `enchantments/crystallization.md`
- `enchantments/dark-nock.md`
- `enchantments/dazing-sweep.md`
- `enchantments/double-stab.md`
- `enchantments/energy-efficiency.md`
- `enchantments/enveloping-bubble.md`
- `enchantments/explosive-flavor.md`
- `enchantments/far-flung.md`
- `enchantments/ferrous-haste.md`
- `enchantments/field-extension.md`
- `enchantments/flinging.md`
- `enchantments/heavy-slam.md`
- `enchantments/humungous-hex.md`
- `enchantments/impending-stab.md`
- `enchantments/lasting-morale.md`
- `enchantments/multiple-mint.md`
- `enchantments/peppermint-punting.md`
- `enchantments/relentless-darkness.md`
- `enchantments/sated-blade.md`
- `enchantments/seapairing.md`
- `enchantments/shaded-respite.md`
- `enchantments/sharp-cane.md`
- `enchantments/solar.md`
- `enchantments/spell-lasting.md`
- `enchantments/straight-hook.md`
- `enchantments/swiftwood.md`
- `enchantments/targeted-ricochet.md`
- `enchantments/taxing-bellow.md`
- `enchantments/triple-splash.md`
- `enchantments/triple-split.md`
- `enchantments/tsunami.md`
- `enchantments/twilight-perfection.md`

### Equipment (1)
- `equipment/limestone-spear.md`

### Items (26)
- `items/chocolate-ice-cream-scoop.md`
- `items/cinder-brick.md`
- `items/cloak-of-darkness.md`
- `items/darkened-apple.md`
- `items/depth-charge.md`
- `items/gazing-pearl.md`
- `items/glow-ink-bomb.md`
- `items/gossamer-worm-bucket.md`
- `items/hazmat-boots.md`
- `items/hazmat-chestplate.md`
- `items/hazmat-leggings.md`
- `items/hazmat-mask.md`
- `items/holocoder.md`
- `items/hot-chocolate-bottle.md`
- `items/ink-bomb.md`
- `items/marine-snow.md`
- `items/primordial-helmet.md`
- `items/primordial-pants.md`
- `items/primordial-soup.md`
- `items/primordial-tunic.md`
- `items/quarry-smasher.md`
- `items/rainbounce-boots.md`
- `items/remote-detonator.md`
- `items/resistor-shield.md`
- `items/sweetberry-ice-cream-scoop.md`
- `items/vanilla-ice-cream-scoop.md`

### Systems (1)
- `systems/item-registry.md`

**Total:** 75 objects (3 actions + 6 damage types + 38 enchantments + 1 equipment + 26 items + 1 system = 75)

## Progress by sub-lot

### Sub-lote 2A — Actions (COMPLETED, pending publication)

3/3 action contracts **causalmente provados** contra o selo 1.0.10; evidência complementar em [`REVALIDATION-LOT-2-ACTIONS-1.1.3.md`](REVALIDATION-LOT-2-ACTIONS-1.1.3.md).

| Objeto | Classes 1.0.10→1.1.3 | Recursos | Resultado |
|---|---|---|---|
| `actions/sea-staff-water-bolt.md` | `SeaStaffItem` DIFF; `WaterBoltEntity` DIFF | idênticos | Equivalência material provada (som/swing não semântico) |
| `actions/sugar-staff-hex-cast.md` | `SugarStaffItem` DIFF; `SugarStaffHexEntity` IDÊNTICO | idênticos | Equivalência material provada |
| `actions/sugar-staff-peppermint-cast.md` | `SugarStaffItem` DIFF; `SpinningPeppermintEntity` DIFF; `SeaStaffItem` DIFF | idênticos | Equivalência material provada |

### Sub-lote 2B — Damage types (COMPLETED, pending publication)

6/6 contratos de tipo de dano **causalmente provados** contra o selo 1.0.10; evidência complementar em [`REVALIDATION-LOT-2-DAMAGE-TYPES-1.1.3.md`](REVALIDATION-LOT-2-DAMAGE-TYPES-1.1.3.md).

| Objeto | JSON/factory | Consumidor(es) | Resultado |
|---|---|---|---|
| `damage-types/dark-arrow.md` | idênticos | `DarkArrowEntity` DIFF; factory @37 preservada | Contrato de dano preservado; delta de pickup (`Items.ARROW` + `tryPickup=false`) documentado |
| `damage-types/desolate-dagger.md` | idênticos | `DesolateDaggerEntity` DIFF; 20/20 âncoras exatas; factory @339 | Equivalência material provada |
| `damage-types/forsaken-sonic-boom.md` | idênticos | `ForsakenAttackGoal` e `ForsakenEntity` **byte-idênticos** | Equivalência material provada por hash |
| `damage-types/gumball.md` | idênticos | `GumballEntity` DIFF; 29/29 âncoras exatas; `GumbeeperEntity` idêntico; factory @86 | Equivalência material provada (só constant pool) |
| `damage-types/spirit-dinosaur.md` | idênticos | `DinosaurSpiritEntity` DIFF; 32/32 âncoras exatas; `ExtinctionSpearEntity` idêntico; factories @131/@58 | Equivalência material provada (só constant pool) |
| `damage-types/tremorzilla-beam.md` | idênticos | `TremorzillaEntity` DIFF; helper com âncoras exatas; 2 callsites de feixe com `20.0F` + flag de feixe; Irradiated 6000/2 | Contrato de dano preservado; deslocamento de offsets em `tickBreath` documentado |

Os 6 JSONs, as 6 tags de dano inventariadas e `ACDamageTypes.class` (`389fb88f…`) são **byte-idênticos** ao selo. `ACCompat.class` difere por hash, mas as âncoras usadas (`hurt`, `createEntity`, `effect`, `enchantLevel`) reaparecem com offset exato. Nenhuma ficha de damage-type foi promovida por mudança de hash; a única alteração material registrada é o pickup do Dark Arrow.

## Evidence Artifacts

- `EVIDENCE-MANIFEST-1.1.3.json` — SHA-exact 1.1.3 manifest (path+hash)
- `EXACT-TECHNICAL-CONTRACTS-1.0.10.json` — sealed 1.0.10 technical contract manifest
- `EXACT-EFFECT-CONTRACTS-1.0.10.json` — sealed 1.0.10 effect contract manifest
- `CROSS-VERSION-REVALIDATION-1.0.10-1.1.3.md` — 121/75 cross-version triage
- `REVALIDATION-LOT-1-UNCHANGED-TRIAGE-1.1.3.md` — Lot 1 complementary doc (17 UNCHANGED_BY_HASH)
- `REVALIDATION-LOT-2-ACTIONS-1.1.3.md` — Sub-lote 2A complementary evidence (3/3 actions)
- `REVALIDATION-LOT-2-DAMAGE-TYPES-1.1.3.md` — Sub-lote 2B complementary evidence (6/6 damage types)
- `REVALIDATION-LOT-2-ENCHANTMENTS-1.1.3.md` — Sub-lote 2C complementary evidence (38/38 enchantments, definição/registro)
- `REVALIDATION-LOT-2-EQUIPMENT-ITEMS-SYSTEMS-1.1.3.md` — Sub-lote 2D complementary evidence (28/28, registro/owner/ID; ACItemRegistry = equivalência funcional)

## Tools

- JDK 21, `javap`, `jar`, Python/py, Git, GitHub CLI, MCP
- `tools/vineflower.jar` (decompilation support)
- `PYTHONUTF8=1` / `python -X utf8` for Windows-encoding-affected tests

## Next Steps

1. **Analyze Lot 2 objects individually:** Per-object causal chains, class/resource hash comparison, ZIP verification.
2. **Document 1.1.3 contracts:** Complementary per-object/shared-but-unequivocally-linked evidence.
3. **Update indexes/ledger:** Reflect per-object outcomes.
4. **Run validators locally:** `PYTHONUTF8=1` / `python -X utf8` for Windows-encoding-affected tests.
5. **Commit/push non-destructively:** Branch `catalog/opencode-alexscaves-113-lot2-causal`.
6. **Open PR:** Update indexes/ledger/cross-version status only with proven per-object outcomes.
7. **Confirm mandatory gates:** Remote HEAD, merge when eligible.
8. **Preserve seals:** Do not mutate 1.0.10 fichas; add 1.1.3 complementary evidence.

## Progress Tracking

- [x] Lot 1 completed (PR #1338 merged, HEAD `44e789306`)
- [x] Lot 2 analysis completed (Sub-lots 2A, 2B, 2C, 2D revalidated)
- [x] Sub-lote 2A actions: 3/3 causal equivalence proven (dossiê com métodos/descritores/limites de tick consolidados)
- [x] Sub-lote 2B damage types: 6/6 contracts proven (complementary doc written)
- [x] Sub-lote 2C enchantments: 38/38 definição/registro comprovados (JSON idênticos + keys ACEnchantmentRegistry; consumidores referenciados por owner selado)
- [x] Sub-lote 2D equipment, items & systems: 28/28 contratos de registro/owner/ID comprovados; `ACItemRegistry` = equivalência funcional (hash diferente), não identidade binária
- [x] 1.1.3 complementary evidence for all Lot 2 sub-lots documented (sem doc auxiliar órfão contabilizado como objeto)
- [x] Indexes/ledger reconciliados
- [ ] Validators run
- [ ] PR updated / gates verdes
- [ ] Merge
