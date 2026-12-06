# Experienced

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/attribute/experienced, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/attribute/experienced.json; SHA-256 atual ce5adaac2e91351442478f425ca609b721252fde442af71e0702d400c35a1627, histórico ce5adaac2e91351442478f425ca609b721252fde442af71e0702d400c35a1627; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:experience_gained", "categories": ["apotheosis:breaker"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_multiplied_total", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.4, "min": 0.25}, "apotheosis:epic": {"max": 0.6, "min": 0.35}, "apotheosis:mythic": {"max": 0.65, "min": 0.55}, "apotheosis:rare": {"max": 0.5, "min": 0.35}, "apotheosis:uncommon": {"max": 0.4, "min": 0.25}}}.

EXPERIENCE_GAINED (PercentageAttribute base 1, faixa [0,1000], sync) ADD_MULTIPLIED_TOTAL, breaker MAINHAND. AttributeEvents.blockBreak(BlockDropsEvent) HIGH exige breaker LivingEntity e grava trunc(XP*atributo); mobXp(LivingExperienceDropEvent) HIGH exige attackingPlayer não nulo, mesma fórmula em double->int. BlockDropsEvent construtor computa getExpDrop e processBlockExperience; setter rejeita negativos. CommonHooks.handleBlockDrops posta evento, se não cancelado insere drops, spawnAfterBreak(...,false) e popExperience somente XP>0. LivingEntity.dropExperience exige ServerLevel, não consumido, alwaysDrop ou lastHurtByPlayerTime>0/shouldDropExperience/doMobLoot, consulta EventHooks.getExperienceDrop com lastHurtByPlayer e getExperienceReward, cancelamento retorna 0, award usa resultado. Atributo lido do jogador/receptor relevante no evento, não do orbe; não multiplica todos os tipos de XP, quantidade de itens ou níveis já adquiridos.

Cadeia de produtores, consumidores, condições, fórmulas, persistência e custos no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ATTRIBUTES-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Afixo não cria cast, fonte de dano, projétil, AOE ou owner independente; custos e cooldown somente quando descritos. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/attribute/experienced`; codec `apotheosis:attribute`; tipo `stat`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [experienced.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/attribute/experienced.json) blob `8ab0126870af83b2a347acf0bb1bb56239c23201`. Categorias `apotheosis:breaker`. Peso/qualidade stock `{"quality":0.1,"weight":25}`; exclusividade `[]`, filtro bilateral em geração. Atributo `apothic_attributes:experience_gained`, operação `add_multiplied_total`.  Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.25,"max":0.4} | 0.25 | 0.33 | 0.4 | 0.55 |
| uncommon | {"min":0.25,"max":0.4} | 0.25 | 0.33 | 0.4 | 0.55 |
| rare | {"min":0.35,"max":0.5} | 0.35 | 0.43 | 0.5 | 0.65 |
| epic | {"min":0.35,"max":0.6} | 0.35 | 0.48 | 0.6 | 0.85 |
| mythic | {"min":0.55,"max":0.65} | 0.55 | 0.6 | 0.65 | 0.75 |

Valores representam magnitude do modificador, não atributo efetivo.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

Afixo passivo: [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent): void adiciona gemas e afixos; AffixInstance.addModifiers → [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers(AffixInstance,StackAttributeModifiersEvent): void → ModifierInst.build(AffixInstance): AttributeModifier; ID por afixo e grupo de slot, MAINHAND para breaker/shears (Apoth.LootCategories). Alvo portador elegível; sem cast, custo, cooldown, duração, AOE, projétil ou owner independente. Nível/raridade persistem na stack. Composição/limites do host.

[ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java) EXPERIENCE_GAINED é PercentageAttribute base 1, limite [0,1000], sincronizável. [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) blockBreak(BlockDropsEvent): void HIGH, breaker LivingEntity, XP'=(int)(XP×atributo efetivo); mobXp(LivingExperienceDropEvent): void HIGH, attackingPlayer não nulo, mesma fórmula. Truncamento Java para int; não multiplica quantidade de itens, XP de orbes existentes ou todas as fontes de XP. [BlockDropsEvent.java](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/src/main/java/net/neoforged/neoforge/event/level/BlockDropsEvent.java) computa XP após encantamentos no construtor, rejeita XP negativo no setter e cancelamento impede drops e XP. Isolado fator 1+m; jogador portador recebe modificador, não owner novo.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
