# Affix Staff Ranged Enchantment Prosperous

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/ranged/enchantment/prosperous`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/enchantment/prosperous.json), blob `d2eed6843d049bef3c25ffb158807a4b358efd15`; codec `apotheosis:enchantment`, encantamento `minecraft:looting`, modo SINGLE default.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Níveis adicionais (getInt) |
|---|---|
| apotheosis:epic | 2–3 (passo 0.25) |
| apotheosis:mythic | 3–4 (passo 0.25) |

## `apothic_compats:staff/ranged/enchantment/ancient/prosperous`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/enchantment/ancient/prosperous.json), blob `bc85e2d77e04a7d6e696b2390c453052a673544a`; codec `apotheosis:enchantment`, encantamento `minecraft:looting`, modo SINGLE default.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Níveis adicionais (getInt) |
|---|---|
| ancientreforging:ancient | 4–5 (passo 0.25) |

## Execução, targeting, parâmetros e efeitos

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho ranged não constitui categoria distinta. [EnchantmentAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/EnchantmentAffix.java) blob f46303570f52cf73034668b851a44e241a320d4a; getEnchantmentLevels modo SINGLE usa upgrade(ench,n_atual+getInt(L)), inclusive atual0; cap de Mutable.upgrade255, merge max, não cap vanilla3. AdventureEvents.enchLevels HIGH, ThreadLocal antirreentrância, gems antes dos affixes, consulta gameplay (não grava NBT/encantamento). StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca; L normal [0,1), persistido até2. Pesos relativos.

[Contrato nativo 8.8.0](../✅-apotheosis/affixes/ranged/enchantment/prosperous.md) e fontes pinadas: EnchantmentHelper.getEquipmentLevel consulta slots elegíveis e máximo; Looting stock MAINHAND. LivingEntity.dropFromLootTable ATTACKING_ENTITY=source.getEntity, DIRECT_ATTACKING_ENTITY=source.getDirectEntity. LootFunction EnchantedCountIncrease exige atacante LivingEntity, i efetivo, i!=0 soma round(i*NumberProvider.getFloat(ctx)), limite se>0; LootItemRandomChanceWithEnchantedBonusCondition usa chance encantada se i>0, senão base, RNG<chance. Afixo não duplica loot por si, nem garante drops em todas tabelas. Bolt Malum VOODOO direct projétil, causing owner LivingEntity; consulta de Looting pode usar equipamento ATUAL do owner no momento do loot, não magicDamage ou setItem snapshot. Não inferir arma ainda equipada nem efeito em todas rotas de drops Malum.

## Custos, persistência, integração e validação

Passivo de consulta, sem mana/cast/charges/CD próprios. AFFIXES/RARITY/L e custos nativos do staff. Não escrever encantamento permanente, multiplicar drops ou cobrar novamente. JSONs/source pinados, [Staff](EVIDENCE-MALUM-STAFF-1.8.2.md), host 8.8.0 e MC1.21.1 conforme contrato nativo; SHA-1 release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
