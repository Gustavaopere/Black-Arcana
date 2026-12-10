# Affix Curios Attribute Scythe Proficiency

**Estado:** ✅ contrato técnico estático de fonte delimitado; NO_MUTATION; hook não verificado; QA físico não executado.

## Identidade

Apothic Compats 0.2.4.2; JAR apothic_compats-0.2.4.2.jar; SHA-1 `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; Apothic Attributes 2.10.1 e Apotheosis 8.8.0 declarados. Registro dinâmico apotheosis:affix. Regular e ancient são perfis de dados distintos, não casts separados.

## `apothic_compats:curios/attribute/scythe_proficiency`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/scythe_proficiency.json), blob `55b416ef57cb1acabf9af285ac2f3c2bfa35961e`.
- Atributo `malum:scythe_proficiency`; operação `add_multiplied_base`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| apotheosis:uncommon | 0.1 a 0.2; step 0.01 |
| apotheosis:rare | 0.2 a 0.3; step 0.01 |
| apotheosis:epic | 0.3 a 0.4; step 0.01 |
| apotheosis:mythic | 0.4 a 0.5; step 0.01 |

## `apothic_compats:curios/attribute/ancient/scythe_proficiency`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/ancient/scythe_proficiency.json), blob `8504b1c49a8cd73bd381656af5a79870815396f9`.
- Atributo `malum:scythe_proficiency`; operação `add_multiplied_base`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"},{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.5 a 0.6; step 0.01 |

## Causalidade, targeting, fórmula

[AttributeAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo rejeita NONE e exige categoria/raridade elegíveis. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) → AffixInstance.addModifiers → AttributeAffix.addModifiers → ModifierInst.build: ID da instância, magnitude e operação, grupo de slots da categoria. Retorna se categoria NONE ou atributo nulo. Nível L da stack e raridade persistem em apotheosis:affixes/rarity; geração normal [0,1), estado persistido admite até 2. StepFunction [Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java) blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: passo default .01, N=round((max−min)/step), magnitude=min+int(N×(L+.5/N))×step; constante não depende de L; não clampa L em 1. Passos negativos preservados. Peso efetivo max(0,weight+round(luck×quality)), não chance absoluta.

[Composição de Curios 2.10.1](../✅-apothic-attributes/systems/curios-modifier-composition.md): CurioAttributeModifierEvent HIGH → CuriosCompat.stackAttrModifierCompat procura primeiro CurioEquipmentSlot por identifier; sem mapeamento não adapta. Com grupo correspondente publica StackAttributeModifiersEvent e aplica entradas cujo grupo contém slot. [Evidência addon](EVIDENCE-CURIOS-9.6.1.md): ModLootCategories registra grupos e predicados por tag ou ICurio, prioridade 1000; override/primeiro candidato válido em Apotheosis. Tag/ID não garantem classificação final ou slot disponível. Alvo = portador/equipamento no slot elegível. B=base+ΣADD_VALUE; C=B×(1+ΣADD_MULTIPLIED_BASE); final clamp host(C×Π(1+ADD_MULTIPLIED_TOTAL)). Magnitude não equivale ao valor final.


## Consumidor final e limites

Consumidor final Malum 1.8.2 demonstrado na seção de fechamento abaixo; sem reprodução de implementação.

## Custos, estado, integração e validação

Não é cast/ação independente; sem mana, cooldown, duração, charges ou custo próprio. Loot/reforja e estado do item pertencem a Apotheosis; equip/slot a Curios. Curios 9.6.1 declarado exige NeoForge [21.1.265,) na fonte; loader declarado 21.1.250. Comportamento condicionado ao carregamento compatível. Ancient exige ancientreforging (ausente da modlist consultada); não assumir variante ativa. Fonte pinada, hashes dos blobs e consumidores reutilizados; sem paridade binária, QA física ou config instalada. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Reproduzir git show da revisão e caminhos indicados. Não reexecutar efeito nativo.

## Fechamento do contrato de fonte — Malum 1.8.2

MalumAttributes.SCYTHE_PROFICIENCY base1, faixa0..2048, syncable. RuntimeEvents.onHurt(LivingDamageEvent.Pre) → MalumAttributeEventHandler.processAttributes após os consumidores internos Soul Ward/Oaken Might/Stone Ward: newDamage>0, causing entity LivingEntity, source em malum:is_scythe, instância presente → multiplica dano nessa etapa pelo valor efetivo do atributo do atacante (float). DirectEntity não precisa ser atacante; tag stock de oito IDs (não voodoo) e atribuição de projétil/foice em [evidência](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md). Portador de Curio elegível é o atacante quando causar fonte correspondente. Com base1 sem outras fontes, m=.2 → multiplicador 1.2 nessa etapa, não dano final. Curios/AA bridge e categoria/grupo descritos acima, dependem de carregamento compatível; Ancient condicionado. Sem custo próprio; não é efeito adicional independente. A divergência de licença é respeitada mediante documentação factual do comportamento, sem reprodução de implementação.

Proveniência: Malum 03b743a37f3eeb0cc7f4364f0730e1f135f78408; [registro, dispatch, parâmetros, blobs e reprodução](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md). Addon 0.2.4.2, CF 8483936, JAR apothic_compats-0.2.4.2.jar; NeoForge 21.1.250, Java21. Ancient Reforging ausente na modlist declarada; variante condicionada. SHA-256/paridade binária, ordem efetiva, config, launch e QA não comprovados. STATIC_TECHNICAL_CATALOG_ONLY / PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
