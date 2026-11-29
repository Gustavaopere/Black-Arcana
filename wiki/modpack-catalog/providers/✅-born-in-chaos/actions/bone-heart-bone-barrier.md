# Bone Heart — Bone Barrier

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:bone_heart`
- Trigger: direct item use
- State: `COUNTED_EXACT`

## Semantic identity

Grants provider `BONE_BARRIER`, a one-hit protective ward.

## Exact acquisition

Exact provider recipe `bone_heart_k`.

## Boundary

The later protective response is settlement of the same activated ward, not a second action.

Born in Chaos remains authority for item availability, Magic Depletion, effect duration, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, 11842184 bytes, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Comandos: `javap -classpath '<JAR>' -p -c -constants net.mcreator.borninchaosv.item.BoneHeartItem` e `...procedures.BoneHeartPriShchielchkiePKMProcedure` (mais os consumidores listados no dossiê). Para `born_in_chaos_v1:bone_heart` o bytecode SHA-exato prova:

- **Ativação:** Item.use(Level,Player,InteractionHand) -> super.use then Procedure.execute(level,x,y,z,Entity,ItemStack). Descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V`.
- **Gate:** entity != null; skipped when the entity is a LivingEntity already holding BONE_BARRIER (hasEffect at offset 21-29).
- **Custo/cooldown:** ItemStack.shrink(1) on the used stack; if entity is a Player, ItemCooldowns.addCooldown(item,10 ticks).
- **Efeito primário:** if entity is a LivingEntity and its level is not client-side: addEffect(new MobEffectInstance(BONE_BARRIER,60000,0)) — 60000 ticks, amplifier 0, server only.
- **Som e animação:** server Level.playSound / client Level.playLocalSound at player position: entity.evoker.cast_spell, SoundSource.NEUTRAL, volume 0.8f, pitch 1.0f. LivingEntity.swing(MAIN_HAND,true) when main-hand item equals BornInChaosV1ModItems.BONE_HEART; else swing(OFF_HAND,true) for the off-hand equivalent.
- **Consumidor/efeito provider:** BoneBarrierMobEffect is BENEFICIAL (color -6119795), shouldApplyEffectTickThisTick returns true and applyEffectTick calls BoneBarrierKazhdyiTikVoVriemiaEffiektaProcedure; that procedure, server-side only, applies MobEffects.DAMAGE_RESISTANCE for 10 ticks, amplifier 4 (visible=false, ambient=false) on every tick while BONE_BARRIER remains.
- **Liquidação da mesma raiz:** BoneBarrierProProcedure.onEntityAttacked(LivingIncomingDamageEvent) forwards the victim/level/position; its private execute() removes BONE_BARRIER from a LivingEntity that has it and plays entity.turtle.egg_crack (NEUTRAL, 1.0f/1.0f) on server via playSound or on client via playLocalSound(x,y,z,...,false). It does not cancel the damage event and does not change health.

São operandos literais do JAR 1.7.6, não valores medidos em jogo; o valor efetivo depende de loot/config carregados e do runtime do provider. The thin-card phrase 'one-hit protective ward' is a semantic label from the source audit. Bytecode proves removal on incoming damage plus continuous per-tick DAMAGE_RESISTANCE; no explicit damage-event cancellation or healing exists in BoneBarrierProProcedure. [Dossiê SHA-exato compartilhado](../EXACT-1.7.6-BYTECODE-WARD-CONTRACTS.md). Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado.
