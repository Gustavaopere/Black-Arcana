# Gem Etheric

**✅ Contrato técnico estático certificado — Nível 2**

## Identidade
Apothic Compats 0.2.4.2, mod ID apothic_compats; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR apothic_compats-0.2.4.2.jar, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75 (modlist #033, [release 8483936](https://www.curseforge.com/minecraft/mc-mods/apothic-compats/files/8483936); [índice de distribuição](https://modpacks.ch/mods/minecraft/1188699/apothic-compats/versions/8483936)). Source oficial ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4, metadata de versão coincidente. SHA-256 não verificado; sem equivalência binária. Apotheosis 8.8.0 declarado, baseline de build 8.6.0.

ID apothic_compats:malum/etheric, tipo apotheosis:gem; condição malum, constraint Overworld, peso 100 qualidade .1 por tier ascent, summit, pinnacle.

## Parâmetros e targeting
Ordem cracked, chipped, flawed, normal, flawless, perfect salvo mapa explícito. D duração ticks, A amplifier zero-based, CD ticks; 20t/s nominal. Malum weapon (scythe/staff) FIRE_DAMAGE ADD_VALUE 1,2,3,4,5,6. Core armor (chestplate,leggings) ARCANE_RESONANCE ADD_MULTIPLIED_BASE .15,.25,.35,.45,.55,.65. Light weapon FIERY_EMBRACE ATTACK_SELF D40,60,80,100,120,140; A0,0,1,1,2,2; CD0. Pureza ausente não implica zero.

## Consumidores, custos, estado
[AttributeBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/AttributeBonus.java) addModifiers(GemInstance,StackAttributeModifiersEvent) emite modificador por pureza e slot group; createModifier(GemView) usa operação e valor. [MobEffectBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) doPostAttack aplica a user (ATTACK_SELF) ou alvo LivingEntity (ATTACK_TARGET); applyEffect consulta AbilityCooldowns no alvo, CD default 0, stack_on_reapply default false, solicita addEffect e inicia CD se não zero sem checar retorno. Não presumir aceitação ou efeito final. Sockets/pureza pertencem a Apotheosis; sem cast/mana próprios.

## Evidências
[src/generated/resources/data/apothic_compats/gems/malum/etheric.json](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gems/malum/etheric.json) (blob `da78b841ea3ca6af23d50f98ad0ea01c929edc25`). AttributeBonus blob 14df58d281e2f4d76f4a9fe58f34f4529ee00289; MobEffectBonus blob 049374557af13d6038419bea75290370a48919c1. Seleção, sockets e consumidores delimitados abaixo e nas evidências vinculadas.

## Interoperabilidade e validação
STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Preservar authority, autoria, efeito e custos nativos. Ponto observável, não hook homologado. Fonte stock pinada, não execução física nem configuração implantada. Reprodução: git show dos caminhos no commit indicado; blob Git obtido da árvore recursiva. [Proveniência](EVIDENCE-AND-PROVENANCE.md).

## Complemento Curios — extra gem bonus

ID do recurso `apothic_compats:curios/malum/etheric`; [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/malum/etheric.json), blob `ae72f50e8de3f551341f8a8570d59b1bed661c04`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- `{"type":"apotheosis:attribute","attribute":"malum:soul_ward_capacity","gem_class":{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]},"operation":"add_value","values":{"flawed":3,"normal":6,"flawless":9,"perfect":12}}`

[Prova de seleção e consumidores](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): extensão da mesma gema, não nova gema. GemRegistry.onReload e Gem.appendExtraBonus rejeitam conflito de categoria; seleção por categoria e pureza suportada. Não confundir custos do socket com cast nem assumir coexistência com outro bônus da mesma categoria. Curios/NeoForge condicionado ao carregamento; consumidor estático delimitado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento causal — 10/12/2026

[Fiery Embrace e ressonância](EVIDENCE-MALUM-GEM-STATE-1.8.2.md): tick quando duração%10=0, extingue fogo e solicita cura A+1 quando ferido, não resistência contínua. ARCANE_RESONANCE base1, faixa0..2048, lida no triggerSpiritCollection e encaminhada a responders; consumidores nativos delimitados na [evidência de ressonância](EVIDENCE-MALUM-RESONANCE-1.8.2.md). SOUL_WARD_CAPACITY ADD_VALUE no Curios usa saldo e cap no tick, não absorção direta de HP ([evidência](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md)). NO_MUTATION.

## Fechamento N2 — 10/12/2026

Quatro categorias mutuamente distintas: scythe/staff, chestplate/leggings, melee_weapon/trident e 14 Curios; mapa de pureza do extra inicia flawed. Overworld é gate de geração, não afirmar restrição de uso. FIRE_DAMAGE ADD_VALUE: [consumidor AA](../✅-apothic-attributes/attributes/fire-damage.md), ataque físico direto, AuxDmgTracker e dano auxiliar de fogo condicionado pelo pipeline, não dano mágico universal. Ressonância base1, ADD_MULTIPLIED_BASE do core armor, fator isolado 1.15..1.65 antes dos demais modificadores; [consumidores e fórmulas](EVIDENCE-MALUM-RESONANCE-1.8.2.md), incluindo XP, cura, duração/amplificador de efeitos, Ward/mana e alcance de Geas. Fiery Embrace usa o próprio atacante como receptor após dispatch de post attack; extingue e cura em ticks divisíveis por10, não imunidade. Soul Ward capacity extra 3/6/9/12: [saldo/cap/recovery](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md). Sem MultiAttrBonus nesta gema. Sem custo, cast ou cooldown adicional próprio além dos gates do host e do ataque; N/A para mutador autorizado. Não pressupor carga física Curios 9.6.1/NeoForge 21.1.250. Certificação restrita ao source pinado e release SHA-1, sem teste físico.
