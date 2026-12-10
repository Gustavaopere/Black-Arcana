# Affix Armor Attribute Malevolent

**Estado:** ✅ contrato técnico estático de fonte delimitado; NO_MUTATION; hook não verificado; QA físico não executado.

## Identidade

Apothic Compats 0.2.4.2 / Minecraft 1.21.1 / NeoForge. Fonte `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; SHA-1 da release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`. Regular e ancient são IDs distintos de dados, agrupados nesta ficha sem pressupor equivalência ou ativação.

## `apothic_compats:armor/attribute/malevolent`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/malevolent.json), blob `bbefd4d2067b3f9cb608ba77dbd73fd32a93a7db`.
- Codec `apotheosis:attribute`; atributo `malum:malignant_conversion`; operação `add_multiplied_base`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:uncommon | 0.05–0.15; step 0.01 |
| apotheosis:rare | 0.15–0.25; step 0.01 |
| apotheosis:epic | 0.25–0.35; step 0.01 |
| apotheosis:mythic | 0.35–0.45; step 0.01 |

## `apothic_compats:armor/attribute/ancient/malevolent`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/ancient/malevolent.json), blob `1cba46b82c761ed58a020e07a63da515fe8687ca`.
- Codec `apotheosis:attribute`; atributo `malum:malignant_conversion`; operação `add_multiplied_base`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.45–0.55; step 0.01 |

## Comportamento, targeting e limites

[AttributeAffix.java, Apotheosis 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob `c5740cb1f25040d9b941cc4a6a47d10318997dba`: canApplyTo exclui NONE, requer categoria elegível (ou conjunto vazio) e raridade presente. addModifiers retorna se categoria NONE ou atributo nulo; caso contrário emite modificador identificado pela instância, operação e valor em L para slots da categoria, via StackAttributeModifiersEvent. ADD_VALUE soma, ADD_MULTIPLIED_BASE incide sobre a base e ADD_MULTIPLIED_TOTAL sobre o total. StepFunction não constante: N=round((max−min)/step), magnitude=min+int(N×(L+0.5/N))×step; passo default 0,01. L é nível interno, não XP nem chance. Resultado final depende do atributo, clamps e consumidor downstream; não presumir equivalência a dano, resistência ou mana efetivos.

## Custos, estado e validação

Não é cast; sem mana, cooldown ou recurso consumível próprio. Equipamento e regras de raridade pertencem ao host; não há runtime, adapter ou hook implementado. A cadeia de consumo está delimitada na seção a seguir. Ancient e mods opcionais são condicionais; carregamento e identidade binária não verificados.

## Fechamento do contrato de fonte — Malum 1.8.2

O atributo malum:malignant_conversion registrado por Malum 1.8.2 tem base 0, faixa [0,1] e syncable. A operação ADD_MULTIPLIED_BASE isolada sobre base zero não fornece conversão: com bônus ADD_VALUE anterior B, o afixo multiplica B na fase de base, antes dos multiplicadores totais/clamp. Portanto a faixa do JSON não representa percentual absoluto de conversão. RuntimeEvents.onLivingTick → MalignantConversionHandler.entityTick(EntityTickEvent.Pre) → runConversionLogic(LivingEntity) → tryConvertAttribute; no servidor, player não espectador a cada tick, outros LivingEntity a cada 40 ticks. Se atributo presente e attachment existente ou conversão positiva, mudança de valor força conversões; para fonte sem toll anterior X (menos base quando ignore_base_value), strength C e razão r, bônus de destino ADD_VALUE = X×C×r se positivo; toll da fonte ADD_MULTIPLIED_TOTAL = −C×consumptionRatio. Cache e modificadores transitórios, ids por fonte. Oito regras stock, ratios/defaults, reload, aegis, consequência de dano e risco de colisão/estado descritos na [evidência](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md). A fonte e o destino precisam estar registrados e presentes na entidade; ausência não gera conversão. Não inferir blindagem ou dano final. Sem custo próprio de cast; estado do host e Malum, não perk. Não alterar atributos/conversão por fora do pipeline.

Proveniência: Malum 03b743a37f3eeb0cc7f4364f0730e1f135f78408; [registro, dispatch, parâmetros, blobs e reprodução](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md). Addon 0.2.4.2, CF 8483936, JAR apothic_compats-0.2.4.2.jar; NeoForge 21.1.250, Java21. Ancient Reforging ausente na modlist declarada; variante condicionada. SHA-256/paridade binária, ordem efetiva, config, launch e QA não comprovados. STATIC_TECHNICAL_CATALOG_ONLY / PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
