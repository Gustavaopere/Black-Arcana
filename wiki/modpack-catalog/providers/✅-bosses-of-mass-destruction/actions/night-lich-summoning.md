# Night Lich Summoning

- Provider: **Bosses of Mass Destruction** (`bosses_of_mass_destruction`)
- Version: `1.3.3`
- Exact physical/publisher SHA-1: `446ff63afb858ad49149d24b72541739de83d38d`
- Setup/owner item: **Soul Star**
- Provider target: Chiseled Stone Altar network
- Semantic type: deliberate boss-summoning action
- State: `CONDITIONAL`

## Identity and trigger

`SoulStarItem.useOn` recognizes the provider's Chiseled Stone Altar setup. The deliberate semantic root is placing/using Soul Stars on the altar network to complete the provider summon arrangement.

The separate Soul Star `use` branch that launches a locator toward the Lich tower is navigation and is excluded from this action identity.

## Settlement

Exact artifact evidence closes that the provider:

- consumes/uses the Soul Star on the altar path;
- marks the relevant altar state as lit/filled;
- schedules Night Lich spawning once the required altar arrangement is satisfied.

Altar visuals, scheduler phases and resulting boss AI are downstream of this root.

## Config and production gate

Exact `LichConfig$SummonMechanic` bytecode exposes:

- `isEnabled` binary default: **true**;
- `numEntitiesKilledToDropSoulStar` binary default: **50**.

The provider's death-event handling reads `summonMechanic.isEnabled` before Soul Star progress/drop behavior.

The effective deployed value of `lichConfig.summonMechanic.isEnabled` is not captured. The source/binary default is not substituted for deployed state.

## Reachability disposition

The action identity and provider settlement are exact-current, but normal Soul Star production remains configuration-conditioned.

Therefore this root remains `CONDITIONAL` and contributes **+0 additional strict** until deployed config evidence closes the gate.

## Evidence boundary

Do not infer that the current world uses the binary default. The folder can remain ✅ cataloged while this individual action stays outside the strict numerator.

Source: `../EXACT-1.3.3-ARTIFACT-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê de contratos nível 2](../EXACT-1.3.3-BYTECODE-ACTION-CONTRACTS.md), `javap -p -c -s` no JAR SHA-1 `446ff63afb858ad49149d24b72541739de83d38d`. A ficha fina acima resume o contrato; operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `SoulStarItem.useOn` exige bloco `CHISELED_STONE_ALTAR` com `lit==false` (offsets 17-50); `ChiseledStoneAltarBlock.lit` tem default `false` (offsets 13-18, 30-35). `NeoEvents.onLivingDeath` exige `summonMechanic.isEnabled`, `DamageSource != null` e `getEntity() != null` antes de `LichKillCounter.afterKilledOtherEntity` (offsets 64-84).
- **Dano/feitos:** `serverSoulStarPlace` escreve `lit=true` (flag `2`), `shrink(1)`, gera posições `(12,0,0)`/`(6,0,6)` rotacionadas e conta altares `lit`; só com exatamente `3` agenda `TimedEvent(...,20)` e chama `spawnLich` (offsets 71-134, 222-240). `spawnLich` usa `HorizontalRangedSpawnPosition(15.0,30.0)` e `tryPlacement(200)`; fallback `center + xAxis*5.0` (offsets 142-218). `LichKillCounter`: `total % numEntitiesKilledToDropSoulStar == 0` → `SOUL_FLAME` count `15` + `spawnAtLocation(SOUL_STAR)` (offsets 32-100).
- **Custo/limite:** um Soul Star por altar (`shrink(1)`); gate de produção `NeoEvents` exige `isEnabled` (default binário `true`, mas **valor efetivo deployado não capturado**), `numEntitiesKilledToDropSoulStar` default `50`, 14 entity IDs padrão deduplicados via `HashSet` (offsets 60-139). Raiz permanece `CONDITIONAL` com `+0` estrito. Nenhum hook mutador, spawn aceito, QA físico ou homologação integral. `NO_MUTATION` mantido.
