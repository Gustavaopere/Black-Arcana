# Lengthy

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/attribute/lengthy, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/attribute/lengthy.json; SHA-256 atual 8780825fbfd1ccf54b5dd549293964e9c9e60db915347597554e5d7b950010d5, histórico 8780825fbfd1ccf54b5dd549293964e9c9e60db915347597554e5d7b950010d5; JSON semanticamente igual. Definição stock: {"attribute": "minecraft:player.block_interaction_range", "categories": ["apotheosis:breaker"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 1.5, "min": 0.5, "step": 0.25}, "apotheosis:epic": {"max": 2.5, "min": 1.0, "step": 0.25}, "apotheosis:mythic": {"max": 4.0, "min": 1.5, "step": 0.25}, "apotheosis:rare": {"max": 2.5, "min": 1.0, "step": 0.25}, "apotheosis:uncommon": {"max": 1.5, "min": 0.5, "step": 0.25}}}.

BLOCK_INTERACTION_RANGE ADD_VALUE, breaker MAINHAND; host declara base 4.5, faixa [0,64]. Player.blockInteractionRange lê atributo; canInteractWithBlock(pos,d) compara distância quadrática do olho à AABB unitária do bloco estritamente menor que (R+d)^2. ServerPlayerGameMode.handleBlockBreakAction (22–30) e ServerGamePacketListenerImpl.handleUseItemOn (82–91) usam d=1; ambos têm outras validações, não autorização universal de alcance. RadialUtil.tracePlayerLook usa R sem tolerância, olho + direção*R e OUTLINE/NONE. Não altera ENTITY_INTERACTION_RANGE, alcance de feitiço, dimensões da área radial nem garantia de linha de visão em toda rota.

Cadeia de produtores, consumidores, condições, fórmulas, persistência e custos no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ATTRIBUTES-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Afixo não cria cast, fonte de dano, projétil, AOE ou owner independente; custos e cooldown somente quando descritos. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/attribute/lengthy`; codec `apotheosis:attribute`; tipo `stat`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [lengthy.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/attribute/lengthy.json) blob `72c7fbe482b509f8b95e6f63fea18faa9b01651a`. Categorias `apotheosis:breaker`. Peso/qualidade stock `{"quality":0.1,"weight":25}`; exclusividade `[]`, filtro bilateral em geração. Atributo `minecraft:player.block_interaction_range`, operação `add_value`.  Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.5,"max":1.5,"step":0.25} | 0.5 | 1 | 1.5 | 2.5 |
| uncommon | {"min":0.5,"max":1.5,"step":0.25} | 0.5 | 1 | 1.5 | 2.5 |
| rare | {"min":1,"max":2.5,"step":0.25} | 1 | 1.75 | 2.5 | 4 |
| epic | {"min":1,"max":2.5,"step":0.25} | 1 | 1.75 | 2.5 | 4 |
| mythic | {"min":1.5,"max":4,"step":0.25} | 1.5 | 2.75 | 4 | 6.5 |

Valores representam magnitude do modificador, não atributo efetivo.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

Afixo passivo: [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent): void adiciona gemas e afixos; AffixInstance.addModifiers → [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers(AffixInstance,StackAttributeModifiersEvent): void → ModifierInst.build(AffixInstance): AttributeModifier; ID por afixo e grupo de slot, MAINHAND para breaker/shears (Apoth.LootCategories). Alvo portador elegível; sem cast, custo, cooldown, duração, AOE, projétil ou owner independente. Nível/raridade persistem na stack. Composição/limites do host.

[EntityAttributes.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java) PLAYER_BLOCK_INTERACTION_RANGE base 4,5, intervalo [0,64], tracked; [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) getBlockInteractionRange(): double lê atributo; canInteractWithBlockAt(BlockPos,double): boolean compara distância quadrática do olho à caixa do bloco estritamente menor que (alcance+adicional)². [ServerPlayerGameMode.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/server/level/ServerPlayerGameMode.java.patch) handleBlockBreakAction usa canInteractWithBlock(pos,1.0). [RadialUtil.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/util/RadialUtil.java) tracePlayerLook(Player): HitResult usa alcance efetivo, origem olho (partial 0), direção de olhar, OUTLINE/Fluid.NONE, sem tolerância de 1. Aumenta alcance de bloco em m unidades sobre base 4,5, não alcance de entidade, cast ou raio de Radial.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
