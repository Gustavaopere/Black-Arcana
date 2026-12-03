# Prosperous

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/enchantment/prosperous`; codec `apotheosis:enchantment`; tipo `basic_effect`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [prosperous.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/enchantment/prosperous.json) blob `24e54b4874c60ed163cbc316be44b3409212c87c`. Categorias `apotheosis:breaker`. Peso/qualidade stock `{"quality":0.1,"weight":25}`; exclusividade `[]`, filtro bilateral em geração.   Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | — | — | — | — | — |
| uncommon | 1 | 1 | 1 | 1 | 1 |
| rare | {"min":1,"max":2,"step":0.5} | 1 | 1 | 2 | 3 |
| epic | {"min":1,"max":3,"step":0.5} | 1 | 2 | 3 | 5 |
| mythic | {"min":2,"max":4,"step":0.5} | 2 | 3 | 4 | 6 |

Valores são níveis adicionais de encantamento, não quantidade de drops.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

[AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) enchLevels(GetEnchantmentLevelEvent): void HIGH, guarda reentrância ThreadLocal, gemas antes de afixos. [EnchantmentAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/EnchantmentAffix.java) getEnchantmentLevels(AffixInstance,GetEnchantmentLevelEvent): void lê nível efetivo atual Fortune; EXISTING só chama upgrade se atual>0, soma getInt(L). [EnchantmentHelper.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/item/enchantment/EnchantmentHelper.java.patch) encaminha consulta gameplay para ItemStack.getEnchantmentLevel; [IItemStackExtension.java](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/src/main/java/net/neoforged/neoforge/common/extensions/IItemStackExtension.java) e [EventHooks.java](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/src/main/java/net/neoforged/neoforge/event/EventHooks.java) constroem mapa temporário/disparam evento; lookup nulo retorna nível original. [ItemEnchantmentsComponent.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/component/type/ItemEnchantmentsComponent.java) add (upgrade em Mojang) conserva máximo, limita a 255. Não grava novo encantamento persistente nem conjura; componente do afixo persiste. [ApplyBonusLootFunction.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/loot/function/ApplyBonusLootFunction.java) process usa TOOL, nível efetivo e fórmula da loot table: ore_drops n>0, quantidade inicial ×[1+max(0,U−1)], U inteiro uniforme de 0 a n+1; n=0 conserva quantidade. Outras fórmulas/loot tables têm comportamento próprio. Sem cooldown, custo extra ou alvo externo; não prometer multiplicador fixo de drops.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
