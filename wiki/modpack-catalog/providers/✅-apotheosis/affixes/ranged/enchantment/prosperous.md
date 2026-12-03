# Prosperous

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/enchantment/prosperous; codec apotheosis:enchantment; tipo ability; categorias apotheosis:bow. Efeito/encantamento minecraft:looting. Peso 25, qualidade 0.1; exclusive_set vazio. [prosperous.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/enchantment/prosperous.json); blob Git SHA-1 `c54071c8cd57ad63e4788c22a8c584cb05cad459`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

[EnchantmentAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/EnchantmentAffix.java) getEnchantmentLevels(AffixInstance,GetEnchantmentLevelEvent):void usa mode SINGLE default, acrescenta getInt(L) ao nível atual inclusive zero via upgrade; [ItemEnchantmentsComponent.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/component/type/ItemEnchantmentsComponent.java) Builder.add limita nível candidato a 255 e mantém maior valor. [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) enchLevels HIGH usa lock ThreadLocal contra reentrância (limpeza no retorno normal), gems antes de affixes. [IItemStackExtension.java](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/src/main/java/net/neoforged/neoforge/common/extensions/IItemStackExtension.java) gameplay getEnchantmentLevel passa EventHooks, não grava NBT de encantamento. [EnchantmentHelper.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/item/enchantment/EnchantmentHelper.java.patch) converte getItemEnchantmentLevel para consulta gameplay. [EnchantmentHelper.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/enchantment/EnchantmentHelper.java) getEquipmentLevel consulta slots elegíveis do encantamento e retorna máximo, não soma nem snapshot da flecha. [EnchantedCountIncreaseLootFunction.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/loot/function/EnchantedCountIncreaseLootFunction.java) exige attacking_entity LivingEntity, consulta nível i, se i!=0 acrescenta round(i*count.nextFloat(ctx)), aplica limite quando >0. Loot tables governam count/condições; não garante quantidade fixa ou aumento de todos drops. Sem CD, mana, AOE ou dano próprio.

## Parâmetros e escalonamento

Níveis adicionais de gameplay (inteiro truncado).

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"min":6,"max":8,"step":0.25} | 6 | 7 | 8 | 10 |
| mythic | {"min":8,"max":10,"step":0.25} | 8 | 9 | 10 | 12 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
