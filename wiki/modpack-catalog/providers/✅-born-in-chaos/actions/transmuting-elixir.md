# Transmuting Elixir — Transmutation

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:transmuting_elixir`
- Trigger: right-click a supported provider block or entity
- State: `COUNTED_EXACT`

## Semantic identity

Transforms the target according to the provider's exact block/entity transformation table and consumes the elixir.

## Exact acquisition

Exact provider recipe `transmuting_elixirkraft`.

## Boundary

Block and entity handlers are target routes for the same transmutation action, not separate semantic roots.

Born in Chaos remains authority for item availability, Magic Depletion, projectiles/entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê final de sacrifício/transmutação/invocação](../EXACT-1.7.6-BYTECODE-SACRIFICE-TRANSMUTATION-SUMMON-CONTRACTS.md), `javap -p -c -constants` no JAR SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`. A ficha fina acima resume o contrato; operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `TransmutingElixirItem extends Item`, `stacksTo(64).fireResistant().rarity(EPIC)`; `useOn` → `TransmutingElixirPriShchielchkiePKMPoBlokuProcedure.execute`; rota entidade `TransmutingElixirclicProcedure` exige `sourceentity.getMainHandItem() == TRANSMUTING_ELIXIR`. `onCraftedBy` concede `born_in_chaos_v1:transmutalogy`.
- **Tabelas (uma raiz, 16 rotas):** 9 entidades → `BONE_IMP`, `BLOODY_GADFLY`, `HOGLIN`, `PHANTOM_CREEPER`, `ZOMBIE_BRUISER`, `SKELETON_THRASHER`, `INFERNAL_SPIRIT` (+ avanço `infernal_medicine`), `DIRE_HOUND_LEADER`, `CORPSE_FISH`, com exclusões explícitas de `Salmon`/`TropicalFish`/`Cod`; 7 blocos → `AIR`+`LORD_PUMPKINHEAD`, `FEL_SOIL`, `ANCIENT_DEBRIS`, `CRYING_OBSIDIAN`, `DIAMOND_BLOCK`, `HONEY_BLOCK`, `DARK_METAL_BLOCK`. Cada rota faz `shrink(1)`, som `zombie_clown_attack` NEUTRAL `1.0/1.0` e partículas `INTOXICATIND_BOMB_PART` 10.
- **Limite:** nenhum `MAGIC_DEPLETION` neste procedimento; contrato estático certificado, sem hook mutador, spawn/efeito aceito em servidor, QA físico ou homologação integral. `NO_MUTATION` mantido.
