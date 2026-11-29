# Bonescaller Staff — Controlled Summon

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:bonescaller_staff`
- Trigger: use on a block while provider admission permits summoning
- State: `COUNTED_EXACT`

## Semantic identity

Summons provider-controlled Baby Skeletons or the Spiritual Assistant variant under provider equipment conditions, then settles Magic Depletion/durability.

## Exact acquisition

Exact provider recipe `staffofthe_summoner_k`.

## Boundary

Different minion quantity/type branches are parameters/results of the same summon action.

Born in Chaos remains authority for item availability, Magic Depletion, summoned entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê final de sacrifício/transmutação/invocação](../EXACT-1.7.6-BYTECODE-SACRIFICE-TRANSMUTATION-SUMMON-CONTRACTS.md), `javap -p -c -constants` no JAR SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`. A ficha fina acima resume o contrato; operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `BonescallerStaffItem extends Item implements GeoItem`, `durability(150)`, `fireResistant`, `Rarity.COMMON`; `useOn` → `StaffoftheSummonerPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure.execute`; `inventoryTick` → `BonescallerStaffKazhdyiTikVInvientarieProcedure.execute`; `onCraftedBy` concede `born_in_chaos_v1:compact_necromancy`.
- **Gate/ramos:** bloco clicado `canOcclude()`, bloco acima livre e portador sem `MAGIC_DEPLETION`; ao aceitar aplica `MAGIC_DEPLETION` `460,0` e `hurtAndBreak(1)`. 6 ramos = mão (principal/secundária) × equipamento (conjunto Nightmare completo → 3 `CONTROLLED_BABY_SKELETON`; sombrero → 2 `CONTROLLED_SPIRITUAL_ASSISTANT`; só cajado → 2 `CONTROLLED_BABY_SKELETON`). Spawns `MOB_SUMMONED` com `YRot` aleatório; sons `entity.skeleton.ambient` `1.0/1.0` e `entity.evoker.prepare_attack` `0.5/1.0`; partículas `POOF` 10 e `RITUAL` 6; NBT `geckoAnim=invocation_right/left`.
- **Consumidor/limite:** per-tick domestica controlados num AABB de raio `5.0`. `BonecallProcedure` **não** pertence a esta raiz (sua única referência no JAR é `SupremeBonescallerStage2Entity`, o chefe), conforme varredura de constantes registrada no dossiê. Contrato estático certificado; nenhum hook mutador, spawn aceito em servidor, QA físico ou homologação integral. `NO_MUTATION` mantido.
