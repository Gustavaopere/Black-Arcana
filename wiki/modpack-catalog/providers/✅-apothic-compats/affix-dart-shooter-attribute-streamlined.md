# Affix Dart Shooter Attribute Streamlined

**Estado:** ⚠️ perfil de fonte condicionado a dependência opcional ausente da modlist; não certificado neste escopo.

## Identidade

Apothic Compats 0.2.4.2; JAR apothic_compats-0.2.4.2.jar; SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; CF 8483936; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4, host Apotheosis 8.8.0, AA 2.10.1 e Placebo 9.9.2. Registry apotheosis:affix. Perfis regular/ancient distintos, não casts separados.

## `apothic_compats:dart_shooter/attribute/streamlined`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/dart_shooter/attribute/streamlined.json), blob `66aaca6dd178f51e7a42e745634bb43beec83272`.
- Codec `apotheosis:attribute`; atributo `apothic_attributes:arrow_velocity`; operação `add_multiplied_total`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"aether"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`; categorias `["apothic_compats:dart_shooter"]`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.15 a 0.2; step 0.01 |
| apotheosis:uncommon | 0.15 a 0.2; step 0.01 |
| apotheosis:rare | 0.15 a 0.25; step 0.01 |
| apotheosis:epic | 0.15 a 0.3; step 0.01 |
| apotheosis:mythic | 0.15 a 0.35; step 0.01 |

## `apothic_compats:dart_shooter/attribute/ancient/streamlined`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/dart_shooter/attribute/ancient/streamlined.json), blob `68765836beea6c0fdc6bf8326721c69d76bb5336`.
- Codec `apotheosis:attribute`; atributo `apothic_attributes:arrow_velocity`; operação `add_multiplied_total`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"aether"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`; categorias `["apothic_compats:dart_shooter"]`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.3 a 0.7; step 0.01 |

## Causalidade, targeting e fórmulas

[ModLootCategories](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/loot/ModLootCategories.java), blob 8b0f3e5206997465c2c25341ff8aad9eb3e6573b: registra dart_shooter somente se ModList.isLoaded("aether"), predicado ItemStack.item instanceof DartShooterItem, MAINHAND, prioridade 1000. Categoria final sujeita a override/primeiro candidato válido. [AttributeAffix.addModifiers](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) via AdventureEvents.affixModifiers(StackAttributeModifiersEvent) → AffixInstance.addModifiers → ModifierInst.build; categoria/raridade elegíveis, retorno NONE/atributo nulo, grupo MAINHAND. Valor composto B=base+ΣADD_VALUE; C=B×(1+ΣADD_MULTIPLIED_BASE); final clamp host(C×Π(1+ADD_MULTIPLIED_TOTAL)). Nível L e raridade na stack em apotheosis:affixes/rarity, geração normal [0,1), persistido [0,2]. StepFunction Placebo 9.9.2 [fonte](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: passo default .01; N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, getInt trunca; não clampa em 1. Peso efetivo max(0,w+round(luck×quality)), não chance absoluta.

## Consumidor final e limites

[Arrow Velocity](../✅-apothic-attributes/attributes/arrow-velocity.md), AA 2.10.1: base 1 [0,10], consumidor arrow(EntityJoinLevelEvent) servidor, AbstractArrow e marker apothic_attributes.arrow.done ausente. [Passagem adicional do addon](projectile-velocity.md) proj(EntityJoinLevelEvent) multiplica deltaMovement de qualquer Projectile com owner LivingEntity, marca apothic_compats.proj.done. Dois marcadores distintos; se ambos consumidores aceitam projétil, podem compor; não presumir hierarquia, ordenação física ou alcance linear.

## Custos, estado, integração e validação

Passivo da stack, alvo portador/consulta de uso/ataque conforme consumidor; não há cast, mana, charges ou CD próprios. Munição, uso, dano, loot e persistência pertencem aos hosts. Modlist pinada blob 5886f09c5e89dc556f402de26edd017e20c705be não declara Aether nem Ancient Reforging; perfis não presumidos ativos. Sem versão física de Aether para validar sua implementação específica, sem SHA-256/paridade binária ou QA. Reproduzir git show da revisão e caminhos indicados; NO_MUTATION / NOT_VERIFIED / NOT_TESTED, fail-closed.
