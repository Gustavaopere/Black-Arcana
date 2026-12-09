# Gem Ars Mana

**⚠️ Parcial/condicionado**

## Identidade
Apothic Compats 0.2.4.2, mod ID apothic_compats; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR apothic_compats-0.2.4.2.jar, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75 (modlist #033, [release 8483936](https://www.curseforge.com/minecraft/mc-mods/apothic-compats/files/8483936); [índice de distribuição](https://modpacks.ch/mods/minecraft/1188699/apothic-compats/versions/8483936)). Source oficial ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4, metadata de versão coincidente. SHA-256 não verificado; sem equivalência binária. Apotheosis 8.8.0 declarado, baseline de build 8.6.0.

ID apothic_compats:ars_nouveau/mana, tipo apotheosis:gem; condição ars_nouveau, constraint Overworld, peso 100 qualidade .1 por tier frontier, ascent, summit, pinnacle; unique=true.

## Parâmetros e targeting
Ordem cracked, chipped, flawed, normal, flawless, perfect salvo mapa explícito. D duração ticks, A amplifier zero-based, CD ticks; 20t/s nominal. Helmet: MAX_MANA ADD_VALUE 10,25,50,75,100,200. Chestplate: MANA_REGEN_BONUS ADD_MULTIPLIED_TOTAL .15,.25,.30,.45,.75,1.25. Lower armor (leggings, boots): SPELL_DAMAGE_BONUS mesma operação e valores. Shield WARDING ADD_MULTIPLIED_TOTAL flawed .05, normal .10, flawless .15, perfect .20. Light weapon (melee_weapon,trident) freezing ATTACK_TARGET flawless D240/A0/CD600, perfect D400/A1/CD300. Pureza ausente não implica zero.

## Consumidores, custos, estado
[AttributeBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/AttributeBonus.java) addModifiers(GemInstance,StackAttributeModifiersEvent) emite modificador por pureza e slot group; createModifier(GemView) usa operação e valor. [MobEffectBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) doPostAttack aplica a user (ATTACK_SELF) ou alvo LivingEntity (ATTACK_TARGET); applyEffect consulta AbilityCooldowns no alvo, CD default 0, stack_on_reapply default false, solicita addEffect e inicia CD se não zero sem checar retorno. Não presumir aceitação ou efeito final. Sockets/pureza pertencem a Apotheosis; sem cast/mana próprios.

## Evidências e pendência
[src/generated/resources/data/apothic_compats/gems/ars_nouveau/mana.json](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gems/ars_nouveau/mana.json) (blob `a373bdf84664b93c2fb2b9b9cbf3e916b9897ee7`). AttributeBonus blob 14df58d281e2f4d76f4a9fe58f34f4529ee00289; MobEffectBonus blob 049374557af13d6038419bea75290370a48919c1. Pendente: consumidor final Ars/Malum, MultiAttrBonus quando aplicável, seleção de bonus e estado de sockets.

## Interoperabilidade e validação
STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Preservar authority, autoria, efeito e custos nativos. Ponto observável, não hook homologado. Fonte stock pinada, não execução física nem configuração implantada. Reprodução: git show dos caminhos no commit indicado; blob Git obtido da árvore recursiva. [Proveniência](EVIDENCE-AND-PROVENANCE.md).

## Complemento Curios — extra gem bonus

ID do recurso `apothic_compats:curios/ars_nouveau/mana`; [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/ars_nouveau/mana.json), blob `5130d8b3eac42e053ccb7ffa77c1ec890f46d667`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`.

- `{"type":"apotheosis:attribute","attribute":"ars_nouveau:ars_nouveau.perk.max_mana","gem_class":{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]},"operation":"add_value","values":{"cracked":10,"chipped":20,"flawed":30,"normal":40,"flawless":50,"perfect":75}}`

[Prova de seleção e consumidores](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): extensão da mesma gema, não nova gema. GemRegistry.onReload e Gem.appendExtraBonus rejeitam conflito de categoria; seleção por categoria e pureza suportada. Não confundir custos do socket com cast nem assumir coexistência com outro bônus da mesma categoria. Curios/NeoForge e consumidor final ainda condicionados. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
