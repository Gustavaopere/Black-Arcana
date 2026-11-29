# Ars Additions — Arcane Permanence

Status: `SOURCE-PINNED 21.3.0 / FORCE-LOADING PROVIDER RITUAL / RUNTIME QA REQUIRED`

- Registry id: `ars_additions:ritual_chunk_loading`
- Display name: Arcane Permanence
- Source class: `RitualChunkLoading`

## Provider-native behavior

This ritual is explicitly a chunk force-loader. It captures the activating player UUID, derives a square chunk set from a configurable chunk-radius, and delegates load/unload state to provider `ChunkLoadingData`.

The source periodically reasserts loading every 20 ticks and releases chunks when Source is needed, the ritual status changes, it ends or is destroyed. Activating player identity and elapsed ticks are persisted in ritual NBT.

## Source-default configuration

- Source cost enabled: yes.
- Repeating cost: yes.
- Cost: 10,000 Source.
- Cost interval: 24,000 ticks (one Minecraft day).
- Initial radius: 0 chunks, i.e. a 1×1 chunk footprint.
- Incremental radius: disabled by default.
- Increment item: `ars_nouveau:source_gem_block`.
- Maximum incremental increases: 1.
- Activating player required online: yes in config; effective enforcement is a provider runtime QA item beyond this class.
- Per-player ritual limit: effectively unbounded by default (`Integer.MAX_VALUE`).
- Chunk-loading logging: disabled.

The ritual's `canStart` also checks provider `ChunkLoadingData.countChunks(...)` against the configured player limit.

## Black Arcana safety boundary

Black Arcana's architecture remains no-force-load by default. This provider ritual does not create an entitlement for Black Arcana casts/domains to load chunks. Any future observation/compatibility bridge must respect provider ownership and must not widen Black Arcana's Stage 04/07.06 loaded-chunk contracts.

Source checkpoint: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4` (`RitualChunkLoading`, `ServerConfig`).

## Engenharia para perks — execução exata 21.3.0

- **Classe pinada:** [`RitualChunkLoading.java`](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/common/ritual/RitualChunkLoading.java); commit `91f102a90dc058cf40e4eac5a67a881e48b856b4`, versão de source 21.3.0.
- **Chunk set formula:** `getChunks()` centers on `new ChunkPos(getPos())` and includes every x/z coordinate from `center-radius` through `center+radius`; square cardinality `(2*radius+1)^2`. `getRadius()` uses `chunkloading_initial_radius` and, only when incremental enabled, adds `getConsumedCount()` clipped by `chunkloading_radius_increment_max` based on **number of matching consumed stacks**, not their summed item counts.
- **Lifecycle:** `canStart` obtains activating player (explicit or nearest within 5), checks `chunkloading_player_limit > ChunkLoadingData.countChunks(server,UUID)`. `onStart` calls `setNeedsSource(consumesSource())`. In `tick`, `needsSourceNow()` unloads and returns, otherwise increments `ticksSinceStart`, calls `setChunkLoaded(true)` every 20 ticks; under repeat-cost config and interval sets `setNeedsSource(true)`.
- **Release/persistence:** `onStatusChanged(status)` calls `setChunkLoaded(status)`; `onEnd` and `onDestroy` set `false`. NBT saves `ticksSinceStart` and `activatedPlayer`. Underlying `ChunkLoadingData.updateChunk` is provider authority; no other mod should release/extend tickets by direct mutation.
- **Risk:** default no force loading in Black Arcana remains absolute; these are **Ars Additions-owned** chunks. Config interval must be nonzero to avoid modulo-zero if externally changed; runtime configuration QA required. No RPG perk may increase force-load radius without explicit authorization and budget.
- **Estado:** ✅ classe versionada e entrada source-audited; ⚠️ diferença host Ars 5.13.1 versus build baseline 5.11.2, config instalada, helpers/callback, runtime e Survival ainda não aprovados; ⛔ nenhuma perk RPG/adaptador Black Arcana foi implementado ou testado. Não duplicar mana, Source, inventário ou resolução do provider.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 21.3.0); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete campos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_additions-1.21.1-21.3.0.jar`, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` (1458261 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`.
- Identidade binária: [5 raízes mágicas exatas](../HOST-GLYPH-IDS-EXACT-5.13.1.md) e [chamadas de registro no JAR](../BINARY-REGISTRATION-21.3.0.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:ritual_chunk_loading` (`RitualChunkLoading`); `RESOURCE_LOCATION` construído diretamente no provider. | [HOST-GLYPH-IDS-EXACT-5.13.1](../HOST-GLYPH-IDS-EXACT-5.13.1.md) |
| Comportamento | Force-loader de chunks: captura player ativador, deriva conjunto quadrado e delega tickets a `ChunkLoadingData`; reafirma a cada 20 ticks e libera em condições definidas. | esta ficha |
| Parâmetros e escala | Custo 10000 Source / 24000 ticks; cardinalidade `(2*radius+1)^2`; radius inicial 0; incremento máx. 1; limite por player `Integer.MAX_VALUE`. | esta ficha |
| Alvo, área, duração | Não é alvo de spell: geometria de chunks é provider-owned; persistência de `ticksSinceStart` e `activatedPlayer` em NBT. | esta ficha |
| Custos e aprendizagem | Custo repetível de Source configurável; config efetiva, intervalo e imposição de player online NÃO VERIFICADOS. | esta ficha |
| Integração e autoridade | Tickets são de propriedade Ars Additions; politique no-force-load do Black Arcana permanece absoluta; nenhum perk amplia radius sem autorização; fail-closed. | [PERK-ENGINEERING-MATRIX-21.3.0](../PERK-ENGINEERING-MATRIX-21.3.0.md) |
| Grau de validação | Source imutável + identidade compilada no artefato SHA-exato; runtime de chunk tickets, config e QA pendentes. | [BINARY-REGISTRATION-21.3.0](../BINARY-REGISTRATION-21.3.0.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
