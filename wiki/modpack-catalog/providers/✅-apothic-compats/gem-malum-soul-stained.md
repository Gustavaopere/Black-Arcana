# Gem Soul Stained

**✅ Contrato técnico estático certificado — aplicação condicionada**

## Identidade
Apothic Compats 0.2.4.2, mod ID apothic_compats; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR apothic_compats-0.2.4.2.jar, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75 (modlist #033, [release 8483936](https://www.curseforge.com/minecraft/mc-mods/apothic-compats/files/8483936); [índice de distribuição](https://modpacks.ch/mods/minecraft/1188699/apothic-compats/versions/8483936)). Source oficial ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4, metadata de versão coincidente. SHA-256 não verificado; sem equivalência binária. Apotheosis 8.8.0 declarado, baseline de build 8.6.0.

ID apothic_compats:malum/soul_stained, tipo apotheosis:gem; condição malum, constraint Overworld, peso 100 qualidade .1 por tier ascent, summit, pinnacle.

## Parâmetros e targeting
Ordem cracked, chipped, flawed, normal, flawless, perfect salvo mapa explícito. D duração ticks, A amplifier zero-based, CD ticks; 20t/s nominal. Malum weapon ASCENSION ATTACK_SELF D40,60,80,100,120,140; A0,0,1,1,2,2; CD0. Core armor SCYTHE_PROFICIENCY ADD_MULTIPLIED_BASE .15,.25,.35,.45,.55,.65. Light weapon SPIRIT_SPOILS ADD_VALUE 1,2,3,4,5,6. Helmet GEAS_LIMIT ADD_VALUE flawed1, normal2, flawless3, perfect4. Pureza ausente não implica zero.

## Consumidores, custos, estado
[AttributeBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/AttributeBonus.java) addModifiers(GemInstance,StackAttributeModifiersEvent) emite modificador por pureza e slot group; createModifier(GemView) usa operação e valor. [MobEffectBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) doPostAttack aplica a user (ATTACK_SELF) ou alvo LivingEntity (ATTACK_TARGET); applyEffect consulta AbilityCooldowns no alvo, CD default 0, stack_on_reapply default false, solicita addEffect e inicia CD se não zero sem checar retorno. Não presumir aceitação ou efeito final. Sockets/pureza pertencem a Apotheosis; sem cast/mana próprios.

## Evidências e pendência
[src/generated/resources/data/apothic_compats/gems/malum/soul_stained.json](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gems/malum/soul_stained.json) (blob `b4dec21f7c9d03dbc97ac92ae2dda2116e5f0211`). AttributeBonus blob 14df58d281e2f4d76f4a9fe58f34f4529ee00289; MobEffectBonus blob 049374557af13d6038419bea75290370a48919c1. Consumidores finais comprovados abaixo; MultiAttrBonus N/A (não utilizado por esta gema).

## Interoperabilidade e validação
STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Preservar authority, autoria, efeito e custos nativos. Ponto observável, não hook homologado. Fonte stock pinada, não execução física nem configuração implantada. Reprodução: git show dos caminhos no commit indicado; blob Git obtido da árvore recursiva. [Proveniência](EVIDENCE-AND-PROVENANCE.md).

## Complemento Curios — extra gem bonus

ID do recurso `apothic_compats:curios/malum/soul_stained`; [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/malum/soul_stained.json), blob `f748d2e32590d2a66de1c74325107ebce15c2073`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- `{"type":"apotheosis:attribute","attribute":"malum:charge_capacity","gem_class":{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]},"operation":"add_value","values":{"cracked":1,"chipped":2,"flawed":3,"normal":4,"flawless":5,"perfect":6}}`

[Prova de seleção e consumidores](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): extensão da mesma gema, não nova gema. GemRegistry.onReload e Gem.appendExtraBonus rejeitam conflito de categoria; seleção por categoria e pureza suportada. Não confundir custos do socket com cast nem assumir coexistência com outro bônus da mesma categoria. Curios/NeoForge condicionado ao carregamento compatível; consumidor final comprovado abaixo. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento causal N2 — Soul Stained

[Ascension e Geas](EVIDENCE-MALUM-GEM-STATE-1.8.2.md): ATTACK_SELF usa atacante LivingEntity no dispatcher PostAttack do host, não qualquer disparo; duração por pureza, A=0/1/2 e CD0, sem garantia de aceitação de addEffect. Ascension aplica fator de gravidade isolado aproximado .9/.8/.7, e LivingFallEvent divide distância por 6/7/8 e remove o efeito. Não altera diretamente dano final. Armadura core: proficiência base1, faixa 0..2048; multiplica newDamage na fase Pre apenas para causing LivingEntity e tag malum:is_scythe; não multiplica todo dano mágico ([evidência](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md)). Light weapon: Spirit Spoils base0, faixa0..2048, floor do atributo do autor e evento/responders, distribui bônus unitário aleatoriamente em drops elegíveis ([evidência](EVIDENCE-MALUM-GEM-CONSUMERS-1.8.2.md)). Helmet: GEAS_LIMIT base2 clamp0..8, ceil, limita novas inserções via tryAddGeasEffect; não concede pactos, não remove automaticamente existentes. Curios: CHARGE_CAPACITY base0 faixa0..2048, B=3×floor(CAPACITY), disponibilidade B−dívida, cada disparo padrão exige 3 segmentos; não recarrega nem altera diretamente duração do cast ([evidência](EVIDENCE-MALUM-STAFF-1.8.2.md)). Atributos compõem com equipamento nativo e outros modificadores. Os 5 perfis têm categorias disjuntas nos dois JSONs confrontados por blob; seleção/pureza/sockets, custos de smithing e estado vinculados ao host em [evidência compartilhada](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Sem QA, equivalência binária ou hook homologado; Curios 9.6.1 versus loader 21.1.250 permanece condicionado.
