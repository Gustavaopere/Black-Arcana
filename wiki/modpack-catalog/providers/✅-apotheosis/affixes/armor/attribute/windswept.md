# Windswept

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/windswept, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual c0ae1c829ec4cd633366c78b429c9b082847cf70e23a79110e5467eeaa398fda, histórico c0ae1c829ec4cd633366c78b429c9b082847cf70e23a79110e5467eeaa398fda. JSON semanticamente igual ao histórico; valores e categorias da tabela histórica preservados. Atributo minecraft:generic.movement_speed, operação add_multiplied_total, categorias apotheosis:leggings, apotheosis:boots. Raridades e magnitudes declaradas: {"apotheosis:common": {"max": 0.2, "min": 0.1}, "apotheosis:epic": {"max": 0.4, "min": 0.15}, "apotheosis:mythic": {"max": 0.45, "min": 0.2}, "apotheosis:rare": {"max": 0.3, "min": 0.15}, "apotheosis:uncommon": {"max": 0.25, "min": 0.1}}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL, base genérica 0.7, base Player 0.1F, faixa [0,1024]. Player.getSpeed lê atributo efetivo e aiStep alimenta setSpeed; LivingEntity.getFrictionInfluencedSpeed usa getSpeed * (0.21600002F / friction^3) quando onGround, caso contrário getFlyingSpeed; handleRelativeFrictionAndCalculateMovement passa resultado a moveRelative. Mudança material: Steadfast/Unhurried podem limitar bônus positivos de velocidade na leitura getAttributeValue, preservando base e minecraft:sprinting, sem apagar modificadores. Não é multiplicador universal de sprint, voo ou velocidade terminal.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta velocidade de movimento por multiplicação do total.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/windswept`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [windswept.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/windswept.json), Git blob `65fdcb3b280248db06609c43a7bb16effa50f1e5`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.movement_speed`; operação `add_multiplied_total` (multiplicação do total). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:leggings`, `apotheosis:boots`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.1 → 0.2; passo 0.01 (default) | 0.1 | 0.15 | 0.2 | 0.3 |
| uncommon | 0.1 → 0.25; passo 0.01 (default) | 0.1 | 0.18 | 0.25 | 0.4 |
| rare | 0.15 → 0.3; passo 0.01 (default) | 0.15 | 0.23 | 0.3 | 0.45 |
| epic | 0.15 → 0.4; passo 0.01 (default) | 0.15 | 0.28 | 0.4 | 0.65 |
| mythic | 0.2 → 0.45; passo 0.01 (default) | 0.2 | 0.33 | 0.45 | 0.7 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[EntityAttributes](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java#L75-L77) registra GENERIC_MOVEMENT_SPEED, base genérica 0,7, intervalo [0,1024]; [Player.createPlayerAttributes](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java#L218-L229) sobrescreve base do jogador para 0,1F (leitura NBT também ajusta base com walk speed, L805–808). [NeoForge Attributes patch](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/ai/attributes/Attributes.java.patch#L13-L22) troca para PercentageAttribute com scaleFactor 1000, mantendo base/faixa/sync; [PercentageAttribute](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/common/PercentageAttribute.java) usa o fator na apresentação de valor aditivo, não como multiplicador da física. [Player.getSpeed(): float / Yarn getMovementSpeed](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java#L1561-L1564) lê o valor efetivo; tickMovement atualiza a velocidade armazenada (L546–549). [LivingEntity](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L2376-L2435) usa velocidade em movimento relativo em solo, fator speed×0,21600002/(fricção³); fora do solo usa velocidade do ramo aéreo. O override do jogador [getFlyingSpeed(): float / Yarn getOffGroundSpeed](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java#L2187-L2194) usa abilities.flySpeed (dobro no sprint) quando voando sem veículo, senão 0,026F sprint ou 0,02F normal; não escala esse ramo diretamente por MOVEMENT_SPEED. Em água, [travel](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L2220-L2252) interpola aceleração 0,02F em direção à velocidade conforme water_movement_efficiency (>0; metade quando fora do chão); NeoForge multiplica aceleração aquática por SWIM_SPEED no patch já catalogado em Aquatic. Sprint e neve em pó têm modificadores próprios no atributo (LivingEntity L493–512, L2109–2116). Exemplo base jogador 0,1, bônus total isolado 0,45 → 0,145 antes de outros modificadores, sem afirmar velocidade em blocos/s fixa. Fricção, estado, obstáculos, outras habilidades e movimento externo continuam relevantes. Não utilizar como velocidade universal de voo, alcance ou projétil.

Consumidores vanilla analisados em espelho de descompilação Yarn 1.21.1 fixado por commit e confrontados com mappings 1.21.1, documentação Mojang e patches oficiais NeoForge 21.1.248; não é fonte publicada pela Mojang nem prova de equivalência ao JAR físico. Ver dossiê compartilhado.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
