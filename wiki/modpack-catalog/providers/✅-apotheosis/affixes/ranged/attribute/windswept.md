# Windswept

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:ranged/attribute/windswept, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/ranged/attribute/windswept.json; SHA-256 atual 2a122888fa3dd6f75f285b14d7cb0ee86c937f85368383b9f5c730f520fc0003, histórico 2a122888fa3dd6f75f285b14d7cb0ee86c937f85368383b9f5c730f520fc0003; JSON semanticamente igual. Definição stock: {"attribute": "minecraft:generic.movement_speed", "categories": ["apotheosis:bow", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_multiplied_total", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.25, "min": 0.15}, "apotheosis:epic": {"max": 0.35, "min": 0.15}, "apotheosis:mythic": {"max": 0.4, "min": 0.2}, "apotheosis:rare": {"max": 0.3, "min": 0.15}, "apotheosis:uncommon": {"max": 0.3, "min": 0.15}}}.

MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL, bow HAND/trident MAINHAND. Mesmo atributo e cadeia física de Armor Windswept/Nimble, com ID, grupo e valores próprios. Base registro .7, jogador .1F, faixa [0,1024], sync; isolamento .1*(1+m), ex. m=.4 -> .14. Player.getSpeed lê atributo vivo, LivingEntity.travel usa velocidade em aceleração/fricção e ramos próprios; não blocos/s fixos. Steadfast/Unhurried podem limitar leitura do Player, conforme dossiê físico, sem remoção do modificador. Não altera draw speed, velocidade de flecha, cooldown, alcance, voo ou mana próprios. Reuso de evidência SHA-exata do mesmo host e dependências.

Produtores, consumidores, condições, fórmulas, atribuição, persistência e limites no [dossiê físico](../../../EVIDENCE-8.9.0-RANGED-ATTRIBUTES-LOOTING.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast, mana ou cooldown próprios; custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/attribute/windswept; codec apotheosis:attribute; tipo stat; categorias apotheosis:bow, apotheosis:trident. Atributo minecraft:generic.movement_speed; ADD_MULTIPLIED_TOTAL. Peso 25, qualidade 0.1; exclusive_set vazio. [windswept.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/attribute/windswept.json); blob Git SHA-1 `7f01db1214d27dbf7a9f2d259da1c81c4af88125`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Passivo na stack elegível, grupo de slot por categoria e modificador por ID conforme dossiê. Mesmo atributo/consumer de [Armor Windswept](../../armor/attribute/windswept.md), mas ID, valores e grupo de slot distintos. MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL, base genérica 0.7, jogador 0.1F, faixa [0,1024]. [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) getMovementSpeed lê atributo; [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) travel usa velocidade em aceleração/fricção em solo, ramos aéreos/aquáticos próprios. Não é velocidade fixa em blocos/s, draw speed, voo ou projétil. Exemplo isolado m=0.4 base jogador 0.1→0.14. Sem alvo externo.

## Parâmetros e escalonamento

Magnitude m do modificador, não atributo final.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.15,"max":0.25} | 0.15 | 0.2 | 0.25 | 0.35 |
| uncommon | {"min":0.15,"max":0.3} | 0.15 | 0.23 | 0.3 | 0.45 |
| rare | {"min":0.15,"max":0.3} | 0.15 | 0.23 | 0.3 | 0.45 |
| epic | {"min":0.15,"max":0.35} | 0.15 | 0.25 | 0.35 | 0.55 |
| mythic | {"min":0.2,"max":0.4} | 0.2 | 0.3 | 0.4 | 0.6 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
