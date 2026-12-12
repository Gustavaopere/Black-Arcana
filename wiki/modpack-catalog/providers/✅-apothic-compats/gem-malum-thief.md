# Gem Thief

**✅ Contrato técnico estático certificado — Nível 2**

## Identidade
Apothic Compats 0.2.4.2, mod ID apothic_compats; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR apothic_compats-0.2.4.2.jar, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75 (modlist #033, [release 8483936](https://www.curseforge.com/minecraft/mc-mods/apothic-compats/files/8483936); [índice de distribuição](https://modpacks.ch/mods/minecraft/1188699/apothic-compats/versions/8483936)). Source oficial ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4, metadata de versão coincidente. SHA-256 não verificado; sem equivalência binária. Apotheosis 8.8.0 declarado, baseline de build 8.6.0.

ID apothic_compats:malum/thief, tipo apotheosis:gem; condição malum, constraint Overworld, peso 100 qualidade .1 por tier ascent, summit, pinnacle.

## Parâmetros e targeting
Ordem cracked, chipped, flawed, normal, flawless, perfect salvo mapa explícito. D duração ticks, A amplifier zero-based, CD ticks; 20t/s nominal. Malum weapon LIFE_STEAL ADD_MULTIPLIED_BASE .05,.10,.15,.20,.25,.30. Helmet CHARGE_CAPACITY ADD_VALUE 1,2,3,4,5,6. Light weapon ECHOING_ARCANA ATTACK_SELF D40,60,80,100,120,140; A0,0,1,1,2,2; CD0. Core armor multi_attribute: SOUL_WARD_RECOVERY_RATE ADD_MULTIPLIED_BASE normal .4, flawless .5, perfect .6; SOUL_WARD_CAPACITY ADD_VALUE normal -3, flawless -6, perfect -9. Pureza ausente não implica zero.

## Consumidores, custos, estado
[AttributeBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/AttributeBonus.java) addModifiers(GemInstance,StackAttributeModifiersEvent) emite modificador por pureza e slot group; createModifier(GemView) usa operação e valor. [MobEffectBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) doPostAttack aplica a user (ATTACK_SELF) ou alvo LivingEntity (ATTACK_TARGET); applyEffect consulta AbilityCooldowns no alvo, CD default 0, stack_on_reapply default false, solicita addEffect e inicia CD se não zero sem checar retorno. Não presumir aceitação ou efeito final. Sockets/pureza pertencem a Apotheosis; sem cast/mana próprios.

## Evidências
[src/generated/resources/data/apothic_compats/gems/malum/thief.json](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gems/malum/thief.json) (blob `09ca34c0ac400b4decf913752c89539bcca36be3`). AttributeBonus blob 14df58d281e2f4d76f4a9fe58f34f4529ee00289; MobEffectBonus blob 049374557af13d6038419bea75290370a48919c1. Seleção, sockets e consumidores delimitados abaixo e nas evidências vinculadas.

## Interoperabilidade e validação
STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Preservar authority, autoria, efeito e custos nativos. Ponto observável, não hook homologado. Fonte stock pinada, não execução física nem configuração implantada. Reprodução: git show dos caminhos no commit indicado; blob Git obtido da árvore recursiva. [Proveniência](EVIDENCE-AND-PROVENANCE.md).

## Complemento Curios — extra gem bonus

ID do recurso `apothic_compats:curios/malum/thief`; [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/malum/thief.json), blob `06b85652aad215aa370947badfd2413624d20758`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- `{"type":"apotheosis:attribute","attribute":"malum:malignant_conversion","gem_class":{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]},"operation":"add_value","values":{"cracked":0.15,"chipped":0.2,"flawed":0.25,"normal":0.3,"flawless":0.35,"perfect":0.5}}`

[Prova de seleção e consumidores](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): extensão da mesma gema, não nova gema. GemRegistry.onReload e Gem.appendExtraBonus rejeitam conflito de categoria; seleção por categoria e pureza suportada. Não confundir custos do socket com cast nem assumir coexistência com outro bônus da mesma categoria. Curios/NeoForge condicionado ao carregamento; consumidor estático delimitado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento causal — 10/12/2026

[Echoing Arcana](EVIDENCE-MALUM-GEM-STATE-1.8.2.md): ressonância +0.05×(A+1) ADD_MULTIPLIED_TOTAL e, quando Iron's LOADED, cooldown_reduction +0.02×(A+1) ADD_MULTIPLIED_BASE; consumidores e fórmula de Iron's delimitados na [evidência de ressonância](EVIDENCE-MALUM-RESONANCE-1.8.2.md). LIFE_STEAL base0 não cria bônus absoluto isoladamente com ADD_MULTIPLIED_BASE; dano físico/direct LivingEntity, solicita cura com teto HP pré-dano ([evidência](EVIDENCE-MALUM-GEM-CONSUMERS-1.8.2.md)). Capacidade/recuperação Ward e Malignant Conversion têm cadeia provada ([evidência](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md)); valores negativos de capacidade sujeitos ao clamp, recovery rate muda intervalo floor(config/rate), não saldo por tick. MultiAttrBonus mapas têm mesmas chaves normal/flawless/perfect; ausência de outras purezas não é zero. CHARGE_CAPACITY usa segmentos em [Staff](EVIDENCE-MALUM-STAFF-1.8.2.md). NO_MUTATION.

## Fechamento N2 — 10/12/2026

Cinco perfis de categoria disjuntos, 14 Curios; condição de geração Overworld não implica restrição de uso. MultiAttrBonus seleciona somente normal/flawless/perfect, pois ambos mapas possuem essas chaves. LIFE_STEAL multiplicativo base não cria lifesteal a partir de zero sem outros aditivos; [consumidor físico direto](EVIDENCE-MALUM-GEM-CONSUMERS-1.8.2.md). Capacidades de carga nativas em [Staff](EVIDENCE-MALUM-STAFF-1.8.2.md). Ward recovery rate altera o intervalo de recuperação floor(config/rate) e capacidade negativa é limitada por faixa; não reduzir custo da habilidade. Malignant Conversion extra usa a cadeia de [conversão](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md). Echoing Arcana após ataque, R +.05×(A+1) multiplicação total, Iron's +.02×(A+1) multiplicação base se LOADED; [consumidores e fórmulas](EVIDENCE-MALUM-RESONANCE-1.8.2.md), cooldown Iron's efetivo trunc(base×(2−S(x))×itemModifier), S(x)=x até 1.5, depois 2−.25/(x−1). Não resetar cooldown ativo ou tratar como redução universal de ticks. Sockets, ataque, custos e estado nativos preservados. Curios/NeoForge condicionado, source pinado e release SHA-1 sem paridade binária, sem teste físico.
