# Earthdive Wall Teleport

- Provider: **Bosses of Mass Destruction** (`bosses_of_mass_destruction`)
- Version: `1.3.3`
- Exact physical/publisher SHA-1: `446ff63afb858ad49149d24b72541739de83d38d`
- Owner item: **Earthdive Spear**
- Provider settlement seam: `WallTeleport`
- Semantic type: deliberate supernatural traversal action
- State: `COUNTED_EXACT`

## Identity and trigger

The Earthdive Spear exposes provider item-use surfaces including charge/use/release handling. Charged release delegates to the provider's `WallTeleport` behavior.

The semantic root is the deliberate short-range wall-teleport action. Charge state, animation and downstream teleport effects are parts of this same identity.

## Settlement

Exact artifact evidence closes a provider-owned attempt to teleport the user through solid geometry at short range.

No additional teleport identity is created by the resulting position change, feedback or cooldown/state machinery.

## Exact acquisition

Exact shaped recipe uses:

- Obsidian Heart;
- Void Thorn;
- Stick.

Exact provider data supplies:

- **Obsidian Heart** in the Obsidilith arena chest;
- **Void Thorn** in Void Blossom entity loot.

The exact Void Blossom arena logic automatically spawns that boss when a player enters the arena proximity. That automatic proximity spawn is world/boss lifecycle and is not counted as a deliberate player summon.

## Reachability disposition

The recipe and both provider-native ingredient routes are closed at catalog level. Therefore Earthdive Wall Teleport is strict-counted as `COUNTED_EXACT`.

## Evidence boundary

The card does not invent teleport distance, charge duration, cooldown or collision edge cases beyond what the exact audit retained.

Source: `../EXACT-1.3.3-ARTIFACT-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê de contratos nível 2](../EXACT-1.3.3-BYTECODE-ACTION-CONTRACTS.md), `javap -p -c -s` no JAR SHA-1 `446ff63afb858ad49149d24b72541739de83d38d`. A ficha fina acima resume o contrato; operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `EarthdiveSpear.getUseDuration` = `72000` (offset 190); `isCharged` = `72000 - remaining >= 10` (offsets 175-183). `releaseUsing` exige `Player`, carga positiva, `!isClientSide` e `ServerLevel` (offsets 5-41); primeira tentativa com `getLookAngle()/getEyePosition()`, segunda com `getEyePosition().add(0,-1.0,0)` (offsets 54-99).
- **Dano/feitos:** `WallTeleport.getTeleportStart` varre até `3.0d` até bloco `isRedstoneConductor` (offsets 54-92); `getTeleportEnd` varre até `20.0d`, exige `state.isAir()` **e** `above().isAir()`, rejeita `defaultDestroyTime < 0.0F` (offsets 99-150); `teleportTo` chama `Entity.teleportTo(pos+(0.5,0,0.5))` (offsets 157-175).
- **Custo/limite:** por teleporte aceito, `hurtAndBreak(1,MAINHAND)` + `awardStat(ITEM_USED)` (offsets 105-124), som `EARTHDIVE_SPEAR_THROW/PLAYERS/1.0` (offsets 127-155) e partícula `EARTHDIVE_INDICATOR` offsets `0.15d`/`4.0d`, speed `0.07d` (offsets 139-167). Contrato estático certificado; nenhum hook mutador, teleporte aceito em servidor, QA físico ou homologação integral. `NO_MUTATION` mantido.
