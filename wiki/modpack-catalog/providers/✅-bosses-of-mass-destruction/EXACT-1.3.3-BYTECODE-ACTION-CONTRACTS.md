# Bosses of Mass Destruction 1.3.3 — contratos técnicos estáticos de nível 2 (5 raízes: invocação, travessia, restauração e dois encadeamentos condicionais)

**Escopo:** 5 raízes semânticas lidas do JAR físico SHA-exato `446ff63afb858ad49149d24b72541739de83d38d`: `obsidilith-summoning`, `earthdive-wall-teleport`, `brimstone-structure-restoration`, `night-lich-summoning` e `charged-ender-pearl-teleport`. **+0 novas identidades:** o denominador de cinco raízes já estava fixado no [dossiê de artefato](EXACT-1.3.3-ARTIFACT-AUDIT.md) e no [checkpoint de fichas individuais](INDIVIDUAL-ACTION-CARDS-CHECKPOINT.md); `3 COUNTED_EXACT + 2 CONDITIONAL` permanecem. Entidades invocadas, projéteis, partículas, sons, agendamentos, reparos de estrutura e loot são liquidação das **mesmas raízes**, não objetos adicionais. Os quatro `StructureRepair` em particular consomem a raiz Brimstone Nectar e não geram quatro novas identidades. Números abaixo são operandos literais do bytecode (`javap -p -c -s`), não valores medidos em jogo.

## Artefato e reprodutibilidade

- Artefato: `BOMD-NeoForge-1.21-1.3.3.jar`, **1,952,017 bytes**.
- SHA-1 `446ff63afb858ad49149d24b72541739de83d38d`; SHA-256 `93da8753a00229e41c5ed399e6cf849737e7bd9b4109d5d8e4ad3a20136deb82`.
- Modlist física posição #82 e auditoria publisher (PR #515 / run `36955037836`, audit HEAD `f29e3dbadd76b729f9cba826f56516c644f1bfa2`, artifact `11206056202`, digest `sha256:3b756714d059e5459273a9840ae33ef9a0f2d3f432adb98f51e1719c0f48e2f1`) convergem no mesmo SHA-1 — sem escolha silenciosa de versão.
- Arquivo: **763 entradas / 287 classes / 476 resources / 94 data paths**.
- Os despejos `javap` e recursos seletivos usados ficam apenas em `scratch/bomd-133-evidence/` (`javap/`, `method-dumps/`, `selected-resources/`, `jar-entries.txt`), fora do versionamento. Nenhum JAR, classe ou asset é versionado.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\BOMD-NeoForge-1.21-1.3.3.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
jar tf $jar
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.item.custom.WallTeleport
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.item.custom.EarthdiveSpear
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.item.custom.ChargedEnderPearlItem
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.item.custom.ChargedEnderPearlEntity
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.block.custom.ObsidilithSummonBlock
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.item.custom.BrimstoneNectarItem
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.item.custom.SoulStarItem
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.block.custom.ChiseledStoneAltarBlock
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.config.BMDConfig
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.config.mob.LichConfig$SummonMechanic
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.entity.custom.lich.LichKillCounter
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.neoforge.event.NeoEvents
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.structure.structure_repair.ObsidilithStructureRepair
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.structure.structure_repair.GauntletStructureRepair
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.structure.structure_repair.LichStructureRepair
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.structure.structure_repair.VoidBlossomStructureRepair
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.item.BMDItems
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.block.custom.VoidBlossomSummonBlockEntity
javap -classpath $jar -p -c -s com.cerbon.bosses_of_mass_destruction.item.custom.BrimstoneNectarItemEffects
```

O wiring de invocação do Obsidilith passa por mixin: `bosses_of_mass_destruction.mixins.json` registra `EnderEyeUseMixin` no conjunto common com `minVersion 0.8`, `compatibilityLevel JAVA_17`, `required true`, `defaultRequire 1`; `EnderEyeUseMixin.onEyeUsed(UseOnContext, CallbackInfoReturnable)` chama diretamente `ObsidilithSummonBlock.onEnderEyeUsed(...)`. O pacote dos helpers de spawn é `com.cerbon.bosses_of_mass_destruction.entity.spawn` (não `entity.util`).

## Contratos por raiz

### `bosses_of_mass_destruction` — Obsidilith Summoning — [obsidilith-summoning.md](actions/obsidilith-summoning.md)

- **Gate de ativação:** `ObsidilithSummonBlock.onEnderEyeUsed` exige que o bloco clicado `state.is(BMDBlocks.OBSIDILITH_SUMMON_BLOCK)` e que `EndPortalFrameBlock.HAS_EYE` seja `false` (offsets 17-50). Fora isso, retorna sem alteração (offset 149). O vanilla Eye of Ender é o objeto de entrada; BOMD é dono do frame, do agendamento e do ciclo de vida do boss.
- **Ramo cliente (offsets 59-79):** `isClientSide` → `cir.setReturnValue(InteractionResult.SUCCESS)` e agenda apenas partículas (`addSummonEntityEffects`, `TimedEvent` delay `0`, intervalo `80`).
- **Liquidação servidor (offsets 82-146):** escreve `HAS_EYE=true`, `pushEntitiesUp`, `Level.setBlock(...,2)`, `itemStack.shrink(1)`, `levelEvent(1503,pos,0)`, agenda `addSummonEntityEvent` e `cir.setReturnValue(InteractionResult.PASS)`.
- **Agendamento:** `addSummonEntityEvent` usa `TimedEvent(...,100)` (offset 129-130); ao disparar, `lambda$addSummonEntityEvent$2` coloca `Blocks.AIR` no frame, cria `BMDEntities.OBSIDILITH`, aplica `syncPacketPositionCodec`/`absMoveTo` em `(pos.x+0.5, pos.y, pos.z+0.5)` e chama `Level.addFreshEntity` (offsets 139-173). Não há campo de config exato 1.3.3 que desative esta ativação.
- **Independência de estado:** o reparo do mesmo arena é liquidação da raiz Brimstone Nectar (ver abaixo). O spawn automático por proximidade do Void Blossom é lifecycle de mundo, não invocação deliberada do jogador.

### `bosses_of_mass_destruction` — Earthdive Wall Teleport — [earthdive-wall-teleport.md](actions/earthdive-wall-teleport.md)

- **Item/wiring:** `EarthdiveSpear.getUseDuration` retorna `72000` (offset 190); `isCharged(stack,remaining)` é `72000 - remaining >= 10` (offsets 175-183). `releaseUsing` exige `LivingEntity instanceof Player`, carga positiva, `!isClientSide` e `Level instanceof ServerLevel` (offsets 5-41).
- **Escolha da direção:** primeira tentativa `tryTeleport(getLookAngle(), getEyePosition())`; se falhar, segunda com `getEyePosition().add(0,-1.0,0)` (offsets 54-99). `onUseTick` repete o par de tentativas com consumidor de partículas (offsets 102-127).
- **Geometria `WallTeleport`:** `getTeleportStart` varre até `3.0d` na direção e escolhe o primeiro bloco `isRedstoneConductor` (offsets 54-92); `getTeleportEnd` varre até `20.0d`, aceita o primeiro bloco com `state.isAir()` **e** `above().isAir()`; se `getBlock().defaultDestroyTime() < 0.0F` retorna `null` (offsets 99-150). `teleportTo` chama `Entity.teleportTo(pos+(0.5,0,0.5))` (offsets 157-175).
- **Custo/feedback por teleporte aceito:** `hurtAndBreak(1, player, MAINHAND)` e `awardStat(Stats.ITEM_USED)` (offsets 105-124); som `BMDSounds.EARTHDIVE_SPEAR_THROW` em `SoundSource.PLAYERS`, volume `1.0` (offsets 127-155); partícula `BMDParticles.EARTHDIVE_INDICATOR` com offsets `0.15d`/`4.0d` e speed `0.07d` em `spawnTeleportParticles` (offsets 139-167).
- **Aquisição exata:** recipe `earthdive_spear.json` = Obsidian Heart + Void Thorn + Stick; `obsidilith.json` loot table contém `obsidian_heart`; `void_blossom.json` contém `void_thorn` ×2. O spawn automático do Void Blossom por proximidade (AABB inflada `40.0d`, `age % 20 == 0`, `addFreshEntity` e `removeBlock`) não cria outra raiz.

### `bosses_of_mass_destruction` — Brimstone Structure Restoration — [brimstone-structure-restoration.md](actions/brimstone-structure-restoration.md)

- **Registro do item:** `BMDItems.lambda$static$8` constrói `BrimstoneNectarItem` com `Properties.rarity(RARE).fireResistant()` e uma lista imutável de quatro reparos: `GauntletStructureRepair`, `LichStructureRepair`, `ObsidilithStructureRepair`, `VoidBlossomStructureRepair` (offsets 285-306). São quatro consumidores da mesma raiz, não quatro identidades.
- **Gate `use`:** `!isClientSide && Level instanceof ServerLevel`; `findStructuresToRepair` mantém apenas `StructureStart.isValid() && repair.shouldRepairStructure(...)` (offsets 9-50 de `use`; offsets 186-203 do lambda). Se lista vazia → `InteractionResultHolder.pass` (offsets 140-145).
- **Liquidação aceita:** `scheduleStructureRepair` agenda `TimedEvent(...,30)` (offset 104); aplica som `BMDSounds.BRIMSTONE` em `SoundSource.NEUTRAL`, cooldown `80` ticks (`addCooldown`), envia `SendVec3S2CPacket(player.position(), VecId.BrimstoneParticleEffect.ordinal())`, `shrink(1)` salvo `Abilities.instabuild`, e `awardStat(Stats.ITEM_USED)` (offsets 63-136). O cliente `BrimstoneNectarItemEffects.clientHandler` only-visual usa `GROUND_ROD` e `EARTHDIVE_INDICATOR` com `age` `10-15`/`30-45`/`40-50` e círculo `*6.0` — nenhum custo extra.
- **Efeitos dos quatro reparos (mesma raiz):**
  - `ObsidilithStructureRepair`: `shouldRepairStructure` exige nenhum `OBSIDILITH` com `distanceToSqr < 10000.0d` **e** bloco no topo diferente de `OBSIDILITH_SUMMON_BLOCK` (offsets 75-106). `repairStructure` envia `ObsidilithReviveS2CPacket` e agenda 16 `TimedEvent` com delay `i*5` (`i=0..15`); só `i==0` restaura `OBSIDILITH_SUMMON_BLOCK` via `lambda$repairStructure$0` (offsets 55-67, 199-207).
  - `GauntletStructureRepair`: `runeCenter = boundingBox.getCenter().below(10)` (offset 171); `shouldRepair` exige bloco acima do rune center **diferente** de `GAUNTLET_BLACKSTONE` e nenhum `GAUNTLET` com `distanceToSqr < 10000.0d` (offsets 56-84). `spawnBlocks` preenche `SEALED_BLACKSTONE` em `x,z = -1..1`, `y = 0..4` e repõe a cruz de `GAUNTLET_BLACKSTONE` (acima/este/norte/oeste/sul); `repairStructure` emite `GAUNTLET_REVIVE_SPARKLES` count `100` (offsets 28-40).
  - `LichStructureRepair`: `altarCenter` elege a coluna com mais `Blocks.CHEST` em `x,z = -2..2` e usa `getCenter().below(16).getY()` (offsets 129-163); `shouldRepair` exige bloco `west(6)` diferente de `CHISELED_STONE_ALTAR` e nenhum `LICH` com `distanceToSqr < 10000.0d` (offsets 87-118); `repairStructure` repõe altares em `west(6)/east(6)/north(6)/south(6)` com `CHISELED_STONE_ALTAR.defaultBlockState()` e emite `SOUL_FLAME` count `10` (offsets 23-76).
  - `VoidBlossomStructureRepair`: `shouldRepair` exige nenhum `VOID_BLOSSOM` com `distanceToSqr < 10000.0d` (offsets 59-67); `repairStructure` envia `VoidBlossomReviveS2CPacket` e agenda `TimedEvent(...,60)` que repõe `VOID_BLOSSOM_SUMMON_BLOCK` (offsets 26-46 e lambda offsets 184-192). O handler de cliente usa `TimedEvent(...,0,50,()->false)`, círculo raio `2.3d` e partículas `VOID_BLOSSOM_SPIKE_INDICATOR` com `age(60)` (offsets 90-104 e 118).
- **Aquisição exata:** recipe shapeless `netherite_scrap + dragon_breath + ghast_tear`; nenhum gate de boss/config na cadeia normal de obtenção.

### `bosses_of_mass_destruction` — Night Lich Summoning — [night-lich-summoning.md](actions/night-lich-summoning.md)

- **Gate `useOn`:** `SoulStarItem.useOn` exige bloco clicado `is(BMDBlocks.CHISELED_STONE_ALTAR)` **e** `ChiseledStoneAltarBlock.lit == false` (offsets 17-50). No cliente chama `clientSoulStartPlace`; no servidor chama `serverSoulStarPlace`, toca `BMDSounds.SOUL_STAR` em `NEUTRAL` volume `0.5f` e retorna `PASS` (offsets 53-130). `ChiseledStoneAltarBlock` registra apenas a propriedade `lit`, com default `false` tanto no estado registrado quanto em `getStateForPlacement` (offsets 13-18 e 30-35).
- **Liquidação servidor:** `serverSoulStarPlace` escreve `lit=true` com flag `2`, `itemStack.shrink(1)`, gera as posições relativas `(12,0,0)` e `(6,0,6)` rotacionadas por `Rotation.values()` e conta altares `lit==true`; só se a contagem for exatamente `3` agenda `TimedEvent(...,20)` que limpa os altares e chama `spawnLich` (offsets 71-134, 222-240). `spawnLich` usa `CompoundTag{id:"bosses_of_mass_destruction:lich"}`, `HorizontalRangedSpawnPosition(center,15.0d,30.0d)`, `CompoundTagEntityProvider`, `MobEntitySpawnPredicate`, `SimpleMobSpawner` e `MobPlacementLogic.tryPlacement(200)`; se falhar, cria `LichEntity`, posiciona em `center + xAxis*5.0` e `addFreshEntity` (offsets 142-218).
- **Produção do Soul Star:** `NeoEvents.onLivingDeath` exige `summonMechanic.isEnabled == true`, `DamageSource != null` e `getEntity() != null` antes de `LichKillCounter.afterKilledOtherEntity(causer, victim)` (offsets 64-84). `LichKillCounter` filtra `countedEntities` pelo `EntityType` do morto, soma `Stats.ENTITY_KILLED` do `ServerPlayer` e, quando `total > 0 && total % numEntitiesKilledToDropSoulStar == 0`, emite `SOUL_FLAME` count `15` e faz `victim.spawnAtLocation(BMDItems.SOUL_STAR)` (offsets 32-100).
- **Defaults declarados vs. estado efetivo:** `LichConfig$SummonMechanic` inicializa `isEnabled=true` (offset 18) e `numEntitiesKilledToDropSoulStar=50` (offset 21); `BMDConfig.postInit` preenche `entitiesThatCountToSummonCounter` com 14 IDs (`zombie`, `skeleton`, `drowned`, `giant`, `husk`, `phantom`, `skeleton_horse`, `stray`, `wither`, `wither_skeleton`, `zoglin`, `zombie_horse`, `zombie_villager`, `zombified_piglin`) quando nulo e deduplica lista não nula via `new ArrayList(new HashSet(list))` (offsets 60-139). O valor **efetivo deployado** de `lichConfig.summonMechanic.isEnabled` não está capturado; o default binário não é substituído por ele. Por isso a raiz permanece `CONDITIONAL` com `+0` estrito.

### `bosses_of_mass_destruction` — Charged Ender Pearl Teleport — [charged-ender-pearl-teleport.md](actions/charged-ender-pearl-teleport.md)

- **Uso:** `ChargedEnderPearlItem.use` toca `SoundEvents.ENDER_PEARL_THROW` em `NEUTRAL`, volume `0.5f`, pitch `0.4f + random*0.4f + 0.8f` (offsets 17-47), aplica `addCooldown(this,180)` (offsets 50-62) e, fora do cliente, cria `ChargedEnderPearlEntity(level,player)`, copia o stack com `setItem`, chama `shootFromRotation(player,xRot,yRot,0.0f,1.5f,1.0f)` e `addFreshEntity` (offsets 72-114). `awardStat(Stats.ITEM_USED)` e `sidedSuccess` fecham o uso (offsets 115-135).
- **Impacto em entidade:** `onHitEntity` chama o super e aplica `hurt(DamageSources.thrown(getOwner(),this),0.0F)` na entidade atingida (offsets 5-28) — dano literal zero; os efeitos vêm da colisão do projetil, não desse `hurt`.
- **Liquidação do projétil:** `onHit` chama `serverCollision()` somente quando `!isClientSide && !isRemoved()` (offsets 28-40). `serverCollision` chama `teleportEntity(getOwner())`, `applyMobEffects(getOwner())`, envia `ChargedEnderPearlS2CPacket(position)`, toca `BMDSounds.CHARGED_ENDER_PEARL` (`1.0f * randomPitch*0.8f`) e `discard()` (offsets 47-78).
- **Teleporte/efeitos:** `teleportEntity` exige `ServerPlayer` com `connection.isAcceptingMessages()`, mesmo level e `!isSleeping()`; usa `dismountTo` se passageiro, senão `teleportTo`, ambos seguidos de `resetFallDistance()` (offsets 86-139). `applyMobEffects` dá `DAMAGE_RESISTANCE` `120` ticks amplifier `1` e `SLOW_FALLING` `20` ticks amplifier `0` ao owner se `LivingEntity` (offsets 146-169), depois varre `LivingEntity` numa AABB em torno do projétil inflada `6.0/6.0/6.0` e aplica `knockback(0.4000000059604645d, dx, dz)` (offsets 170-220).
- **Aquisição condicionada:** recipe shapeless `void_thorn + ender_pearl + ancient_anima`; `ancient_anima` ×2 aparece em `loot_table/entities/lich.json`. Como a produção normal do Soul Star depende do gate `isEnabled` não capturado, a raiz herda o mesmo `CONDITIONAL` com `+0` estrito.

## Fronteira do contrato

- **Provado:** identidade SHA-exata do artefato e igualdade publisher/física; wiring de item/mixin → método; gates, custos (`shrink(1)`, `hurtAndBreak(1)`, cooldowns `80`/`180`), destinos e operandos literais (raios `3.0`/`20.0`, `10000.0d`, delays `30`/`100`/`60`/`20`, contagem `3` de altares, `tryPlacement(200)`, efeitos `120/1` e `20/0`, knockback `0.4`); os quatro reparos associados à mesma raiz Brimstone Nectar; defaults binários de config e o gate de morte que os consome; recipes/loot exatos.
- **Não provado:** config efetivamente deployada, aceitação real de teleporte/dano/efeito em servidor, probabilidades de worldgen, física de spawn, QA físico, multiplayer/networking, interação com Epic Fight/outros mods e qualquer hook mutador. A ausência/presença de `MAGIC_DEPLETION`-style lockout não é afirmada: o que existe é o gate `isEnabled` lido do bytecode. Nenhum valor de config é prometido como estado de runtime.
- **Autoridade:** BOMD é autoridade sobre `BMDItems`, `BMDBlocks`, `BMDEntities`, `BMDSounds`, `BMDParticles`, config, recipes/loot, mixins e ciclo de vida de bosses. Black Arcana não duplica invocação, teleporte, reparo, cooldown, custo ou efeito.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
