# Affix Dart Shooter Enchantment Prosperous

**Estado:** ⚠️ perfil de fonte condicionado a dependência opcional ausente da modlist; não certificado neste escopo.

## Identidade

Apothic Compats 0.2.4.2; JAR apothic_compats-0.2.4.2.jar; SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; CF 8483936; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4, host Apotheosis 8.8.0, AA 2.10.1 e Placebo 9.9.2. Registry apotheosis:affix. Perfis regular/ancient distintos, não casts separados.

## `apothic_compats:dart_shooter/enchantment/prosperous`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/dart_shooter/enchantment/prosperous.json), blob `ba03b6df8dc350645c992e819d8ddfd0b05d3c30`.
- Codec `apotheosis:enchantment`; encantamento `minecraft:looting`; modo `single (default)`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"aether"}]`; definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`; categorias `["apothic_compats:dart_shooter"]`.

| Raridade | Magnitude |
|---|---|
| apotheosis:epic | 6 a 8; step 0.25 |
| apotheosis:mythic | 8 a 10; step 0.25 |

## `apothic_compats:dart_shooter/enchantment/ancient/prosperous`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/dart_shooter/enchantment/ancient/prosperous.json), blob `bb187d5761c2a1d8579b58c22391eea081a6e98b`.
- Codec `apotheosis:enchantment`; encantamento `minecraft:looting`; modo `single (default)`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"aether"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`; categorias `["apothic_compats:dart_shooter"]`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 10 a 14; step 0.25 |

## Causalidade, targeting e fórmulas

[ModLootCategories](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/loot/ModLootCategories.java), blob 8b0f3e5206997465c2c25341ff8aad9eb3e6573b: registra dart_shooter somente se ModList.isLoaded("aether"), predicado ItemStack.item instanceof DartShooterItem, MAINHAND, prioridade 1000. Categoria final sujeita a override/primeiro candidato válido. Pipeline de encantamento e alvo descritos no consumidor abaixo. Nível L e raridade na stack em apotheosis:affixes/rarity, geração normal [0,1), persistido [0,2]. StepFunction Placebo 9.9.2 [fonte](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: passo default .01; N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, getInt trunca; não clampa em 1. Peso efetivo max(0,w+round(luck×quality)), não chance absoluta.

## Consumidor final e limites

[EnchantmentAffix.getEnchantmentLevels](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/EnchantmentAffix.java) modo SINGLE default adiciona getInt(L) ao nível atual inclusive zero; upgrade conserva maior e host limita 255. AdventureEvents.enchLevels HIGH usa ThreadLocal contra reentrância, gems antes de affixes; evento de consulta gameplay, não grava encantamento permanente. [Prosperous 8.8.0](../✅-apotheosis/affixes/ranged/enchantment/prosperous.md): EnchantmentHelper.getEquipmentLevel seleciona máximo entre slots elegíveis de Looting; EnchantedCountIncreaseLootFunction exige attacking_entity LivingEntity, i nível, soma round(i×count.nextFloat(ctx)), limite quando >0. Não é snapshot do dardo nem aumento de todos drops; ataque e loot do host. Não demonstrada atribuição de atacante/consulta específica de Aether.

## Custos, estado, integração e validação

Passivo da stack, alvo portador/consulta de uso/ataque conforme consumidor; não há cast, mana, charges ou CD próprios. Munição, uso, dano, loot e persistência pertencem aos hosts. Modlist pinada blob 5886f09c5e89dc556f402de26edd017e20c705be não declara Aether nem Ancient Reforging; perfis não presumidos ativos. Sem versão física de Aether para validar sua implementação específica, sem SHA-256/paridade binária ou QA. Reproduzir git show da revisão e caminhos indicados; NO_MUTATION / NOT_VERIFIED / NOT_TESTED, fail-closed.
