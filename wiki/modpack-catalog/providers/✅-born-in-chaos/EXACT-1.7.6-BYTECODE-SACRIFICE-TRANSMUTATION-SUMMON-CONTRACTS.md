# Born in Chaos 1.7.6 — contratos técnicos estáticos de nível 2 (3 finais: sacrifício, transmutação, invocação controlada)

**Escopo:** 3 raízes `COUNTED_EXACT` finais lidas do JAR físico SHA-exato: `dark_ritual_dagger`, `transmuting_elixir` e `bonescaller_staff`. **+0 novas identidades:** as 17 raízes já estavam fixadas no [dossiê de registro](EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md); com os lotes de Charms (5), Wards (2), invocações/utilitários (4), utilitários/área (3) e este, as **17/17** raízes ficam certificadas. Entidades controladas, efeitos, partículas, sons, tabelas de transmutação e consumidores são liquidação das **mesmas raízes**, não objetos adicionais. Números abaixo são operandos literais do bytecode/decompilação de apoio, não valores medidos em jogo.

## Artefato e reprodutibilidade

- Artefato: `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, **11,842,184 bytes**.
- SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`; SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.
- Modlist física posição #84: SHA-1 idêntico — sem escolha silenciosa de versão. Uma nova consulta ao repositório `neoforge-rpg-skilltree` não localizou, via listagem/search disponíveis, um arquivo de modlist atualizado; a linha #84 da auditoria física permanece como evidência de identidade e a limitação é registrada, sem substituir artefato.
- Os despejos `javap` usados na auditoria ficam apenas em `scratch/born-chaos-evidence/javap/`; a descompilação de apoio em `scratch/born-chaos-evidence/decompiled-sublotB/` (Vineflower 1.12.0, `--silent --folder`), ambas fora do versionamento. Nenhum JAR, classe ou asset é versionado.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.DarkRitualDaggerItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.DarkRitualDaggerPProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.potion.SacrificeMobEffect
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.TransmutingElixirItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.TransmutingElixirclicProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.TransmutingElixirPriShchielchkiePKMPoBlokuProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.TransmutingElixirPriPoluchieniiPriedmietaPoRietsieptuProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.BonescallerStaffItem
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.StaffoftheSummonerPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.BonescallerStaffKazhdyiTikVInvientarieProcedure
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.StaffoftheSummonerPriPoluchieniiPriedmietaPoRietsieptuProcedure
```

## Contratos por raiz

### `born_in_chaos_v1:dark_ritual_dagger` — [dark-ritual-dagger-sacrifice.md](actions/dark-ritual-dagger-sacrifice.md)

- **Identidade e item:** `DarkRitualDaggerItem` é `SwordItem`. `TOOL_TIER`: `getUses=700`, `getSpeed=4.0F`, `getAttackDamageBonus=0.0F`, `INCORRECT_FOR_NETHERITE_TOOL`, `getEnchantmentValue=20`, reparo com `DARK_METAL_INGOT` + `NIGHTMARE_CLAW`; construtor `super(TOOL_TIER, createAttributes(TOOL_TIER,5.0F,-2.0F).fireResistant())` (`DarkRitualDaggerItem` offsets 21-54).
- **Ativação:** listener de interação do provedor chama `DarkRitualDaggerPProcedure.execute(world,x,y,z,entity,sourceentity)`. Gate da assinatura privada: `entity != null && sourceentity != null`, `sourceentity instanceof Player` **e** `!sourceentity.hasEffect(SACRIFICE)` (offsets 50-51). Dentro de cada ramo exige adicionalmente a dagger na mão principal; ramo sem conjunto exige o conjunto Nightmare completo, ramo de controlado exige uma das entidades controladas (`ControlledBabySkeletonEntity`, `MrPumpkinControlledEntity`, `ControlledSpiritualAssistantEntity`) — ver offsets 52-64, 754-953, 1520-1536.
- **Dano/base:** todos os ramos aplicam `entity.hurt(DamageSource(world.holderOrThrow(DamageTypes.GENERIC), sourceentity), 100.0F)` (offsets 77, 140, 201, 261, 319 + equivalentes).
- **Partículas/som comuns:** `RITUAL` **15** em `(x+0.5,y+0.5,z+0.5)`, spread `0.3/0.3/0.3`, speed `0.3`; `SWAP` **1** em `(x+0.5,y+1.0,z+0.5)`, spread/speed `0.1`; som `entity.iron_golem.damage` NEUTRAL `1.0F/1.0F` (descompilação offsets 91-95, 154-158, 215-219, 275-279, 333-337; bytecode offsets 2401-2505); swing `MAIN_HAND`, `hurtAndBreak(1,...)` no stack da mão principal e `addCooldown(DARK_RITUAL_DAGGER,30)` (bytecode offsets 657-748, 1389-1474).
- **Tabela de benefício (mesmo root, 5 ramos):**

  | Ramo | Alvo | REGENERATION | DAMAGE_BOOST | `SACRIFICE` no jogador |
  |---|---|---|---|---|
  | conjunto Nightmare completo + `Animal` `maxHealth <= 15` | animal | `1000,1` | `1000,1` | `30,0` |
  | dagger na mão principal + entidade controlada | controlado | `500,1` | `500,1` | `30,0` |
  | `Animal` `10 < maxHealth <= 15` | animal | `500,1` | `500,0` | `30,0` |
  | `Animal` `maxHealth <= 10` | animal | `300,0` | `300,0` | `30,0` |
  | conjunto completo + entidade controlada | controlado | `1500,1` | `1500,1` | `30,0` |

  Valores lidos da descompilação offsets 76-87, 133-150, 199-211, 260-271, 319-329; `SACRIFICE` é `new MobEffectInstance(BornInChaosV1ModMobEffects.SACRIFICE,30,0,false,false)`.
- **Efeito `SACRIFICE`:** `SacrificeMobEffect extends MobEffect`, categoria `HARMFUL`, cor `-13882063`; extensões de cliente escondem o efeito no inventário e na GUI (`isVisibleInInventory=false`, `isVisibleInGui=false`, `renderInventoryText=false`). É o *lockout* consultado no gate, não uma nova raiz.

### `born_in_chaos_v1:transmuting_elixir` — [transmuting-elixir.md](actions/transmuting-elixir.md)

- **Identidade e item:** `TransmutingElixirItem extends Item`, `new Properties().stacksTo(64).fireResistant().rarity(Rarity.EPIC)`. `useOn(UseOnContext)` chama `super.useOn` e `TransmutingElixirPriShchielchkiePKMPoBlokuProcedure.execute(level,cclickedPos.x/y/z,itemInHand)` e retorna `InteractionResult.SUCCESS` (offsets 21-46). `onCraftedBy` chama `TransmutingElixirPriPoluchieniiPriedmietaPoRietsieptuProcedure.execute(entity)` e concede `born_in_chaos_v1:transmutalogy` a `ServerPlayer` quando o avanço existe e não está completo.
- **Gate da rota entidade:** `entity != null && sourceentity != null` e `sourceentity.getMainHandItem().getItem() == TRANSMUTING_ELIXIR` (offsets 56-59). Não há `MAGIC_DEPLETION` neste procedimento.
- **Tabela entidade→entidade (9 mapeamentos, +0 raízes):** cada ramo toca som `born_in_chaos_v1:zombie_clown_attack` NEUTRAL `1.0/1.0`, partículas `INTOXICATIND_BOMB_PART` **10** em `(x+0.5,y+1.0,z+0.5)` spread `0.3/0.4/0.3` speed `0.1`, spawna em `(x+0.5,y,z+0.5)` com `MOB_SUMMONED`, copia rotação da entidade original, faz `shrink(1)` na mão principal e `entity.discard()` fora do cliente. Ordem dos ramos (descompilação offsets 60-521):

  | Entrada | Saída |
  |---|---|
  | `BabySkeletonEntity` | `BONE_IMP` |
  | `CorpseFlyEntity` | `BLOODY_GADFLY` |
  | `Pig` | `EntityType.HOGLIN` |
  | `Creeper` | `PHANTOM_CREEPER` |
  | `Zombie` | `ZOMBIE_BRUISER` |
  | `DecrepitSkeletonEntity` | `SKELETON_THRASHER` |
  | qualquer outra entidade não excluída | `INFERNAL_SPIRIT` + avanço `born_in_chaos_v1:infernal_medicine` (offsets 395, 414-424) |
  | `SearedSpiritEntity` / `SearedSpiritNotDespawnEntity` | `DIRE_HOUND_LEADER` |
  | `DreadHoundEntity` / `DreadHoundNotDespawnEntity` | `CORPSE_FISH` |

  Exclusões explícitas antes do ramo genérico: `Salmon`, `TropicalFish`, `Cod` (offset 160), `DreadHound*` (offset 210) e `SearedSpirit*` (offset 211) — os dois últimos são redirecionados nos ramos finais, não descartados sem efeito.
- **Tabela bloco→bloco (7 mapeamentos, +0 raízes):** todos fazem `itemstack.shrink(1)`, `world.setBlock(...,3)` preservando propriedades do estado antigo, som `zombie_clown_attack` NEUTRAL `1.0/1.0` e partículas; o primeiro adiciona `entity.wither.spawn` NEUTRAL `1.0/0.8`:

  | Entrada | Saída / efeito |
  |---|---|
  | `INFERNAL_EVIL_PUMPKIN` ou `INFERNAL_EVIL_PUMPKIN_S` | `AIR` + spawn `LORD_PUMPKINHEAD` `MOB_SUMMONED` com `YRot` aleatório (offsets 27-37, `wither.spawn` 68-75, `POOF` 20 em 87) |
  | `MAGMA_BLOCK` | `FEL_SOIL` (offsets 89-105) |
  | `RAW_GOLD_BLOCK` | `ANCIENT_DEBRIS` (offsets 135-151) |
  | `OBSIDIAN` | `CRYING_OBSIDIAN` (offsets 181-197) |
  | `AMETHYST_BLOCK` | `DIAMOND_BLOCK` (offsets 227-243) |
  | `SLIME_BLOCK` | `HONEY_BLOCK` (offsets 273-289) |
  | `IRON_BLOCK` | `DARK_METAL_BLOCK` (offsets 319-335) |

### `born_in_chaos_v1:bonescaller_staff` — [bonescaller-staff-controlled-summon.md](actions/bonescaller-staff-controlled-summon.md)

- **Identidade e item:** `BonescallerStaffItem extends Item implements GeoItem`, `durability(150)`, `fireResistant`, `Rarity.COMMON`, `shouldCauseReequipAnimation=false`, controladores GeckoLIB `idle`/`procedure` (offsets 29-89). `useOn(UseOnContext)` chama `super.useOn` e `StaffoftheSummonerPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure.execute(level,x,y,z,player,itemInHand)` (offsets 101-109); `inventoryTick` chama `BonescallerStaffKazhdyiTikVInvientarieProcedure.execute(...)` (offset 231); `onCraftedBy` chama `StaffoftheSummonerPriPoluchieniiPriedmietaPoRietsieptuProcedure.execute(entity)` e concede `born_in_chaos_v1:compact_necromancy` a `ServerPlayer`.
- **Gate comum (6 ramos):** `entity != null`; o bloco clicado `canOcclude()`, o bloco acima **não** `canOcclude()` e o portador **não** tem `MAGIC_DEPLETION` (descompilação offsets 41-43, 140-142, 231-233, 330-332, 430-432, 521-523; bytecode offsets 38-199 confirmam o conjunto Nightmare antes do gate). Ao aceitar, aplica `MAGIC_DEPLETION` **460,0** ao portador (offset 45), `hurtAndBreak(1,...)` no stack da mão que segura o cajado (offsets 49, 148, 239, 338, 438, 529).
- **Tabela de invocação (6 ramos = mão × conjunto; +0 raízes):**

  | Mão | Condição de equipamento | Entidade invocada | Quantidade / posições relativas |
  |---|---|---|---|
  | principal | conjunto Nightmare completo | `CONTROLLED_BABY_SKELETON` | 3: `(+0.2,+1,+0.2)`, `(+0.8,+1,+0.2)`, `(+0.5,+1,+0.8)` |
  | principal | `SPIRITUAL_GUIDE_SOMBRERO_HELMET` | `CONTROLLED_SPIRITUAL_ASSISTANT` | 2: `(+0.2,+1,+0.2)`, `(+0.8,+1,+0.2)` |
  | principal | apenas o cajado | `CONTROLLED_BABY_SKELETON` | 2: `(+0.2,+1,+0.5)`, `(+0.8,+1,+0.5)` |
  | secundária | conjunto Nightmare completo | `CONTROLLED_BABY_SKELETON` | 3: `(+0.2,+1,+0.5)`, `(+0.8,+1,+0.5)`, `(+0.5,+1,+0.8)` |
  | secundária | `SPIRITUAL_GUIDE_SOMBRERO_HELMET` | `CONTROLLED_SPIRITUAL_ASSISTANT` | 2: `(+0.2,+1,+0.5)`, `(+0.8,+1,+0.5)` |
  | secundária | apenas o cajado | `CONTROLLED_BABY_SKELETON` | 2: `(+0.2,+1,+0.5)`, `(+0.8,+1,+0.5)` |

  Todo spawn usa `MobSpawnType.MOB_SUMMONED` e `setYRot(world.getRandom().nextFloat()*360.0F)` (bytecode offsets 384-584, 1158-1285, 1824-1951, 2645-2845, 3419-3546, 4085-4212). Efeitos comuns a cada ramo: som `entity.skeleton.ambient` NEUTRAL `1.0/1.0` e `entity.evoker.prepare_attack` NEUTRAL `0.5/1.0`; partículas `POOF` **10** e `RITUAL` **6** em `(x+0.5,y+1.0,z+0.5)` (POOF spread `0.5/0.5/0.5`, RITUAL spread `0.5/0.4/0.5`, ambas speed `0.1`); NBT `geckoAnim=invocation_right` (mão principal) ou `invocation_left` (secundária).
- **Consumidor per-tick (+0):** `BonescallerStaffKazhdyiTikVInvientarieProcedure.execute` varre AABB centrada no portador inflada em **5.0**, ordena por `distanceToSqr` e, para `ControlledBabySkeletonEntity`/`ControlledSpiritualAssistantEntity` que são `TamableAnimal` ainda não domesticados e com um `Player` por perto, chama `_toTame.tame(_owner)` (offsets 14-29). A domesticação é liquidação da mesma invocação, não nova raiz.
- **Correção de fronteira:** `BonecallProcedure` **não** pertence a esta raiz. Varredura de constantes no JAR mostra sua única referência em `net/mcreator/borninchaosv/entity/SupremeBonescallerStage2Entity.class` (chefe), não em `BonescallerStaffItem` nem em nenhum procedimento do cajado; por isso não é atribuído aqui. O dossiê registra a distinção para evitar agregação indevida de efeitos de outra entidade.

## Fronteira do contrato

- **Provado:** identidade SHA-exata de itens, procedimentos, efeitos e classes de apoio; wiring `useOn/use/inventoryTick/onCraftedBy -> execute`; gates; custo (`shrink(1)`, `hurtAndBreak(1)`), cooldowns e durabilidade; operandos literais de dano, efeitos, partículas, som e tabelas de mapeamento; equivalência de procedimento compartilhada; consumidores de entidade controlada e avanços.
- **Não provado:** config/loot efetivamente carregados, aceitação real de dano/efeito em servidor, física de spawn, QA físico, multiplayer/networking, interoperabilidade com outros mods e qualquer hook mutador. O lockout da adaga usa `SACRIFICE` (gate e efeito `30,0`), sem `MAGIC_DEPLETION` no procedimento auditado; o cajado usa `MAGIC_DEPLETION` como **gate e efeito aplicado** (`460,0`); a transmutação não apresenta nenhum dos dois nos procedimentos auditados. Ausência/presença é observação de bytecode, não promessa de runtime.
- **Autoridade:** Born in Chaos é autoridade sobre `BornInChaosV1ModItems`, `BornInChaosV1ModMobEffects`, `BornInChaosV1ModParticleTypes`, `BornInChaosV1ModEntities`, recipes/loot, avanços e procedimentos. Black Arcana não duplica custo, cast, cooldown, dano, efeito, tabela de transmutação ou lifecycle.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
