# Icy Splash

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:frostbitten_blade` + `born_in_chaos_v1:icy_sweetness`
- Trigger: direct right-click active ability
- State: `COUNTED_EXACT`

## Semantic identity

Both owners invoke the same provider active procedure, which applies the radial Bone Chilling/freeze action and cooldown.

## Exact acquisition

Exact provider recipes for both owners.

## Boundary

Because both items call the same active procedure, this remains one shared semantic root; Nightmare-set scaling is a parameter.

Born in Chaos remains authority for item availability, Magic Depletion, projectiles/entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê de contratos de utilitários](../EXACT-1.7.6-BYTECODE-INVOCATION-UTILITY-CONTRACTS.md), `javap -p -c -constants` no JAR SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`.
- **Owners:** `FrostbittenBladeItem` (1100 usos) e `IcySweetnessItem` (2000 usos) são `SwordItem` com `createAttributes(TOOL_TIER,5.0f,-2.6f)`, `fireResistant`, reparo `DARK_METAL_INGOT` + `PERMAFROST_SHARD`. Ambos chamam os mesmos dois procedimentos; uma raiz, dois owners.
- **Ativação:** cooldown `240` em `itemstack.getItem()` e `hurtAndBreak(1)`; sons `entity.player.hurt_freeze` `0.8/1.0` e `krampus_blow` `0.6/1.0`; partículas no usuário `SNOWCLOUD` 25, `WANINGSNOWFLAKE` 14, `LITTLESNOWFLAKE` 17.
- **AOE:** raio `3.75`, exceto o próprio usuário e tamables domesticados. Sem conjunto: dano FREEZE `amp+2`, `BONE_CHILLING` 240 com `amp+1` se `amp<6`, clamp em 6. Com conjunto: `amp+4`, 240 com `amp+2` se `amp<=5`, clamp em 6. Por alvo, 7 `LITTLESNOWFLAKE` e 4 `WANINGSNOWFLAKE`.
- **Acerto da espada:** exclui `KrampusEntity`/`KrampusHenchmanEntity`; sem `BONE_CHILLING` → `240,0`; amp `>=6` → `80,6`; amp `<6` → duração `atual-5`, amp `atual+1`. `BONE_CHILLING` é `HARMFUL`, cor `-3611673`, `MOVEMENT_SPEED -0.1` `ADD_MULTIPLIED_BASE`.
- **Limite:** contrato estático certificado; nenhum `MAGIC_DEPLETION`, hook mutador, efeito aceito em servidor ou QA físico homologado. `NO_MUTATION` mantido.
