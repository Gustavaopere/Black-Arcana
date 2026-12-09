# Affix Curios Attribute Spell Damaged

**✅ Contrato técnico estático delimitado — source pinado e SHA-1 da release; condicionado a Curios/config.**

## Identidade

Apothic Compats 0.2.4.2; JAR apothic_compats-0.2.4.2.jar; SHA-1 `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; Apothic Attributes 2.10.1 e Apotheosis 8.8.0 declarados. Registro dinâmico apotheosis:affix. Regular e ancient são perfis de dados distintos, não casts separados.

## `apothic_compats:curios/attribute/spell_damaged`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/spell_damaged.json), blob `034b02bbb9db34f3c5a45491e0eb6cacc47051b4`.
- Atributo `ars_nouveau:ars_nouveau.perk.spell_damage`; operação `add_multiplied_total`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.05 a 0.1; step 0.01 |
| apotheosis:uncommon | 0.125 a 0.175; step 0.01 |
| apotheosis:rare | 0.2 a 0.25; step 0.01 |
| apotheosis:epic | 0.275 a 0.325; step 0.01 |
| apotheosis:mythic | 0.35 a 0.4; step 0.01 |

## `apothic_compats:curios/attribute/ancient/spell_damaged`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/ancient/spell_damaged.json), blob `b56072736dd72fa1b10611f5f9bd531281a405a7`.
- Atributo `ars_nouveau:ars_nouveau.perk.spell_damage`; operação `add_multiplied_total`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"},{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.425 a 0.475; step 0.01 |

## Causalidade, targeting, fórmula

[AttributeAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo rejeita NONE e exige categoria/raridade elegíveis. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) → AffixInstance.addModifiers → AttributeAffix.addModifiers → ModifierInst.build: ID da instância, magnitude e operação, grupo de slots da categoria. Retorna se categoria NONE ou atributo nulo. Nível L da stack e raridade persistem em apotheosis:affixes/rarity; geração normal [0,1), estado persistido admite até 2. StepFunction [Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java) blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: passo default .01, N=round((max−min)/step), magnitude=min+int(N×(L+.5/N))×step; constante não depende de L; não clampa L em 1. Passos negativos preservados. Peso efetivo max(0,weight+round(luck×quality)), não chance absoluta.

[Composição de Curios 2.10.1](../✅-apothic-attributes/systems/curios-modifier-composition.md): CurioAttributeModifierEvent HIGH → CuriosCompat.stackAttrModifierCompat procura primeiro CurioEquipmentSlot por identifier; sem mapeamento não adapta. Com grupo correspondente publica StackAttributeModifiersEvent e aplica entradas cujo grupo contém slot. [Evidência addon](EVIDENCE-CURIOS-9.6.1.md): ModLootCategories registra grupos e predicados por tag ou ICurio, prioridade 1000; override/primeiro candidato válido em Apotheosis. Tag/ID não garantem classificação final ou slot disponível. Alvo = portador/equipamento no slot elegível. B=base+ΣADD_VALUE; C=B×(1+ΣADD_MULTIPLIED_BASE); final clamp host(C×Π(1+ADD_MULTIPLIED_TOTAL)). Magnitude não equivale ao valor final.


## Consumidor final e limites

Ars Nouveau 5.14.0, commit a4070672b58183e0a59dd86f3e20ad45dda07d24, gradle.properties blob 92293e8df5249f4b9d3ca5748f2659da028e7ebc. [PerkAttributes](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/api/perk/PerkAttributes.java), blob 2d2d240e3f026c705fee2b8f5b5e17b87e38a51c: SPELL_DAMAGE_BONUS base 0, [0,10000], sync, adicionado ao PLAYER. [IDamageEffect.attemptDamage(Level,LivingEntity,SpellStats,SpellContext,SpellResolver,Entity,DamageSource,float)](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/api/spell/IDamageEffect.java), blob 121e4939daea3b730f838ce46acae1e566df018a: canDamage rejeita living morto ou aliado; no servidor total=float(baseDamage+stats.getDamageModifier()+atributo efetivo do shooter se presente, senão 0); Randomize soma contagem do augment×roll inteiro [-1,1]; se SpellDamageSource atualiza luckLevel pela contagem Fortune; SpellDamageEvent.Pre pode substituir source/damage ou cancelar; retorna falso se total≤0/cancelado/hurt falso; sucesso atualiza lastHurtMob e publica Post. [BubbleEntity.entityHurt(LivingDamageEvent.Pre)](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/entity/BubbleEntity.java), blob 52abce4508ffad674144ed721681469e2d1d7d38: vítima montada em bubble, age>1, !hasPopped, primeiro passageiro != owner; soma bubble.damage e atributo efetivo do owner living se presente ao newDamage, depois pop. ADD_MULTIPLIED_TOTAL multiplica o valor composto do bônus aditivo de spell damage, não todo dano mágico; base 0 sem outras contribuições continua 0. Não presume todos os efeitos, custo, cooldown ou resultado de hurt.

## Custos, estado, integração e validação

Não é cast/ação independente; sem mana, cooldown, duração, charges ou custo próprio. Loot/reforja e estado do item pertencem a Apotheosis; equip/slot a Curios. Curios 9.6.1 declarado exige NeoForge [21.1.265,) na fonte; loader declarado 21.1.250. Comportamento condicionado ao carregamento compatível. Ancient exige ancientreforging (ausente da modlist consultada); não assumir variante ativa. Fonte pinada, hashes dos blobs e consumidores reutilizados; sem paridade binária, QA física ou config instalada. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Reproduzir git show da revisão e caminhos indicados. Não reexecutar efeito nativo.
