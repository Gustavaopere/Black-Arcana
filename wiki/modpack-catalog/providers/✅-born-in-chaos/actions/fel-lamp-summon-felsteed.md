# Fel Lamp — Summon Felsteed

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:fel_lamp`
- Trigger: use on a block with filled lamp state
- State: `COUNTED_EXACT`

## Semantic identity

Summons provider `RIDING_FELSTEED` and settles lamp/Magic Depletion state.

## Exact acquisition

Exact provider recipe plus Pumpkinhead loot.

## Boundary

Capturing/refilling a Felsteed spirit into the empty lamp is setup/state preparation, not a second root.

Born in Chaos remains authority for item availability, Magic Depletion, summoned entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, 11842184 bytes, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Comandos: `javap -classpath '<JAR>' -p -c -constants net.mcreator.borninchaosv.item.FelLampItem`, `...procedures.FelLampPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure`, `...procedures.RidingFelsteedPriNazhatiiPravoiKnopkiNaSushchnostProcedure` e `...procedures.FelsteedParProcedure`. Para `born_in_chaos_v1:fel_lamp` o bytecode SHA-exato prova:

- **Ativação:** `FelLampItem.useOn(UseOnContext)` → `super.useOn` → `FelLampPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure.execute(level,x,y,z,player)`, descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;)V`. Item `RARE`, `fireResistant`.
- **Gate:** mão principal `== FEL_LAMP` (35-41); `LivingEntity` sem `MAGIC_DEPLETION` (61-67); `y+1.canOcclude()==false` (77-88) e `y+2.canOcclude()==false` (94-111). Falha retorna sem efeito.
- **Custo/troca:** `swing(MAIN_HAND,true)`; `shrink(1)` na mão principal; mão principal passa a conter stack de contagem 1 de `EMPTY_FEL_LAMP`; `Inventory.setChanged()` para `Player` (131-240). Cooldown **30** aplicado ao item **vazio**, não ao item gasto.
- **Summon:** `RIDING_FELSTEED` via `MobSpawnType.MOB_SUMMONED` em `(x+0.5,y+1,z+0.5)`, `setYRot(nextFloat()*360)` (254-313).
- **Som/partículas:** `entity.skeleton_horse.ambient`, NEUTRAL, `1.3f/0.8f`; `ParticleTypes.SMOKE` **10** e provider `ANIM_FIRE` **12**, ambos spread `0.3/0.3/0.3`, speed `0.1` (324-421); `addCooldown(EMPTY_FEL_LAMP,30)` (548). Nenhum `MAGIC_DEPLETION` é aplicado por esta raiz.
- **Correção semântica (+0):** a frase "settles lamp/Magic Depletion state" da ficha fina é rótulo do audit. No bytecode a lamparina **cheia não aplica** `MAGIC_DEPLETION`. Quem aplica é a liquidação de captura `RidingFelsteedPriNazhatiiPravoiKnopkiNaSushchnostProcedure`: com `ETHEREAL_SPIRIT` e sem `MOVEMENT_SPEED`, consome 1 espírito, cooldown 20, som `entity.horse.eat` `0.6f/0.8f` e `MOVEMENT_SPEED` 2400 ticks amplifier 2 (`visible=false,ambient=false`); com `EMPTY_FEL_LAMP` e shift, consome a lamparina, descarta a entidade (`Entity.discard`), toca `block.lantern.place` `0.9f/0.8f` e `entity.skeleton_horse.ambient` `0.6f/0.6f`, emite 10 `SMOKE`, repõe `FEL_LAMP`, cooldown 30 e `MAGIC_DEPLETION` 30 ticks amplifier 0. `FelsteedParProcedure` é ciclo per-tick da montaria, não nova raiz.

São operandos literais do JAR 1.7.6, não valores medidos em jogo; o valor efetivo depende de loot/config carregados e do runtime do provider. Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado. [Dossiê SHA-exato compartilhado](../EXACT-1.7.6-BYTECODE-INVOCATION-SUMMON-CONTRACTS.md).
