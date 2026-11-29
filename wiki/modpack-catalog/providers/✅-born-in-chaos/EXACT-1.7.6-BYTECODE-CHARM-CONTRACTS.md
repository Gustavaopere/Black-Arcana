# Born in Chaos 1.7.6 — contratos técnicos estáticos de nível 2 (5 Charms)

**Escopo:** 5 ações da família Charm (`charmof_*`), lidas do JAR físico SHA-exato. **+0 novas identidades:** as 17 raízes `COUNTED_EXACT` já estavam provadas no [dossiê de registro](EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md); este lote cobre 5 das 17. As outras 12 raízes ficam para lotes posteriores. Números abaixo são **operandos literais do bytecode**, não valores medidos em jogo.

## Artefato e reprodutibilidade

- Artefato: `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, **11,842,184 bytes**.
- SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`; SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.
- Modlist física posição #84: SHA-1 idêntico — **sem escolha silenciosa de versão**.
- Evidência de publicação: NON-MERGE PR #501 / exact-artifact run 36919074090 / artifact 11190708455.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.item.<Classe>Item
javap -classpath $jar -p -c -constants net.mcreator.borninchaosv.procedures.<Procedimento>
```

## Padrão causal compartilhado (provado nas 5 classes)

- **Gatilho:** `Item.use(Level,Player,InteractionHand) -> super.use then Procedure.execute(level,x,y,z,Entity,ItemStack)`; descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V`.
- **Gate:** entity != null; entity instanceof Player; Player.getInventory().contains(new ItemStack(BornInChaosV1ModItems.ETHEREAL_SPIRIT)); otherwise return with no effect.
- **Durabilidade:** Enchantments.UNBREAKING level > 0 and Math.random() < 0.5d -> skip ItemStack.hurtAndBreak; otherwise hurtAndBreak(1) on ServerLevel (both consumer lambdas are empty).
- **Consumo:** Player.getInventory().clearOrCountMatchingItems(predicate == ETHEREAL_SPIRIT, 1, inventoryMenu.getCraftSlots()) -> removes exactly 1 Ethereal Spirit.
- **Cooldown:** `1200` ticks no item de origem.
- **Som:** server Level.playSound / client Level.playLocalSound at player x,y,z; ResourceLocation born_in_chaos_v1:charm_of_*_use; SoundSource.NEUTRAL; pitch 1.0f.
- **Efeitos:** LivingEntity effects applied only when !LivingEntity.level().isClientSide() (server); animação: LivingEntity.swing(MAIN_HAND,true) if main-hand item is the charm; else swing(OFF_HAND,true) if off-hand item is the charm.
- **Aquisição:** Missioner/Missionary Raider loot table + rare-loot tags (from SHA-exact acquisition index).

## Contratos por Charm

| ID | Ficha | Classe item | Procedimento | Efeitos (operandos) | Som (volume) | Extra |
|---|---|---|---|---|---|---|
| `born_in_chaos_v1:charmof_endurance` | `charm-endurance.md` | `CharmofEnduranceItem` | `CharmofEnduranceproProcedure` | `MobEffects.MOVEMENT_SPEED` por 1800 ticks, amplifier 2 (vanilla Speed III convention (amplifier 2)) | `born_in_chaos_v1:charm_of_endurance_use` (0.8f) | Player.getFoodData().setSaturation(20.0f) |
| `born_in_chaos_v1:charmof_fury` | `charm-fury.md` | `CharmofFuryItem` | `CharmofFuryproProcedure` | `BornInChaosV1ModMobEffects.MEDIUM_RAMPAGE` por 1800 ticks, amplifier 0 (provider-owned DeferredHolder effect; downstream behavior is provider authority); `MobEffects.REGENERATION` por 20 ticks, amplifier 3 (vanilla Regeneration IV convention (amplifier 3)) | `born_in_chaos_v1:charm_of_rage_use` (0.6f) | none |
| `born_in_chaos_v1:charmof_power` | `charm-strength.md` | `CharmofPowerItem` | `CharmofPowerPriShchielchkiePKMProcedure` | `MobEffects.DAMAGE_BOOST` por 1800 ticks, amplifier 2 (vanilla Strength III convention (amplifier 2)) | `born_in_chaos_v1:charm_of_strenght_use` (0.8f) | none |
| `born_in_chaos_v1:charmof_resistance` | `charm-resistance.md` | `CharmofResistanceItem` | `CharmofResistanceproProcedure` | `MobEffects.DAMAGE_RESISTANCE` por 1800 ticks, amplifier 1 (vanilla Resistance II convention (amplifier 1)) | `born_in_chaos_v1:charm_of_protection_use` (0.7f) | none |
| `born_in_chaos_v1:charmof_stealth` | `charm-stealth.md` | `CharmofStealthItem` | `CharmofStealthproProcedure` | `MobEffects.INVISIBILITY` por 1800 ticks, amplifier 2 (amplifier beyond level 1 has no extra vanilla effect; reported verbatim) | `born_in_chaos_v1:charm_of_stealth_use` (0.8f) | none |

## Fronteira do contrato

- **Provado:** identidade SHA-exata de classe/procedimento; wiring `use()->execute`; gate de Ethereal Spirit; consumo; durabilidade; cooldown; efeitos, duração/amplifier, som e animação. Nenhum custo ou cast extra é criado pelo Black Arcana.
- **Não provado:** config efetiva do pack, loot/datapack carregado, dados de `config/`, duração/efeito real em servidor, `MEDIUM_RAMPAGE` downstream (autoridade do provider), QA físico, multiplayer/networking e interoperabilidade com outros mods. Amplitudes convertidas para convenção vanilla são interpretação rotulada; operandos brutos são os números acima.
- **Autoridade:** Born in Chaos possui `BornInChaosV1ModItems`, `BornInChaosV1ModMobEffects`, recipes/loot e procedimentos; Black Arcana não duplica custo, cast, cooldown ou lifecycle.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
