# Ars Elemental 0.7.12.1 — familiars

Status: `4/4 HOLDERS SOURCE-PINNED / Firenando 50% CONFIRMED BY BYTECODE / WRAITH NEW IN 0.7.12.1 / RUNTIME QA PENDING`

All four holders are registered through Ars `FamiliarRegistry` via `ArsNouveauRegistry.registerFamiliars()` (bytecode PCs 0–71: Firenando, Wisp, Wraith, Squirrel).

## Firenando

Registry id: `ars_elemental:firenando_familiar`

Binding predicate: provider `FirenandoEntity` (`WraithEntity` is separate class).

Confirmed source behavior (0.7.12.1 bytecode, `scratch/ae-07121-reanchor/FirenandoFamiliar.javap.txt`):

- While alive and owned by the caster, Fire-school spell parts add `+2.0` damage modifier through `SpellModifierEvent`;
- `projectileGlyphs` = `new ArrayList<>()` in `<clinit>` (PCs 0–7), populated at runtime (not statically enumerated);
- `onCostCalc(SpellCostCalcEvent)`: `currentCost -= spell.getCost() * 0.5` → **50% base cost reduction** (`dmul 0.5`, `dsub`). The in-book description "20% less" is stale; bytecode is authoritative.
- Owner interaction with Magma Cream consumes one and grants Fire Resistance for 1200 ticks;
- Magma Block / Soul Sand can change the familiar visual variant.

**Divergence resolved:** Holder book description says 20% cost reduction; executable bytecode subtracts 50% of base spell cost. 0.7.12.1 bytecode confirms **50%**. `SpellCostCalcEvent` listener documented as potential mutation point only (NO_MUTATION).

## Wisp

Registry id: `ars_elemental:wisp_familiar`

Binding predicate: provider `WispEntity`.

Confirmed source behavior:

- Air-school spell parts add `+2.0` damage modifier for the owner;
- `movementGlyphs` populated with core Leap, Launch, Pull, Knockback, Blink and Glide;
- If the first spell part is in that list, source subtracts `spell.getCost() * 0.5` from current cost (50% reduction);
- Feeding a Flashing Pod grants owner Movement Speed I and Night Vision I for 6000 ticks and gives the familiar Movement Speed I for 6000 ticks;
- Supported dyes change the visual variant.

No divergence from 0.7.11.3 dossier; re-validated zero delta.

## Squirrel (renamed from Siren in 0.7.11.3)

Registry id: `ars_elemental:squirrel_familiar`

Binding predicate: provider `StarbuncleEntity` (was `MermaidEntity` in 0.7.10.1).

Confirmed source behavior:

- Water-school spell parts add `+2.0` damage modifier for the owner;
- The familiar cannot drown in fluid types;
- While the familiar is in water, every 60 ticks it refreshes Dolphin's Grace amplifier 1 for 600 ticks on both owner and familiar;
- Provider-supported color items change the familiar variant.

Re-validated zero delta from 0.7.11.3 dossier.

## Wraith — NOVO EM 0.7.12.1

Registry id: `ars_elemental:wraith_familiar`

Binding predicate: provider `WraithEntity` (`instanceof WraithEntity` in `WraithHolder` constructor).

Class: `alexthw.ars_elemental.common.familiar.WraithFamiliar extends FlyingFamiliarEntity implements ISpellCastListener` (`scratch/ae-07121-reanchor/WraithFamiliar.javap.txt`).

Confirmed source behavior:

- Extends `FlyingFamiliarEntity` (flight capability);
- Implements `ISpellCastListener` (hook for spell cast events);
- Registered by `WraithHolder` in `registerFamiliars()` at PCs 52–71 (fourth holder);
- No independent ficha: documented at provider level only, not a semantically independent root with autonomous certified behavior.

## Authority boundary

Familiar modifiers are Ars-owned event modifications (`SpellModifierEvent`, `SpellCostCalcEvent`, `ISpellCastListener`). Black Arcana must not add a second +2 school damage, duplicate cost discounts, or settle a new root cast when the same provider event is observed. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`, `fail-closed`.

## Re-anchor note (0.7.11.3 → 0.7.12.1)

Direct bytecode re-validation of 0.7.12.1 against 0.7.11.3 dossier:
- Firenando: 50% cost reduction confirmed by bytecode (`dmul 0.5`); book 20% is stale.
- Wisp, Squirrel: zero delta in constants, predicates, glyph lists.
- Wraith: new holder, new entity class, new registry entry.
- `registerFamiliars()` now registers 4 holders (was 3).
- Host AR 5.14.0 re-anchored: no familiar API changes affecting these holders.