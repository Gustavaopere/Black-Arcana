# Gravitational

**⚠️ Parcial — produtor, parâmetros e filtros comprovados em fonte; consumidor final pendente** · Apotheosis 8.8.0

Diminui gravidade por multiplicação do total; não é cast de levitação.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/gravitational`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [gravitational.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/gravitational.json), Git blob `b08ca05135b4d333708e3aaf59545a716cfe02c1`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.gravity`; operação `add_multiplied_total` (multiplicação do total). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:chestplate`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | -0.1 → -0.2; passo -0.01 | -0.1 | -0.15 | -0.2 | -0.3 |
| uncommon | -0.1 → -0.25; passo -0.01 | -0.1 | -0.18 | -0.25 | -0.4 |
| rare | -0.15 → -0.3; passo -0.01 | -0.15 | -0.23 | -0.3 | -0.45 |
| epic | -0.15 → -0.35; passo -0.01 | -0.15 | -0.25 | -0.35 | -0.55 |
| mythic | -0.2 → -0.5; passo -0.01 | -0.2 | -0.35 | -0.5 | -0.8 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor de queda comprovado; movimento pendente

[Apothic Attributes 2.10.1 — EntityMixin.apoth_checkFallDamageWithGravity(double): double](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/EntityMixin.java), blob 943fea2b6dd83f5b93aceee23a257aff678ad8ea, modifica o argumento yMotion no HEAD de Entity.checkFallDamage(DZLnet/minecraft/world/level/block/state/BlockState;Lnet/minecraft/core/BlockPos;)V. Só altera yMotion negativo de LivingEntity: lê Attributes.GRAVITY efetivo G, escala yMotion por G/0,08; se G≤0,01, força yMotion a 0. Para G=0,04, movimento vertical negativo entregue a essa rotina é metade do original; não significa que o dano final seja linearmente reduzido pela metade. O afixo usa ADD_MULTIPLIED_TOTAL, não altera diretamente fallDistance/dano. Ainda falta o consumidor vanilla de gravidade na movimentação e as etapas relevantes da distância/dano de queda; permanece parcial. Não duplicar o ajuste do mixin.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PARTIAL_SOURCE_CONSUMER_PENDING`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
