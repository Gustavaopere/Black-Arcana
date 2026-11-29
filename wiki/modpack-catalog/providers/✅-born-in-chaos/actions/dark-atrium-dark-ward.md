# Dark Atrium — Dark Ward

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:dark_atrium`
- Trigger: direct item activation
- State: `COUNTED_EXACT`

## Semantic identity

Grants provider `DARK_WARD`; the later lethal-damage response is downstream state settlement.

## Exact acquisition

Exact provider recipe `dark_atrium_craft`.

## Boundary

The ward response after activation does not create a second semantic root.

Born in Chaos remains authority for item availability, Magic Depletion, summoned entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, 11842184 bytes, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Comandos: `javap -classpath '<JAR>' -p -c -constants net.mcreator.borninchaosv.item.DarkAtriumItem` e `...procedures.DarkAtriumPriShchielchkiePKMProcedure` (mais os consumidores listados no dossiê). Para `born_in_chaos_v1:dark_atrium` o bytecode SHA-exato prova:

- **Ativação:** Item.use(Level,Player,InteractionHand) -> super.use then Procedure.execute(level,x,y,z,Entity,ItemStack). Descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V`.
- **Gate:** entity != null; skipped when the entity is a LivingEntity already holding DARK_WARD (hasEffect at offset 21-29).
- **Custo/cooldown:** ItemStack.shrink(1) on the used stack; if entity is a Player, ItemCooldowns.addCooldown(item,100 ticks).
- **Efeito primário:** if entity is a LivingEntity and its level is not client-side: addEffect(new MobEffectInstance(DARK_WARD,72000,0)) — 72000 ticks, amplifier 0, server only.
- **Som e animação:** server Level.playSound / client Level.playLocalSound at player position: born_in_chaos_v1:charm_of_protection_use, SoundSource.NEUTRAL, volume 1.0f, pitch 0.7f. LivingEntity.swing(MAIN_HAND,true) when the main-hand item equals the used ItemStack.getItem(); else swing(OFF_HAND,true) for the off-hand equivalent.
- **Partículas:** on ServerLevel: BornInChaosV1ModParticleTypes.DARKMATTER, 5 particles at (x,y+1,z), spread (0.3,0.3,0.3), speed 0.2.
- **Consumidor/efeito provider:** DarkWardMobEffect is BENEFICIAL (color -15333873) with an empty fillEffectCures override (no provider-registered cure); no per-tick or attribute hook is declared in the effect class.
- **Liquidação da mesma raiz:** DarkWardActivProcedure.onEntityDeath(LivingDeathEvent) forwards the event/victim/position. Its private execute() requires a LivingEntity with DARK_WARD: cancels the event when it implements ICancellableEvent, calls setHealth(10.0f), removes DARK_WARD and, server-side, applies MobEffects.DAMAGE_RESISTANCE for 100 ticks at amplifier 3 (visible=false, ambient=false). Sounds born_in_chaos_v1:lifestealer_scream_ap (1.0f/1.0f) and item.trident.thunder (1.0f/0.8f); DARKMATTER particles 10 at (x,y+1,z), spread (0.4,0.4,0.4), speed 0.3. An AABB at (x,y,z) inflated by 5.0 gathers entities sorted by distanceToSqr; every Monster takes 10.0f WITHER damage and, server-side, receives provider LIFESTEAL for 260 ticks at amplifier 0, plus 4 DARKMATTER particles at its position (spread 0.3/0.2/0.3, speed 0.1).
- **Downstream do efeito aplicado:** LifestealMobEffect is HARMFUL (color -7726815); onEffectStarted calls LifestealPriNalozhieniiEffiektaProcedure: when health > 2f, HARD difficulty subtracts 2.0f and NORMAL subtracts 1.0f; a WITHER effect with duration equal to the remaining LIFESTEAL duration (260 ticks on application) is applied server-side; Players additionally get causeFoodExhaustion(1.5f). The effect's separate per-tick procedure is provider effect lifecycle and is not traced in this lot.
- **Hook de craft:** DarkAtriumItem.onCraftedBy calls DarkAtriumPriPoluchieniiPriedmietaPoRietsieptuProcedure, which awards all remaining criteria of advancement born_in_chaos_v1:protectedby_darkness to a ServerPlayer when that advancement exists.

São operandos literais do JAR 1.7.6, não valores medidos em jogo; o valor efetivo depende de loot/config carregados e do runtime do provider. The ward response is settlement of the same activated root, not a second semantic identity. The applied LIFESTEAL per-tick lifecycle, config/loot actually loaded and runtime damage acceptance remain outside this static claim. [Dossiê SHA-exato compartilhado](../EXACT-1.7.6-BYTECODE-WARD-CONTRACTS.md). Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado.
