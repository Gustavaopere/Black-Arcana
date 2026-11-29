# Born in Chaos 1.7.6 — contratos técnicos estáticos de nível 2 (4 invocações/utilitários)

**Escopo:** 4 raízes `COUNTED_EXACT` lidas do JAR físico SHA-exato: `ethereal_spirit`, `fel_lamp`, `lord_pumpkinheads_lamp` e `pumpkinstaffa`. **+0 novas identidades:** as 17 raízes já estavam fixadas no [dossiê de registro](EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md); com os lotes de Charms (5), Wards (2) e este, 11 das 17 estão certificadas e 6 permanecem para lotes posteriores. Captura/recarga de Felsteed, projétil, explosão, partículas e entidades controladas são consumidores/liquidação das **mesmas raízes**, não objetos adicionais. Números abaixo são operandos literais do bytecode, não valores medidos em jogo.

## Artefato e reprodutibilidade

- Artefato: `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, **11,842,184 bytes**.
- SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`; SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.
- Modlist física posição #84: SHA-1 idêntico — sem escolha silenciosa de versão.
- Evidência de publicação: NON-MERGE PR #501 / exact-artifact run `36919074090` / artifact `11190708455`.
- Os despejos `javap` usados na auditoria ficam apenas em `scratch/born-chaos-evidence/javap/`; nenhum JAR, classe ou asset é versionado.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.EtherealSpiritItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.EtherealSpiritPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.BottleOfMagicalEnergyItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.EtherealSpiritPlayerFinishesUsingItemProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.potion.MagicDepletionMobEffect
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.FelLampItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.FelLampPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.LordPumpkinheadsLampItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.LordPumpkinheadsLampclicProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.RidingFelsteedPriNazhatiiPravoiKnopkiNaSushchnostProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.RidinglordsfelsteedclickProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.FelsteedParProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.PumpkinstaffaItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.PumpkinStaffAtacProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.entity.PumpkinStaffProjectileEntity
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.PumpkinStaffKoghdaSnariadPopadaietVSushchnostProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.PumpkinStaffProProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.PumpkinStaffPartProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.MrPumpkinControlNaNachalnomPoiavlieniiSushchnostiProcedure
```

## Contratos por raiz

### `born_in_chaos_v1:ethereal_spirit` — [ethereal-spirit-pumpkin-spirit.md](actions/ethereal-spirit-pumpkin-spirit.md)

- **Ativação:** `EtherealSpiritItem.useOn(UseOnContext)` chama `super.useOn` e então `EtherealSpiritPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure.execute(level,x,y,z,player)`. Descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;)V`. O item é `stacksTo(64)`, `Rarity.COMMON`.
- **Gate (todos obrigatórios, offsets do procedimento):** main hand `== BornInChaosV1ModItems.ETHEREAL_SPIRIT` (38-41); bloco clicado é `CARVED_PUMPKIN`, `JACK_O_LANTERN`, provider `EVIL_CARVED_PUMPKIN` ou `FLAMING_EVIL_PUMPKIN` (57-135); `y-1 == HAY_BLOCK` (153-159); `y-2` e `y-3`, cada um, um de `DARK_OAK_LOG`, `STRIPPED_DARK_OAK_LOG`, `DARK_OAK_WOOD`, `STRIPPED_DARK_OAK_WOOD` (171-263, 275-367); `y-4.canOcclude()==true` (379-390). Qualquer falha retorna sem efeito.
- **Efeito primário:** `LivingEntity.swing(MAIN_HAND,true)`; para `ServerPlayer`, se `born_in_chaos_v1:scarecrow` existe, não está concluído e há critérios restantes, todos os critérios restantes são concedidos via `PlayerAdvancements.award` (437-518); `LevelAccessor.destroyBlock(pos,false)` em y, y-1, y-2 e y-3 (530-585); `ItemStack.shrink(1)` na mão principal (622); `PUMPKIN_SPIRIT` em `(x+0.5,y-3,z+0.5)` via `MobSpawnType.MOB_SUMMONED` com `setYRot(nextFloat()*360)` (767-827).
- **Som/partículas:** `entity.phantom.ambient`, `SoundSource.NEUTRAL`, volume `0.5f`, pitch `1.0f` (`playSound` servidor / `playLocalSound` cliente); `ParticleTypes.COMPOSTER` **10** em `(x,y,z)`, spread `0.5/0.5/0.5`, speed `1.0`.
- **Consumidor de estado (não nova raiz):** `BottleOfMagicalEnergyItem.finishUsingItem` chama `EtherealSpiritPlayerFinishesUsingItemProcedure.execute(entity)`, que remove `MAGIC_DEPLETION`, `MobEffects.DIG_SLOWDOWN` e `MobEffects.WEAKNESS` de um `LivingEntity`. `MagicDepletionMobEffect` é `HARMFUL`, cor `-11918299`, com cura `EffectCures.PROTECTED_BY_TOTEM`. A remoção é limpeza de estado; este procedimento não aplica `MAGIC_DEPLETION`.

### `born_in_chaos_v1:fel_lamp` — [fel-lamp-summon-felsteed.md](actions/fel-lamp-summon-felsteed.md)

- **Ativação:** `FelLampItem.useOn(UseOnContext)` → `super.useOn` → `FelLampPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure.execute(level,x,y,z,player)`, descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;)V`. Item `RARE`, `fireResistant`.
- **Gate:** main hand `== FEL_LAMP` (35-41); `LivingEntity` sem `MAGIC_DEPLETION` (61-67); `y+1.canOcclude()==false` (77-88) e `y+2.canOcclude()==false` (94-111). Falha retorna sem efeito.
- **Custo e troca:** `swing(MAIN_HAND,true)`; `shrink(1)` na mão principal; mão principal passa a conter um stack de contagem 1 de `EMPTY_FEL_LAMP`; `Inventory.setChanged()` para `Player` (131-240). O cooldown é aplicado ao **item vazio**, não ao item gasto.
- **Summon:** `RIDING_FELSTEED` via `MobSpawnType.MOB_SUMMONED` em `(x+0.5,y+1,z+0.5)`, `setYRot(nextFloat()*360)` (254-313).
- **Som/partículas/cooldown:** `entity.skeleton_horse.ambient`, NEUTRAL, `1.3f/0.8f`; `ParticleTypes.SMOKE` 10 e provider `ANIM_FIRE` 12, ambos spread `0.3/0.3/0.3` e speed `0.1`; `addCooldown(EMPTY_FEL_LAMP,30)` (320-550). Nenhum `MAGIC_DEPLETION` é aplicado neste procedimento; nenhum dano de durabilidade é debitado nele.
- **Liquidação/captura (+0):** `RidingFelsteedPriNazhatiiPravoiKnopkiNaSushchnostProcedure` tem dois ramos de clique na entidade: com `ETHEREAL_SPIRIT` na mão principal e sem `MOVEMENT_SPEED`, consome 1 espírito, cooldown 20 em `ETHEREAL_SPIRIT`, som `entity.horse.eat` `0.6f/0.8f` e `MOVEMENT_SPEED` 2400 ticks amplifier 2 (`visible=false, ambient=false`); com `EMPTY_FEL_LAMP` e shift pressionado, consome a lamparina vazia, descarta a entidade no servidor, toca `block.lantern.place` `0.9f/0.8f` e `entity.skeleton_horse.ambient` `0.6f/0.6f`, emite 10 `SMOKE`, repõe `FEL_LAMP` na mão principal, aplica cooldown 30 em `FEL_LAMP` e `MAGIC_DEPLETION` 30 ticks amplifier 0 no servidor. `FelsteedParProcedure` é o comportamento per-tick da montaria (partículas `ANIM_FIRE`, teleportes condicionais, verificação de `MOVEMENT_SPEED`); é ciclo de vida da entidade, não uma segunda ativação de item.

### `born_in_chaos_v1:lord_pumpkinheads_lamp` — [lord-pumpkinheads-lamp-summon.md](actions/lord-pumpkinheads-lamp-summon.md)

- **Ativação:** `LordPumpkinheadsLampItem.useOn(UseOnContext)` → `super.useOn` → `LordPumpkinheadsLampclicProcedure.execute(level,x,y,z,player)`, mesmo descritor. Item `EPIC`, `fireResistant`.
- **Prova de padrão compartilhado:** os despejos `javap -p -c -constants` dos dois procedimentos de lamparina têm **249 linhas cada** e são **idênticos após normalização dos tokens de proprietário** (`FEL_LAMP`/`LORD_PUMPKINHEADS_LAMP`, `EMPTY_FEL_LAMP`/`LORD_PUMPKINHEADS_EMPTY_LAMP`, `RIDING_FELSTEED`/`RIDING_LORDS_FELSTEED` e nome da classe). A lógica é a mesma; identidade e entidade invocada são distintas, por isso são duas fichas e duas raízes `COUNTED_EXACT`.
- **Contrato:** mesmos gates, custo, troca por `LORD_PUMPKINHEADS_EMPTY_LAMP`, partículas, som e cooldown 30 da seção anterior, com summon de `RIDING_LORDS_FELSTEED` e cooldown/troca usando os IDs do Senhor da Abóbora. `RidinglordsfelsteedclickProcedure` espelha a captura/recarga da raiz ordinária, com `LORD_PUMPKINHEADS_EMPTY_LAMP` e `LORD_PUMPKINHEADS_LAMP`.

### `born_in_chaos_v1:pumpkinstaffa` — [pumpkin-staff-arcane-shot.md](actions/pumpkin-staff-arcane-shot.md)

- **Ativação:** `PumpkinstaffaItem` tem `durability(360)`, `fireResistant`, `Rarity.COMMON`; `use(Level,Player,InteractionHand)` chama `PumpkinStaffAtacProcedure.execute(level,x,y,z,entity,itemstack)`, descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V`.
- **Tiro (somente lado servidor):** requer `entity != null`; `PumpkinStaffAtacProcedure$1.getArrow(level,entity,2.5f,1,0)` cria `PumpkinStaffProjectileEntity` com piercing 1 e knockback 0; origem `(x,eyeY-0.1,z)`; `shoot(getLookAngle(),4.0f,0)`; `addFreshEntity`. Som `born_in_chaos_v1:pumpkin_staff_shoot`, NEUTRAL, `0.8f/1.0f`, servidor e cliente. Animação NBT `geckoAnim=shot_left/shot_right`, swing da mão correspondente e `hurtAndBreak(1,...)` somente em `ServerLevel`. Cooldown em `PUMPKINSTAFFA`: **25 ticks** se o capacete da cabeça for `LORD_PUMPKINHEADS_HAT_HELMET`, **45 ticks** caso contrário (515-586). `PumpkinStaffAtacProcedure` não verifica `MAGIC_DEPLETION`.
- **Acerto em entidade (consumidor da mesma raiz):** `PumpkinStaffProjectileEntity.onHitEntity` chama `PumpkinStaffKoghdaSnariadPopadaietVSushchnostProcedure`. Se o alvo acertado veste `LORD_PUMPKINHEADS_HAT_HELMET`, a AABB em `(projétil.x,projétil.y+1,projétil.z)` é inflada em **3.0**, entidades com o mesmo capacete são ignoradas, `Player` recebe `1.0f` e `Mob`/`Monster`/`Animal` recebem `6.0f` de dano `DamageTypes.EXPLOSION`, com 5 partículas `PUMPKIN_EXPLOSION` (spread `0.7`, speed `0.1`). Sem o capacete no alvo, a AABB é inflada em **2.0**, o dano não-jogador é `3.0f` e são 3 partículas (spread `0.6`, speed `0.1`). Som `born_in_chaos_v1:pumpkin_hit`, NEUTRAL, `1.6f/1.0f`, nos dois ramos. O predicado de seleção é constante `true`; a ordenação é por `distanceToSqr` ao centro.
- **Acerto em bloco (consumidor da mesma raiz):** `onHitBlock` chama `PumpkinStaffProProcedure` e `PumpkinStaffPartProcedure`. O primeiro exige `PUMPKINSTAFFA` na mão principal **ou** na offhand, bloco em `(x,y,z)` com `canOcclude()==true`, bloco em `(x,y+1,z)` com `canOcclude()==false` e ausência de `MAGIC_DEPLETION`; aplica `MAGIC_DEPLETION` 500 ticks amplifier 1 somente fora do cliente, invoca `MR_PUMPKIN_CONTROLLED` em `(x+0.5,y+1.5,z+0.5)` via `MOB_SUMMONED` com `setYRot(nextFloat()*360)`, toca `entity.glow_squid.squirt` NEUTRAL `1.0f/1.0f` e emite 12 partículas `PUMPKIN_STAFF_S` e 9 `POOF` em `(x,y+1,z)`, spread `0.5/0.5/0.5` e speed `0.1`. Não consome item nem aplica cooldown neste procedimento. O segundo emite 2 partículas `PUMPKIN_TRAIL` no ponto de impacto, spread/speed `0.1`.
- **Entidade invocada:** `MrPumpkinControlNaNachalnomPoiavlieniiSushchnostiProcedure` aplica `MobEffects.DAMAGE_RESISTANCE` 2400 ticks amplifier 1 ao `MR_PUMPKIN_CONTROLLED` no spawn, somente servidor. A IA/ataque posterior da entidade é comportamento da entidade, não uma nova raiz de item.

## Fronteira do contrato

- **Provado:** identidade SHA-exata de itens, procedimentos, projétil, efeitos e entidades; wiring `use/useOn -> execute`; gates; consumo, durabilidade e cooldowns; geometria de summon e AOE; operandos de dano, efeitos, partículas e som; equivalência normalizada dos dois procedimentos de lamparina; consumidores de captura, explosão e spawn.
- **Não provado:** config/loot efetivamente carregados, aceitação real de dano/efeito em servidor, ciclo per-tick completo da montaria e da entidade controlada, QA físico, multiplayer/networking, interoperabilidade com outros mods e qualquer hook mutador.
- **Correção semântica:** o rótulo "settles lamp/Magic Depletion state" das fichas finas é resumo do audit. No bytecode, a lamparina **cheia não aplica** `MAGIC_DEPLETION`; quem a aplica é a liquidação de captura (`RidingFelsteed...` / `Ridinglordsfelsteed...`, 30 ticks amp 0). A limpeza de `MAGIC_DEPLETION`/`DIG_SLOWDOWN`/`WEAKNESS` pertence ao consumidor `BottleOfMagicalEnergyItem`. No Pumpkin Staff, o tiro não exige `MAGIC_DEPLETION` ausente; quem verifica e aplica o efeito é o ramo de acerto em bloco.
- **Autoridade:** Born in Chaos é autoridade sobre `BornInChaosV1ModItems`, `BornInChaosV1ModEntities`, `BornInChaosV1ModMobEffects`, `BornInChaosV1ModParticleTypes`, recipes/loot, advancements e procedimentos. Black Arcana não duplica custo, cast, cooldown, dano, efeito ou lifecycle.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
