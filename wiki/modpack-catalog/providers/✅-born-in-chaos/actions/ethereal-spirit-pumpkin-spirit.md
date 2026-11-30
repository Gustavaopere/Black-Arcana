# Ethereal Spirit — Pumpkin Spirit Animation

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:ethereal_spirit`
- Trigger: use on the provider Evil/Flaming Evil Pumpkin structure surface
- State: `COUNTED_EXACT`

## Semantic identity

Consumes the spirit/block preparation and materializes provider `PUMPKIN_SPIRIT`.

## Exact acquisition

Exact current loot across multiple provider spirit entities.

## Boundary

Structure preparation and the materialized entity are setup/outcome of one transformation root.

Born in Chaos remains authority for item availability, Magic Depletion, summoned entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, 11842184 bytes, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Comandos: `javap -classpath '<JAR>' -p -c -constants net.mcreator.borninchaosv.item.EtherealSpiritItem`, `...procedures.EtherealSpiritPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure`, `...item.BottleOfMagicalEnergyItem`, `...procedures.EtherealSpiritPlayerFinishesUsingItemProcedure` e `...potion.MagicDepletionMobEffect`. Para `born_in_chaos_v1:ethereal_spirit` o bytecode SHA-exato prova:

- **Ativação:** `EtherealSpiritItem.useOn(UseOnContext)` chama `super.useOn` e então `EtherealSpiritPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure.execute(level,x,y,z,player)`. Descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;)V`. Item `stacksTo(64)`, `Rarity.COMMON`.
- **Gate (todos obrigatórios):** mão principal `== ETHEREAL_SPIRIT` (38-41); bloco clicado é `CARVED_PUMPKIN`/`JACK_O_LANTERN`/`EVIL_CARVED_PUMPKIN`/`FLAMING_EVIL_PUMPKIN` (57-135); `y-1 == HAY_BLOCK` (153-159); `y-2` e `y-3`, cada um, um de `DARK_OAK_LOG`/`STRIPPED_DARK_OAK_LOG`/`DARK_OAK_WOOD`/`STRIPPED_DARK_OAK_WOOD` (171-367); `y-4.canOcclude()==true` (379-390). Falha retorna sem efeito.
- **Efeito primário:** `swing(MAIN_HAND,true)`; para `ServerPlayer`, concessão de todos os critérios restantes de `born_in_chaos_v1:scarecrow` via `PlayerAdvancements.award` (437-518); `destroyBlock(pos,false)` em y, y-1, y-2 e y-3 (530-585); `shrink(1)` na mão principal (622); spawn de `PUMPKIN_SPIRIT` em `(x+0.5,y-3,z+0.5)` via `MobSpawnType.MOB_SUMMONED`, `setYRot(nextFloat()*360)` (767-827).
- **Som/partículas:** `entity.phantom.ambient`, `SoundSource.NEUTRAL`, volume `0.5f`, pitch `1.0f` (`playSound` servidor / `playLocalSound` cliente); `ParticleTypes.COMPOSTER` **10** em `(x,y,z)`, spread `0.5/0.5/0.5`, speed `1.0`.
- **Consumidor de estado (+0):** `BottleOfMagicalEnergyItem.finishUsingItem` chama `EtherealSpiritPlayerFinishesUsingItemProcedure.execute(entity)`, que remove `MAGIC_DEPLETION`, `MobEffects.DIG_SLOWDOWN` e `MobEffects.WEAKNESS` de um `LivingEntity`. `MagicDepletionMobEffect` é `HARMFUL`, cor `-11918299`, cura `EffectCures.PROTECTED_BY_TOTEM`. Esta raiz não aplica `MAGIC_DEPLETION`.

São operandos literais do JAR 1.7.6, não valores medidos em jogo; o valor efetivo depende de loot/config carregados e do runtime do provider. A frase "materializes provider PUMPKIN_SPIRIT" da ficha fina é rótulo semântico do audit; o bytecode prova o wiring, os gates de estrutura, a concessão de advancement e o summon. Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado. [Dossiê SHA-exato compartilhado](../EXACT-1.7.6-BYTECODE-INVOCATION-SUMMON-CONTRACTS.md).
