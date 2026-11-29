# Pumpkin Staff — Arcane Pumpkin Shot

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:pumpkinstaffa`
- Trigger: direct staff use
- State: `COUNTED_EXACT`

## Semantic identity

Fires the provider magical pumpkin projectile; entity-hit explosion and block-hit controlled-Mr.-Pumpkin summon are downstream target branches of this single activation.

## Exact acquisition

Exact Pumpkinhead loot.

## Boundary

Projectile flight, explosion and controlled-Mr.-Pumpkin block-hit outcome are branches/consequences of one staff root.

Born in Chaos remains authority for item availability, Magic Depletion, projectiles/entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, 11842184 bytes, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Comandos: `javap -classpath '<JAR>' -p -c -constants net.mcreator.borninchaosv.item.PumpkinstaffaItem`, `...procedures.PumpkinStaffAtacProcedure`, `...entity.PumpkinStaffProjectileEntity`, `...procedures.PumpkinStaffKoghdaSnariadPopadaietVSushchnostProcedure`, `...procedures.PumpkinStaffProProcedure`, `...procedures.PumpkinStaffPartProcedure` e `...procedures.MrPumpkinControlNaNachalnomPoiavlieniiSushchnostiProcedure`. Para `born_in_chaos_v1:pumpkinstaffa` o bytecode SHA-exato prova:

- **Ativação:** `PumpkinstaffaItem` tem `durability(360)`, `fireResistant`, `Rarity.COMMON`; `use(Level,Player,InteractionHand)` chama `PumpkinStaffAtacProcedure.execute(level,x,y,z,entity,itemstack)`, descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V`.
- **Tiro (somente servidor):** `entity != null`; `getArrow(level,entity,2.5f,1,0)` cria `PumpkinStaffProjectileEntity` com piercing 1 e knockback 0; origem `(x,eyeY-0.1,z)`; `shoot(getLookAngle(),4.0f,0)`; `addFreshEntity`. Som `born_in_chaos_v1:pumpkin_staff_shoot`, NEUTRAL, `0.8f/1.0f`. NBT `geckoAnim=shot_left/shot_right`, swing da mão, `hurtAndBreak(1)` em `ServerLevel`. Cooldown em `PUMPKINSTAFFA`: **25 ticks** com `LORD_PUMPKINHEADS_HAT_HELMET` no slot de cabeça, **45 ticks** sem ele (515-586). O tiro não verifica `MAGIC_DEPLETION`.
- **Acerto em entidade (+0, mesma raiz):** `onHitEntity` chama `PumpkinStaffKoghdaSnariadPopadaietVSushchnostProcedure`. Com capacete no alvo: AABB em `(x,y+1,z)` inflada em **3.0**, entidades com o mesmo capacete ignoradas, `Player` leva `1.0f` e `Mob`/`Monster`/`Animal` levam `6.0f` de `DamageTypes.EXPLOSION`, 5 partículas `PUMPKIN_EXPLOSION` (spread `0.7`, speed `0.1`). Sem capacete: inflate **2.0**, dano não-jogador `3.0f`, 3 partículas (spread `0.6`, speed `0.1`). Som `born_in_chaos_v1:pumpkin_hit`, NEUTRAL, `1.6f/1.0f` nos dois ramos; seleção ordenada por `distanceToSqr`.
- **Acerto em bloco (+0, mesma raiz):** `onHitBlock` chama `PumpkinStaffProProcedure` e `PumpkinStaffPartProcedure`. O primeiro exige `PUMPKINSTAFFA` na mão principal **ou** offhand, bloco em `(x,y,z)` com `canOcclude()==true`, bloco acima não oclusivo e ausência de `MAGIC_DEPLETION`; aplica `MAGIC_DEPLETION` 500 ticks amplifier 1 somente fora do cliente, invoca `MR_PUMPKIN_CONTROLLED` em `(x+0.5,y+1.5,z+0.5)` via `MOB_SUMMONED`, `setYRot(nextFloat()*360)`, toca `entity.glow_squid.squirt` NEUTRAL `1.0f/1.0f`, emite 12 `PUMPKIN_STAFF_S` e 9 `POOF` (spread `0.5`, speed `0.1`). Não consome item nem aplica cooldown. O segundo emite 2 partículas `PUMPKIN_TRAIL` (spread/speed `0.1`). `MrPumpkinControlNaNachalnomPoiavlieniiSushchnostiProcedure` aplica `MobEffects.DAMAGE_RESISTANCE` 2400 ticks amplifier 1 ao `MR_PUMPKIN_CONTROLLED` no spawn, servidor.
- **Correção semântica:** o tiro não exige ausência de `MAGIC_DEPLETION`; quem verifica e aplica o efeito é o ramo de acerto em bloco. Explosão, projétil e summoned controlled-Mr.-Pumpkin são consumidores/liquidação da mesma raiz, não novas identidades.

São operandos literais do JAR 1.7.6, não valores medidos em jogo; dano/efeito aceitos em servidor, IA da entidade e QA físico permanecem fora desta afirmação estática. Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado. [Dossiê SHA-exato compartilhado](../EXACT-1.7.6-BYTECODE-INVOCATION-SUMMON-CONTRACTS.md).
