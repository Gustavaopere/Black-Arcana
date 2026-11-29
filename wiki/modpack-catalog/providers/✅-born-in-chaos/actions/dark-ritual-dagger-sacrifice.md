# Dark Ritual Dagger — Sacrifice

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:dark_ritual_dagger`
- Trigger: provider player `EntityInteract` on an eligible animal/minion
- State: `COUNTED_EXACT`

## Semantic identity

Settles the provider sacrifice action and its `SACRIFICE`/benefit state together with dagger cooldown/durability.

## Exact acquisition

Exact provider recipe `dark_ritual_dagger_k`.

## Boundary

Target eligibility, benefit state, cooldown and durability remain settlement of this one action.

Born in Chaos remains authority for item availability, Magic Depletion, summoned entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê final de sacrifício/transmutação/invocação](../EXACT-1.7.6-BYTECODE-SACRIFICE-TRANSMUTATION-SUMMON-CONTRACTS.md), `javap -p -c -constants` no JAR SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`. A ficha fina acima resume o contrato; operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `DarkRitualDaggerItem` é `SwordItem` (`TOOL_TIER` 700 usos, speed `4.0`, bônus `0.0`, `INCORRECT_FOR_NETHERITE_TOOL`, enchant 20, reparo `DARK_METAL_INGOT` + `NIGHTMARE_CLAW`, `createAttributes(TOOL_TIER,5.0,-2.0)`, `fireResistant`); listener de interação → `DarkRitualDaggerPProcedure.execute`, com gate `entity!=null && sourceentity!=null`, `Player` e `!hasEffect(SACRIFICE)`.
- **Dano/feitos:** os 5 ramos aplicam `DamageTypes.GENERIC` `100.0F` e dão REGEN/DAMAGE_BOOST ao jogador: conjunto Nightmare + `Animal` `maxHealth<=15` → `1000,1`/`1000,1`; controlado → `500,1`/`500,1`; `Animal` `10<maxHealth<=15` → `500,1`/`500,0`; `Animal` `maxHealth<=10` → `300,0`/`300,0`; conjunto + controlado → `1500,1`/`1500,1`. Cada ramo aplica `SACRIFICE` `30,0`.
- **Custo/limite:** `hurtAndBreak(1)`, `addCooldown(DARK_RITUAL_DAGGER,30)`, swing `MAIN_HAND`, som `entity.iron_golem.damage` NEUTRAL `1.0/1.0`, `RITUAL` 15 (spread/speed `0.3`) e `SWAP` 1 (spread/speed `0.1`). `SacrificeMobEffect` é HARMFUL `-13882063`, oculto no inventário/GUI. Contrato estático certificado; nenhum hook mutador, dano aceito em servidor, QA físico ou homologação integral. `NO_MUTATION` mantido.
