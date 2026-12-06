# Submerged

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/attribute/submerged, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/attribute/submerged.json; SHA-256 atual 405026cb8bdf0034231a4f2fb119cec29c6a30de930c57bbe5accdd3450cc3f3, histórico 405026cb8bdf0034231a4f2fb119cec29c6a30de930c57bbe5accdd3450cc3f3; JSON semanticamente igual. Definição stock: {"attribute": "minecraft:player.submerged_mining_speed", "categories": ["apotheosis:breaker"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.3, "min": 0.1}, "apotheosis:epic": {"max": 0.55, "min": 0.4}, "apotheosis:mythic": {"max": 0.8, "min": 0.5}, "apotheosis:rare": {"max": 0.5, "min": 0.3}, "apotheosis:uncommon": {"max": 0.3, "min": 0.2}}}.

SUBMERGED_MINING_SPEED ADD_VALUE, breaker MAINHAND; host declara base .2, faixa [0,20]. Player.getDigSpeed (130–154) testa isEyeInFluid(FluidTags.WATER), lê AttributeInstance.getValue e multiplica velocidade; fora do chão ainda divide por 5. OmneticUtil.getBaseSpeed (133–167) usa isEyeInFluidType(NeoForgeMod.WATER_TYPE), mesma leitura direta, não necessariamente equivalente para fluidos modded. Isolado fator aquático .2+m: m=.8 leva a 1, sem remover penalidade aérea. Sem efeito em SWIM_SPEED ou consumo de ar. Modificador e magnitude não são velocidade final.

Cadeia de produtores, consumidores, condições, fórmulas, persistência e custos no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ATTRIBUTES-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Afixo não cria cast, fonte de dano, projétil, AOE ou owner independente; custos e cooldown somente quando descritos. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/attribute/submerged`; codec `apotheosis:attribute`; tipo `stat`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [submerged.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/attribute/submerged.json) blob `92a3c2f6f5e5c4f3f6a8a81a07b83027e7b33d2d`. Categorias `apotheosis:breaker`. Peso/qualidade stock `{"quality":0.1,"weight":25}`; exclusividade `[]`, filtro bilateral em geração. Atributo `minecraft:player.submerged_mining_speed`, operação `add_value`.  Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.1,"max":0.3} | 0.1 | 0.2 | 0.3 | 0.5 |
| uncommon | {"min":0.2,"max":0.3} | 0.2 | 0.25 | 0.3 | 0.4 |
| rare | {"min":0.3,"max":0.5} | 0.3 | 0.4 | 0.5 | 0.7 |
| epic | {"min":0.4,"max":0.55} | 0.4 | 0.48 | 0.55 | 0.7 |
| mythic | {"min":0.5,"max":0.8} | 0.5 | 0.65 | 0.8 | 1.1 |

Valores representam magnitude do modificador, não atributo efetivo.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

Afixo passivo: [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent): void adiciona gemas e afixos; AffixInstance.addModifiers → [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers(AffixInstance,StackAttributeModifiersEvent): void → ModifierInst.build(AffixInstance): AttributeModifier; ID por afixo e grupo de slot, MAINHAND para breaker/shears (Apoth.LootCategories). Alvo portador elegível; sem cast, custo, cooldown, duração, AOE, projétil ou owner independente. Nível/raridade persistem na stack. Composição/limites do host.

[EntityAttributes.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java) PLAYER_SUBMERGED_MINING_SPEED base 0,2, limite [0,20], tracked; [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) getBlockBreakingSpeed(BlockState): float multiplica velocidade por BLOCK_BREAK_SPEED e, quando submerso em água, por SUBMERGED_MINING_SPEED; fora do chão divide por 5. [OmneticUtil.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/util/OmneticUtil.java) getBaseSpeed(Player,ItemStack,BlockState,BlockPos): float replica cálculo usando isEyeInFluidType(WATER_TYPE), sem disparar BreakSpeed novamente. [Player.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/player/Player.java.patch) fornece ingresso getDigSpeed e evento. Isolado, fator submerso 0,2+m; não aumenta nado nem elimina penalidade aérea. Espelho vanilla de terceiro declarado 1.21.1; não inferir todo fluido modded como água.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
