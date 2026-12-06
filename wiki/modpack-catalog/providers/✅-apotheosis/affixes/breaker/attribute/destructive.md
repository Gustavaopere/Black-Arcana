# Destructive

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/attribute/destructive, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/attribute/destructive.json; SHA-256 atual 4908eafb201a1fdf7f994d4ae682a197f81db7f34419388ccd8975c1ec0e75a3, histórico 4908eafb201a1fdf7f994d4ae682a197f81db7f34419388ccd8975c1ec0e75a3; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:mining_speed", "categories": ["apotheosis:breaker", "apotheosis:shears"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_multiplied_total", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.3, "min": 0.15}, "apotheosis:epic": {"max": 0.7, "min": 0.25}, "apotheosis:mythic": {"max": 0.85, "min": 0.55}, "apotheosis:rare": {"max": 0.5, "min": 0.25}, "apotheosis:uncommon": {"max": 0.3, "min": 0.15}}}.

MINING_SPEED (PercentageAttribute base 1, faixa declarada [0,10], sync) ADD_MULTIPLIED_TOTAL; breaker/shears, MAINHAND. AttributeEvents.breakSpd(BreakSpeed) HIGH (0–20) multiplica newSpeed pelo atributo vivo; após Omnetic HIGHEST. Player.getDigSpeed calcula velocidade base e chama EventHooks.getBreakSpeed; evento cancelado retorna -1, senão newSpeed final. BlockBehaviour.getDestroyProgress retorna 0 para dureza -1, senão S/dureza/(30 se harvest, 100 senão). Portanto +m isolado produz fator 1+m na etapa de velocidade, não um número fixo de ticks nem dano. Outros listeners podem alterar o resultado.

Cadeia de produtores, consumidores, condições, fórmulas, persistência e custos no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ATTRIBUTES-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Afixo não cria cast, fonte de dano, projétil, AOE ou owner independente; custos e cooldown somente quando descritos. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/attribute/destructive`; codec `apotheosis:attribute`; tipo `stat`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [destructive.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/attribute/destructive.json) blob `b308d1019bba61ba1d2580d9b0584732db3124b2`. Categorias `apotheosis:breaker`, `apotheosis:shears`. Peso/qualidade stock `{"quality":0.1,"weight":25}`; exclusividade `[]`, filtro bilateral em geração. Atributo `apothic_attributes:mining_speed`, operação `add_multiplied_total`.  Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.15,"max":0.3} | 0.15 | 0.23 | 0.3 | 0.45 |
| uncommon | {"min":0.15,"max":0.3} | 0.15 | 0.23 | 0.3 | 0.45 |
| rare | {"min":0.25,"max":0.5} | 0.25 | 0.38 | 0.5 | 0.75 |
| epic | {"min":0.25,"max":0.7} | 0.25 | 0.48 | 0.7 | 1.15 |
| mythic | {"min":0.55,"max":0.85} | 0.55 | 0.7 | 0.85 | 1.15 |

Valores representam magnitude do modificador, não atributo efetivo.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

Afixo passivo: [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent): void adiciona gemas e afixos; AffixInstance.addModifiers → [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers(AffixInstance,StackAttributeModifiersEvent): void → ModifierInst.build(AffixInstance): AttributeModifier; ID por afixo e grupo de slot, MAINHAND para breaker/shears (Apoth.LootCategories). Alvo portador elegível; sem cast, custo, cooldown, duração, AOE, projétil ou owner independente. Nível/raridade persistem na stack. Composição/limites do host.

[ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java) registra MINING_SPEED, PercentageAttribute base 1, limite [0,10], sincronizável. [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) breakSpd(BreakSpeed): void HIGH multiplica newSpeed pelo valor efetivo (float). [Player.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/player/Player.java.patch) getDigSpeed(BlockState,BlockPos): float chama EventHooks.getBreakSpeed; [EventHooks.java](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/src/main/java/net/neoforged/neoforge/event/EventHooks.java) retorna -1 se cancelado, senão newSpeed. Omnetic roda HIGHEST; este multiplicador entra depois na ordem demonstrada. Isolado: fator 1+m limitado pelo host. Não confundir com dano, tempo de quebra fixo ou RPM de Create.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
