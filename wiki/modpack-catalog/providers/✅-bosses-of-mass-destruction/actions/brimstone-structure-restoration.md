# Brimstone Structure Restoration

- Provider: **Bosses of Mass Destruction** (`bosses_of_mass_destruction`)
- Version: `1.3.3`
- Exact physical/publisher SHA-1: `446ff63afb858ad49149d24b72541739de83d38d`
- Owner item: **Brimstone Nectar**
- Semantic type: deliberate supernatural structure-restoration action
- State: `COUNTED_EXACT`

## Identity and trigger

Deliberate use of Brimstone Nectar near an eligible BOMD structure invokes the provider's structure restoration/reset path.

The semantic identity is the player's restoration action. Structure scanning, scheduler work and subsequent block changes are settlement stages of the same root.

## Settlement

Exact artifact evidence closes that the provider:

- resolves eligible nearby BOMD structures;
- schedules provider-owned structure-repair operations;
- applies provider cooldown/effect settlement;
- consumes one Brimstone Nectar outside creative mode;
- records item use.

No separate semantic identity is minted for each repaired block, scheduled phase, particle or sound.

## Exact acquisition

Exact shapeless recipe uses only:

- Netherite Scrap;
- Dragon's Breath;
- Ghast Tear.

Because the recipe depends only on vanilla materials, catalog-level normal acquisition does not inherit another BOMD boss/config gate.

## Reachability disposition

The exact item action and exact recipe are closed. This root is therefore `COUNTED_EXACT`.

## Evidence boundary

Eligible-structure details, cooldown duration and repair timing are not expanded beyond the exact facts retained by the artifact audit.

Source: `../EXACT-1.3.3-ARTIFACT-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê de contratos nível 2](../EXACT-1.3.3-BYTECODE-ACTION-CONTRACTS.md), `javap -p -c -s` no JAR SHA-1 `446ff63afb858ad49149d24b72541739de83d38d`. A ficha fina acima resume o contrato; operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `BMDItems.lambda$static$8` constrói `BrimstoneNectarItem` com `Properties.rarity(RARE).fireResistant()` e lista imutável de quatro reparos — `GauntletStructureRepair`, `LichStructureRepair`, `ObsidilithStructureRepair`, `VoidBlossomStructureRepair` (offsets 285-306): quatro consumidores da **mesma** raiz, não quatro identidades. `use` exige `ServerLevel`; `findStructuresToRepair` mantém só `StructureStart.isValid() && repair.shouldRepairStructure(...)` (offsets 9-50, 186-203).
- **Dano/feitos:** `scheduleStructureRepair` agenda `TimedEvent(...,30)` (offset 104). Cada reparo: `Obsidilith` — 16 eventos `i*5` (`i=0..15`), só `i==0` repõe `OBSIDILITH_SUMMON_BLOCK`, gate `distanceToSqr < 10000.0d` (offsets 55-67, 75-106, 199-207); `Gauntlet` — `SEALED_BLACKSTONE` em `x,z=-1..1, y=0..4` + cruz `GAUNTLET_BLACKSTONE`, `GAUNTLET_REVIVE_SPARKLES` count `100`, gate `distanceToSqr < 10000.0d`; `Lich` — 4 altares em `±6` com `SOUL_FLAME` count `10`, gate altar west ausente/`distanceToSqr < 10000.0d`; `VoidBlossom` — `VoidBlossomReviveS2CPacket` + `TimedEvent(...,60)` repondo `VOID_BLOSSOM_SUMMON_BLOCK`, gate `distanceToSqr < 10000.0d`.
- **Custo/limite:** som `BRIMSTONE/NEUTRAL`, cooldown `80` ticks, `SendVec3S2CPacket(position, VecId.BrimstoneParticleEffect.ordinal())`, `shrink(1)` fora criativo e `awardStat(ITEM_USED)` (offsets 63-136). Contrato estático certificado; nenhum hook mutador, reparo aceito em servidor, QA físico ou homologação integral. `NO_MUTATION` mantido.
