# Stormcaller's Horn — Snow Storm

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:stormcallers_horn`
- Trigger: item use/release completion
- State: `COUNTED_EXACT`

## Semantic identity

Applies provider `SNOW_STORM`; Nightmare-set state modifies duration/cooldown of the same invocation.

## Exact acquisition

Exact provider recipe `stormcallers_horn_craft`.

## Boundary

Duration/cooldown modifiers and the resulting storm state are settlement of one invocation.

Born in Chaos remains authority for item availability, Magic Depletion, projectiles/entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê de contratos de utilitários](../EXACT-1.7.6-BYTECODE-INVOCATION-UTILITY-CONTRACTS.md), `javap -p -c -constants` no JAR SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`.
- **Classe/wiring:** `StormcallersHornItem` (`durability=150`, `Rarity.COMMON`, `UseAnim.BOW`, duração de uso `60`); `use` toca `krampus_horn_use` NEUTRAL `1.0/1.0` se não há cooldown; `finishUsingItem` e `releaseUsing` chamam `StormcallersHornPriZaviershieniiIspolzovaniiaProcedure.execute`.
- **Gate e parâmetros:** exige `entity != null` e ausência de `SNOW_STORM`. Conjunto completo Nightmare (`HEAD/CHEST/LEGS/FEET`) → cooldown `1000`, `hurtAndBreak(1)` e `SNOW_STORM` `900` ticks amp `0`; sem conjunto → `1500`, `hurtAndBreak(1)` e `800` ticks amp `0`.
- **Consumidor (+0):** `SnowStormMobEffect` é `BENEFICIAL`, cor `-4198145`; `onEffectStarted` aplica animação `"rage"` somente a `KrampusEntity`. O per-tick (`freezing` 40→0, AOE raio `3.75`, dano FREEZE `1.0`–`4.0` por amplifier de `BONE_CHILLING`, congelamento de água/kelp/seagrass em `FROSTED_ICE`) pertence à mesma raiz.
- **Limite:** contrato estático certificado; nenhum `MAGIC_DEPLETION`, hook mutador, aceitação de efeito em servidor ou QA físico homologado. `NO_MUTATION` mantido.
