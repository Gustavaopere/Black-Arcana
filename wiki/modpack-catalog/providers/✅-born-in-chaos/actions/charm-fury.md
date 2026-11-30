# Charm of Fury

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:charmof_fury`
- Trigger: direct charm activation with Ethereal Spirit
- State: `COUNTED_EXACT`

## Semantic identity

Activates the provider Fury/Rampage buff action and associated restoration.

## Exact acquisition

Exact Missionary/Missionary Raider loot plus rare-loot tags.

## Boundary

Effect duration and restoration details remain provider settlement.

Born in Chaos remains authority for item availability, Magic Depletion, effect duration, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, 11842184 bytes, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Comandos: `javap -classpath '<JAR>' -p -c -constants net.mcreator.borninchaosv.item.CharmofFuryItem` e `...procedures.CharmofFuryproProcedure`. Para `born_in_chaos_v1:charmof_fury` o bytecode SHA-exato prova: **ativação** — Item.use(Level,Player,InteractionHand) -> super.use then Procedure.execute(level,x,y,z,Entity,ItemStack); **gate** — entity != null; entity instanceof Player; Player.getInventory().contains(new ItemStack(BornInChaosV1ModItems.ETHEREAL_SPIRIT)); otherwise return with no effect; **custo/durabilidade** — Player.getInventory().clearOrCountMatchingItems(predicate == ETHEREAL_SPIRIT, 1, inventoryMenu.getCraftSlots()) -> removes exactly 1 Ethereal Spirit e Enchantments.UNBREAKING level > 0 and Math.random() < 0.5d -> skip ItemStack.hurtAndBreak; otherwise hurtAndBreak(1) on ServerLevel (both consumer lambdas are empty); **cooldown** — 1200 ticks; **efeitos** — `BornInChaosV1ModMobEffects.MEDIUM_RAMPAGE` por 1800 ticks, amplifier 0 (provider-owned DeferredHolder effect; downstream behavior is provider authority); `MobEffects.REGENERATION` por 20 ticks, amplifier 3 (vanilla Regeneration IV convention (amplifier 3)); **som** — `born_in_chaos_v1:charm_of_rage_use` (0.6f); **lado/efeito aceito** — LivingEntity effects applied only when !LivingEntity.level().isClientSide() (server); **animação** — LivingEntity.swing(MAIN_HAND,true) if main-hand item is the charm; else swing(OFF_HAND,true) if off-hand item is the charm. São operandos literais do JAR 1.7.6, não valores medidos em jogo; o valor efetivo depende de loot/config carregados e do runtime do provider. [Dossiê SHA-exato compartilhado](../EXACT-1.7.6-BYTECODE-CHARM-CONTRACTS.md). Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado.
