# Mythic — raridade

**✅ Contrato técnico estático — fonte da versão exata, sem nova paridade binária comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

[JSON stock da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/rarities/mythic.json), blob Git `30c8b6557ea4c52721a8e1f5c262b158c46d3009`, idêntico ao histórico. JAR físico previamente observado: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0, Placebo 9.9.4. Perfil Mythic e override Shears idênticos; geração pode alcançar novos afixos, inclusive toggles elegíveis. Malice é pipeline distinto; não extrapolar as regras de reroll de raridade. [Dossiê diferencial](../GEMS-DIMENSIONAL-RARITIES-8.9.0.md). Os parâmetros e a cadeia abaixo são a prova histórica reutilizada, sujeita às ressalvas atuais acima; não constituem nova leitura binária. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e proveniência

Apotheosis 8.8.0 / Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. JAR declarado `Apotheosis-1.21.1-8.8.0.jar`, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; [modlist #030](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Fonte fixada `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`; sem releitura física do JAR ou paridade binária comprovada.

Registry dinâmico `rarities`, ID `apotheosis:mythic`, codec `apotheosis:rarity`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/mythic.json), blob Git SHA-1 `30c8b6557ea4c52721a8e1f5c262b158c46d3009`. Material `apotheosis:godforged_pearl`, cor `#ED7014`, sort_index 700, som de invader `apotheosis:invader_mythic`. A raridade determina regras de geração e seleção de afixos; não é multiplicador universal de dano. Material associado univocamente ao holder no reload; uso em reforja seleciona perfil, não custo numérico fixo.

## Ativação, condições e targeting

LootRarity.random / randomFromHolders consultam RarityRegistry e GenContext; pesos dependem do tier e Luck. A raridade também pode ser fornecida explicitamente pelo chamador (ReforgingMenu.getRarity lê o material). LootController.createLootItem(ItemStack,LootCategory,LootRarity,GenContext):ItemStack reseta AFFIXES, define RARITY e executa as regras em ordem no stack. Overload sem categoria resolve LootCategory.forItem e retorna sem alteração se NONE. O alvo é ItemStack, contexto de geração não é caster ou owner de spell. Mana, cooldown de cast, alcance, AOE, projétil, dano, cura e efeitos temporizados próprios: N/A. Custos de reforja pertencem à receita/menu, não à raridade; não inferir consumo apenas da seleção.

## Pesos stock

| Tier | Peso | Quality |
|---|---:|---:|
| haven | 0 | 0 |
| frontier | 0 | 0 |
| ascent | 0 | 0 |
| summit | 50 | 5 |
| pinnacle | 250 | 10 |

Peso efetivo max(0,w+Math.round(luck*q)); pools e fallback alteram seleção, inclusive candidatos de peso zero no fallback. Não são chances absolutas. [World Tiers](../WORLD-TIERS-8.8.0.md).

## Regras base — ordem de execução

| Ordem | Regra |
|---:|---|
| 1 | Tenta selecionar um afixo stat |
| 2 | Tenta selecionar um afixo stat |
| 3 | Tenta selecionar um afixo stat |
| 4 | Tenta selecionar um afixo stat |
| 5 | Tenta selecionar um afixo basic_effect |
| 6 | Tenta selecionar um afixo basic_effect |
| 7 | Tenta selecionar um afixo ability |
| 8 | Chance declarada 0.95: Sorteia 1–3 sockets (inclusive), só eleva se maior que a consulta atual; caso contrário: Sorteia 4–4 sockets (inclusive), só eleva se maior que a consulta atual |
| 9 | Chance declarada 0.99: Define bônus de conservação de durabilidade por interpolação 0.45–0.75; caso contrário: Aplica patch: remove durability_bonus e define minecraft:unbreakable |

## Exceção stock: Shears

[LootRarity.getRules](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/LootRarity.java) substitui toda lista base por override quando categoria e raridade correspondem. [JSON shears](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarity_override/apotheosis/shears.json), blob `b711c275b19453b31a45e03383685a63ddc07a12`. Não soma regras base e override.

| Ordem | Regra |
|---:|---|
| 1 | Sorteia 1–2 sockets (inclusive), só eleva se maior que a consulta atual |
| 2 | Tenta selecionar um afixo stat |
| 3 | Tenta selecionar um afixo basic_effect |
| 4 | Tenta selecionar um afixo basic_effect |
| 5 | Chance declarada 0.99: Define bônus de conservação de durabilidade por interpolação 0.45–0.75; caso contrário: Aplica patch: remove durability_bonus e define minecraft:unbreakable |

## Consumidores e efeitos

AffixLootRule.execute(ItemStack,LootRarity,GenContext):void filtra por tipo, canApplyTo, categoria/raridade e compatibilidade bilateral com afixos existentes; pool vazio ou peso total zero registra erro e retorna só daquela regra. Seleção ponderada usa RNG do contexto; upgrade com nextFloat>0 conserva maior nível e clamp ao máximo. Quantidades são tentativas, não número garantido de afixos distintos. Chanced/Select comparam nextFloat<=chance; Select executa exclusivamente um ramo.

SocketLootRule compara sorteio inclusivo à consulta efetiva de SocketHelper.getSockets (GetItemSocketsEvent); setter limita componente a 0–16. Não reduz capacidade nessa execução nem insere gemas. DurabilityLootRule sobrescreve o componente com lerp(nextFloat,min,max); valor representa chance de evitar unidades de desgaste, não aumento de maxDamage. EnchantmentHelperMixin.apoth_processAffixDurability injeta no retorno de processDurabilityChange; para retorno positivo combina bônus de raridade, gemas e afixos por p+(1−p)*q, rola por unidade e retorna amount−blocked; composição negativa inverte sinal e pode aumentar desgaste. Unbreakable é componente nativo distinto: o ramo Mythic remove durability_bonus e aplica Unbreakable(true), enquanto o ramo numérico não remove explicitamente unbreakable preexistente. [ItemStack.isDamageable/damage](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/item/ItemStack.java) no host 1.21.1: presença de UNBREAKABLE exclui o caminho normal de perda de durabilidade; não torna o item invulnerável a toda forma de remoção. Ver [dossiê](../RARITIES-8.8.0.md).

## Persistência, integração e validação

RARITY, AFFIXES, SOCKETS e DURABILITY_BONUS são componentes persistentes e sincronizados; não reexecutar regras em todo tick ou consulta. Não duplicar loot, substituir geração nativa ou presumir hooks. [Dossiê compartilhado](../RARITIES-8.8.0.md) contém classes, métodos, hashes e reprodução. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NO_MUTATION`, hook `NOT_VERIFIED`, QA física `NOT_TESTED`. Certificação restrita ao perfil stock, sua exceção Shears e consumidores; receitas/custos completos de outras mecânicas e datapack/configuração efetivos não inferidos.
