# Born in Chaos 1.7.6 — contratos técnicos estáticos de nível 2 (2 Wards)

**Escopo:** 2 raízes de ward (`bone_heart`, `dark_atrium`) lidas do JAR físico SHA-exato. **+0 novas identidades:** as 17 raízes `COUNTED_EXACT` já estavam provadas no [dossiê de registro](EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md); este lote cobre 2 das 17 e deixa 10 para lotes posteriores. Os procedimentos reativos e de efeito citados abaixo são consumidores/liquidação da **mesma raiz**, não novos objetos. Números são operandos literais do bytecode, não valores medidos em jogo.

## Artefato e reprodutibilidade

- Artefato: `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, **11,842,184 bytes**.
- SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`; SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.
- Modlist física posição #84: SHA-1 idêntico — sem escolha silenciosa de versão.
- Evidência de publicação: NON-MERGE PR #501 / exact-artifact run `36919074090` / artifact `11190708455`.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.BoneHeartItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.BoneHeartPriShchielchkiePKMProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.DarkAtriumItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.DarkAtriumPriShchielchkiePKMProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.BoneBarrierProProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.DarkWardActivProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.potion.BoneBarrierMobEffect
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.potion.DarkWardMobEffect
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.potion.LifestealMobEffect
```

## Contratos por raiz

### `born_in_chaos_v1:bone_heart` — [bone-heart-bone-barrier.md](actions/bone-heart-bone-barrier.md)

- **Ativação:** Item.use(Level,Player,InteractionHand) -> super.use then Procedure.execute(level,x,y,z,Entity,ItemStack). Descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V`.
- **Gate:** entity != null; skipped when the entity is a LivingEntity already holding BONE_BARRIER (hasEffect at offset 21-29).
- **Custo:** ItemStack.shrink(1) on the used stack; if entity is a Player, ItemCooldowns.addCooldown(item,10 ticks).
- **Efeito primário:** if entity is a LivingEntity and its level is not client-side: addEffect(new MobEffectInstance(BONE_BARRIER,60000,0)) — 60000 ticks, amplifier 0, server only.
- **Som:** server Level.playSound / client Level.playLocalSound at player position: entity.evoker.cast_spell, SoundSource.NEUTRAL, volume 0.8f, pitch 1.0f.
- **Animação:** LivingEntity.swing(MAIN_HAND,true) when main-hand item equals BornInChaosV1ModItems.BONE_HEART; else swing(OFF_HAND,true) for the off-hand equivalent.
- **Efeito provider (consumidor):** BoneBarrierMobEffect is BENEFICIAL (color -6119795), shouldApplyEffectTickThisTick returns true and applyEffectTick calls BoneBarrierKazhdyiTikVoVriemiaEffiektaProcedure; that procedure, server-side only, applies MobEffects.DAMAGE_RESISTANCE for 10 ticks, amplifier 4 (visible=false, ambient=false) on every tick while BONE_BARRIER remains.
- **Liquidação (consumidor da mesma raiz):** BoneBarrierProProcedure.onEntityAttacked(LivingIncomingDamageEvent) forwards the victim/level/position; its private execute() removes BONE_BARRIER from a LivingEntity that has it and plays entity.turtle.egg_crack (NEUTRAL, 1.0f/1.0f) on server via playSound or on client via playLocalSound(x,y,z,...,false). It does not cancel the damage event and does not change health.
- **Aquisição:** exact provider recipe bone_heart_k.
- **Fronteira e correção semântica:** The thin-card phrase 'one-hit protective ward' is a semantic label from the source audit. Bytecode proves removal on incoming damage plus continuous per-tick DAMAGE_RESISTANCE; no explicit damage-event cancellation or healing exists in BoneBarrierProProcedure.

### `born_in_chaos_v1:dark_atrium` — [dark-atrium-dark-ward.md](actions/dark-atrium-dark-ward.md)

- **Ativação:** Item.use(Level,Player,InteractionHand) -> super.use then Procedure.execute(level,x,y,z,Entity,ItemStack). Descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V`.
- **Gate:** entity != null; skipped when the entity is a LivingEntity already holding DARK_WARD (hasEffect at offset 21-29).
- **Custo:** ItemStack.shrink(1) on the used stack; if entity is a Player, ItemCooldowns.addCooldown(item,100 ticks).
- **Efeito primário:** if entity is a LivingEntity and its level is not client-side: addEffect(new MobEffectInstance(DARK_WARD,72000,0)) — 72000 ticks, amplifier 0, server only.
- **Som:** server Level.playSound / client Level.playLocalSound at player position: born_in_chaos_v1:charm_of_protection_use, SoundSource.NEUTRAL, volume 1.0f, pitch 0.7f.
- **Animação:** LivingEntity.swing(MAIN_HAND,true) when the main-hand item equals the used ItemStack.getItem(); else swing(OFF_HAND,true) for the off-hand equivalent.
- **Partículas:** on ServerLevel: BornInChaosV1ModParticleTypes.DARKMATTER, 5 particles at (x,y+1,z), spread (0.3,0.3,0.3), speed 0.2.
- **Efeito provider (consumidor):** DarkWardMobEffect is BENEFICIAL (color -15333873) with an empty fillEffectCures override (no provider-registered cure); no per-tick or attribute hook is declared in the effect class.
- **Liquidação (consumidor da mesma raiz):** DarkWardActivProcedure.onEntityDeath(LivingDeathEvent) forwards the event/victim/position. Its private execute() requires a LivingEntity with DARK_WARD: cancels the event when it implements ICancellableEvent, calls setHealth(10.0f), removes DARK_WARD and, server-side, applies MobEffects.DAMAGE_RESISTANCE for 100 ticks at amplifier 3 (visible=false, ambient=false). Sounds born_in_chaos_v1:lifestealer_scream_ap (1.0f/1.0f) and item.trident.thunder (1.0f/0.8f); DARKMATTER particles 10 at (x,y+1,z), spread (0.4,0.4,0.4), speed 0.3. An AABB at (x,y,z) inflated by 5.0 gathers entities sorted by distanceToSqr; every Monster takes 10.0f WITHER damage and, server-side, receives provider LIFESTEAL for 260 ticks at amplifier 0, plus 4 DARKMATTER particles at its position (spread 0.3/0.2/0.3, speed 0.1).
- **Downstream do efeito aplicado:** LifestealMobEffect is HARMFUL (color -7726815); onEffectStarted calls LifestealPriNalozhieniiEffiektaProcedure: when health > 2f, HARD difficulty subtracts 2.0f and NORMAL subtracts 1.0f; a WITHER effect with duration equal to the remaining LIFESTEAL duration (260 ticks on application) is applied server-side; Players additionally get causeFoodExhaustion(1.5f). The effect's separate per-tick procedure is provider effect lifecycle and is not traced in this lot.
- **Hook de craft (aquisição):** DarkAtriumItem.onCraftedBy calls DarkAtriumPriPoluchieniiPriedmietaPoRietsieptuProcedure, which awards all remaining criteria of advancement born_in_chaos_v1:protectedby_darkness to a ServerPlayer when that advancement exists.
- **Aquisição:** exact provider recipe dark_atrium_craft.
- **Fronteira e correção semântica:** The ward response is settlement of the same activated root, not a second semantic identity. The applied LIFESTEAL per-tick lifecycle, config/loot actually loaded and runtime damage acceptance remain outside this static claim.

## Fronteira do contrato

- **Provado:** identidade SHA-exata de item/procedimento/efeito; wiring `use()->execute`; gate; custo; cooldown; efeito primário e operandos; consumidores reativos (incoming damage / death); parâmetros de som, partículas, AOE e dano; hook de craft do Dark Atrium.
- **Não provado:** config/loot efetivamente carregados, aceitação real de dano/efeito em servidor, ciclo per-tick completo de `LIFESTEAL`, QA físico, multiplayer/networking, interoperabilidade com outros mods e qualquer hook mutador.
- **Autoridade:** Born in Chaos é autoridade sobre `BornInChaosV1ModItems`, `BornInChaosV1ModMobEffects`, `BornInChaosV1ModParticleTypes`, recipes/loot, advancements e procedimentos. Black Arcana não duplica custo, cast, cooldown, dano ou lifecycle.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
