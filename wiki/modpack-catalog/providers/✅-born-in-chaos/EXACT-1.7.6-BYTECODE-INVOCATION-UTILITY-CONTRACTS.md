# Born in Chaos 1.7.6 — contratos técnicos estáticos de nível 2 (3 utilitários/áreas)

**Escopo:** 3 raízes `COUNTED_EXACT` lidas do JAR físico SHA-exato: `staff_of_magic_arrows`, `stormcallers_horn` e a raiz compartilhada `frostbitten_blade` + `icy_sweetness` (`Icy Splash`). **+0 novas identidades:** as 17 raízes já estavam fixadas no [dossiê de registro](EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md); com os lotes de Charms (5), Wards (2), invocações/utilitários (4) e este, 14 das 17 estão certificadas e 3 permanecem para o lote final. Projétil, partículas, efeitos, cooldowns, durabilidade e consumidores são liquidação das **mesmas raízes**, não objetos adicionais. Números abaixo são operandos literais do bytecode/decompilação de apoio, não valores medidos em jogo.

## Artefato e reprodutibilidade

- Artefato: `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, **11,842,184 bytes**.
- SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`; SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.
- Modlist física posição #84: SHA-1 idêntico — sem escolha silenciosa de versão. Uma nova consulta ao repositório `neoforge-rpg-skilltree` não localizou, via listagem/search disponíveis, um arquivo de modlist atualizado; a linha #84 da auditoria física permanece como evidência de identidade e a limitação é registrada, sem substituir artefato.
- Evidência de publicação: NON-MERGE PR #501 / exact-artifact run `36919074090` / artifact `11190708455`.
- Os despejos `javap` usados na auditoria ficam apenas em `scratch/born-chaos-evidence/javap/`; a descompilação de apoio em `scratch/born-chaos-evidence/decompiled-sublotA/`; nenhum JAR, classe ou asset é versionado.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.StaffOfMagicArrowsAItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.StaffofMagicArrowsPriIspolzovaniiStrielkovoghoPriedmietaProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.entity.StaffofMagicArrowsProjectileEntity
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.StaffofMagicArrowsProjectileKoghdaSnariadPopadaietVSushchnostProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.StaffofMagicArrowsKoghdaSnariadLietitTaktProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.StormcallersHornItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.StormcallersHornPriShchielchkiePKMProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.StormcallersHornPriZaviershieniiIspolzovaniiaProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.FrostbittenBladeItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.IcySweetnessItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.FrostbittenBladePriShchielchkiePKMProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.FrostbittenBladePriUdariePoSushchnostiInstrumientomProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.potion.SnowStormMobEffect
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.SnowStormPriNalozhieniiEffiektaProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.SnowStormKazhdyiTikVoVriemiaEffiektaProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.potion.BoneChillingMobEffect
```

## Contratos por raiz

### `born_in_chaos_v1:staff_of_magic_arrows` — [staff-magic-arrows.md](actions/staff-magic-arrows.md)

- **Identidade e item:** `StaffOfMagicArrowsAItem` é `Item implements GeoItem`, com `durability(150)`, `fireResistant`, `Rarity.COMMON`, `enchantmentValue=20`, `ATTACK_DAMAGE +3.0` e `ATTACK_SPEED -2.4` (ambos `Operation.ADD_VALUE`, `MAINHAND`) (`StaffOfMagicArrowsAItem` offsets 8-61, 193).
- **Ativação:** `use(Level,Player,InteractionHand)` chama `super.use` e então `StaffofMagicArrowsPriIspolzovaniiStrielkovoghoPriedmietaProcedure.execute(world,x,y,z,entity,ar.getObject())`; `hurtEnemy` debita `hurtAndBreak(1,...)`. Descritor do procedimento: `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V`.
- **Gate/custo:** se o inventário contém `SPIRITUAL_DUST`, o procedimento dispara o tiro forte e, fora de `CREATIVE`, remove exatamente 1 unidade com `clearOrCountMatchingItems`. Se não contém, dispara o tiro fraco. Não há gate de `MAGIC_DEPLETION` neste procedimento.
- **Tiro forte/fraco:** `StaffofMagicArrowsProjectileEntity` com `setOwner`, `setSilent(true)`, `setBaseDamage(3.0f)` com dust e `1.8f` sem dust; `knockback=1`, `piercing=(byte)5`, origem `(x,eyeY-0.1,z)`, `shoot(lookAngle,5.0f,0.0f)` e `addFreshEntity` somente fora do cliente (offsets 151, 210, 390-416, 952-1014).
- **Efeitos de disparo:** som `born_in_chaos_v1:magic_staff_shoot`, NEUTRAL, `0.6f/1.0f`; `RITUAL` 5 partículas em `(x,y+1,z)`, spread `0.3/0.3/0.3`, speed `0.1` (258-358). NBT `geckoAnim=shot_right` ou `shot_left`, swing da mão correspondente e `hurtAndBreak(1)` no stack da mão que segura o cajado (496, 636).
- **Cooldown:** `addCooldown(STAFF_OF_MAGIC_ARROWS,25)` com conjunto completo `NIGHTMARE_MANTLEOFTHE_NIGHT` (HEAD, LEGS, CHEST, FEET); caso contrário `40`. Aplica-se nos dois ramos, com e sem dust (832-869, 1587-1626).
- **Consumidores (+0):** `StaffofMagicArrowsProjectileEntity.onHitEntity` chama o procedimento de acerto (`MAGICHIT` 5 em `entity.y+1.0`, spread `0.3/0.4/0.3`, speed `0.1`); `tick` chama o procedimento de voo (`MAGICTRAIL` 1 na posição do projétil, spread `0`, speed `0.1`) e descarta o projétil quando `inGround`. `PROJECTILE_ITEM` e pickup padrão são `SPIRITUAL_DUST`. Esses efeitos não criam nova raiz.

### `born_in_chaos_v1:stormcallers_horn` — [stormcallers-horn-snow-storm.md](actions/stormcallers-horn-snow-storm.md)

- **Identidade e item:** `StormcallersHornItem` tem `durability(150)`, `Rarity.COMMON`, `enchantmentValue=15`, `UseAnim.BOW` e `getUseDuration=60` (offsets 8-38).
- **Ativação dupla:** `use` chama `super.use`, `entity.startUsingItem(hand)` e `StormcallersHornPriShchielchkiePKMProcedure.execute(...)`; `finishUsingItem` e `releaseUsing` chamam `StormcallersHornPriZaviershieniiIspolzovaniiaProcedure.execute(world,entity,itemstack)`. O som de início é `born_in_chaos_v1:krampus_horn_use`, NEUTRAL, `1.0f/1.0f`, somente se o item não está em cooldown (procedimento offsets 71-121).
- **Gate:** o procedimento de conclusão exige `entity != null` e nenhum `SNOW_STORM` ativo no `LivingEntity`; se já houver efeito, retorna sem efeito. Não há `MAGIC_DEPLETION` neste procedimento.
- **Conjunto completo:** HEAD/CHEST/LEGS/FEET `NIGHTMARE_MANTLEOFTHE_NIGHT_*` → cooldown **1000** em `itemstack.getItem()`, `hurtAndBreak(1,...)` em `ServerLevel` e `SNOW_STORM` **900 ticks, amplifier 0** (205-277).
- **Sem conjunto:** cooldown **1500**, `hurtAndBreak(1,...)` em `ServerLevel` e `SNOW_STORM` **800 ticks, amplifier 0** (306-378).
- **Consumidor `SNOW_STORM` (+0):** `SnowStormMobEffect` é `BENEFICIAL`, cor `-4198145`; `onEffectStarted` chama `SnowStormPriNalozhieniiEffiektaProcedure`, que aplica animação `"rage"` somente a `KrampusEntity`. O per-tick é detalhado abaixo; efeito e animação pertencem à mesma raiz do chifre.

### Raiz compartilhada `frostbitten_blade` + `icy_sweetness` — [icy-splash.md](actions/icy-splash.md)

- **Identidade:** `FrostbittenBladeItem` e `IcySweetnessItem` são `SwordItem` com `createAttributes(TOOL_TIER,5.0f,-2.6f)`, `fireResistant`, `enchantmentValue=17`, reparo com `DARK_METAL_INGOT` + `PERMAFROST_SHARD`. `TOOL_TIER`: 1100 usos para Frostbitten e 2000 para Icy; speed `7.0`, bônus de dano `0.0`, `INCORRECT_FOR_NETHERITE_TOOL`. Ambos os `use` chamam o mesmo `FrostbittenBladePriShchielchkiePKMProcedure` e ambos os `hurtEnemy` chamam o mesmo `FrostbittenBladePriUdariePoSushchnostiInstrumientomProcedure`; por isso são **uma raiz semântica com dois owners**, não duas identidades independentes.
- **Ativação (direita):** se o `Player` não está em cooldown do item, `addCooldown(itemstack.getItem(),240)` e `hurtAndBreak(1,...)` em `ServerLevel` (62-92). Sons: `entity.player.hurt_freeze` NEUTRAL `0.8f/1.0f` e `born_in_chaos_v1:krampus_blow` NEUTRAL `0.6f/1.0f` (138-281).
- **Partículas no usuário:** `SNOWCLOUD` 25 em `y+0.2`, spread `1.4/0.1/1.4`, speed `0.1`; `WANINGSNOWFLAKE` 14 em `y+1.5`, spread `1.3/0.8/1.3`, speed `0.2`; `LITTLESNOWFLAKE` 17 em `y+1.5`, spread `1.4/0.8/1.4`, speed `0.2` (320-465). Swing da mão que segura o item.
- **AOE:** AABB centrada no usuário inflada em **3.75**, ordenada por `distanceToSqr`. Exclui o próprio usuário e `TamableAnimal` domesticado por ele. **Não há exclusão de Krampus neste procedimento** (diferença em relação ao procedimento de acerto).
- **Sem conjunto completo:** dano `DamageTypes.FREEZE = (amplifier de BONE_CHILLING) + 2`; se amplifier `< 6`, aplica `BONE_CHILLING` 240 ticks com `amplifier + 1`; se `>= 6`, aplica 240 ticks amplifier 6 (1634-1825).
- **Com conjunto completo:** dano `FREEZE = amplifier + 4`; se amplifier `<= 5`, aplica 240 ticks com `amplifier + 2`; se `>= 6`, aplica 240 ticks amplifier 6 (783-1334). O ramo completo termina com `return`, executando uma única passagem da AOE.
- **Por alvo:** `LITTLESNOWFLAKE` 7 e `WANINGSNOWFLAKE` 4 em `y+1.4`, spread `0.25/0.25/0.25`, speed `0.1`; som `entity.player.hurt_freeze` NEUTRAL `0.8f/1.0f` (954-1037, 1540-1623).
- **Acerto com a espada (`hurtEnemy`):** `KrampusEntity` e `KrampusHenchmanEntity` são excluídos. Sem `BONE_CHILLING`: aplica 240 ticks amplifier 0; com amplifier `>= 6`: 80 ticks amplifier 6; com amplifier `< 6`: duração `atual - 5`, amplifier `atual + 1` (39-414). Som e partículas por alvo são os mesmos do AOE; o procedimento não adiciona dano direto além do `super.hurtEnemy`.
- **Estado `BONE_CHILLING`:** `BoneChillingMobEffect` é `HARMFUL`, cor `-3611673`, com `MOVEMENT_SPEED` `-0.1` em `ADD_MULTIPLIED_BASE` — contexto do efeito que os procedimentos acima consomem, não nova raiz.

## Consumidor per-tick `SNOW_STORM` (detalhamento da mesma raiz)

- **Efeito:** `SnowStormMobEffect.shouldApplyEffectTickThisTick` retorna `true`; `applyEffectTick` chama `SnowStormKazhdyiTikVoVriemiaEffiektaProcedure.execute(world,x,y,z,entity)`.
- **Partículas no portador:** `SNOWCLOUD` 3 em `y+0.2`, spread `1.4/0.1/1.4`, speed `0.1`; `LITTLESNOWFLAKE` 3 em `y+2.0`, spread `1.0/0.6/1.0`, speed `0.2`; `WANINGSNOWFLAKE` 1 em `y+2.0`, spread `1.0/0.6/1.0`, speed `0.1` (40-174).
- **Relógio:** campo persistente `freezing`; se `0.0`, passa a `40.0`, caso contrário decrementa `1.0`. Quando chega a `0.0`, executa a AOE (183-236).
- **Filtros da AOE:** raio **3.75**, ordenado por distância; exclui portadores de `SNOW_STORM`, `KrampusEntity`, `KrampusHenchmanEntity`, `ItemEntity` e `TamableAnimal` domesticado pelo portador (271-287).
- **Tabela de escalonamento (dano `FREEZE` / novo `BONE_CHILLING`):** sem efeito `1.0` / `80,0`; amp 0 → `1.0` / `100,1`; amp 1 → `1.0` / `200,2`; amp 2 → `2.0` / `140,3`; amp 3 → `2.0` / `100,4`; amp 4 → `3.0` / `100,5`; amp 5 → `3.0` / `80,6`; amp `>= 6` → `4.0` / `80,6` (468-1540).
- **Por alvo da AOE:** som `entity.player.hurt_freeze` NEUTRAL `0.8f/1.0f`; `LITTLESNOWFLAKE` 4 e `WANINGSNOWFLAKE` 2 em `y+1.4`, spread `0.25/0.25/0.25`, speed `0.1` (1555-1795).
- **Congelamento de bloco:** se o portador é `Player` e o bloco em `y-1` é `WATER`, `KELP_PLANT`, `SEAGRASS` ou `TALL_SEAGRASS`, `setBlock(...,FROSTED_ICE.defaultBlockState(),3)` (1799-1920).

## Fronteira do contrato

- **Provado:** identidade SHA-exata de itens, procedimentos, projétil, efeitos e classes de apoio; wiring `use/finishUsing/releaseUsing/hurtEnemy -> execute`; gates; custo de inventário, durabilidade e cooldowns; operandos de dano, efeitos, partículas, som e escalonamento; equivalência de procedimento compartilhada entre as duas espadas; consumidores de projétil e per-tick.
- **Não provado:** config/loot efetivamente carregados, aceitação real de dano/efeito em servidor, física de projétil, QA físico, multiplayer/networking, interoperabilidade com outros mods e qualquer hook mutador. Nenhum `MAGIC_DEPLETION` aparece nos procedimentos auditados destas três raízes; a ausência é observação de bytecode, não promessa de runtime.
- **Correção semântica:** o AOE de `Icy Splash` não filtra Krampus; quem filtra `KrampusEntity`/`KrampusHenchmanEntity` é o procedimento de acerto da espada. O `SNOW_STORM` é categorizado como `BENEFICIAL`, mas a animação `"rage"` no início do efeito é específica para `KrampusEntity`.
- **Autoridade:** Born in Chaos é autoridade sobre `BornInChaosV1ModItems`, `BornInChaosV1ModMobEffects`, `BornInChaosV1ModParticleTypes`, recipes/loot e procedimentos. Black Arcana não duplica custo, cast, cooldown, dano, efeito ou lifecycle.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
