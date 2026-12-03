# Spiritual

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta o multiplicador de cura recebida por meio do consumidor Apothic Attributes.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/spiritual`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [spiritual.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/spiritual.json), Git blob `1fe6041922eb53b50d171b94531633e993a2a8bd`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `apothic_attributes:healing_received`; operação `add_multiplied_base` (fração multiplicativa da base de composição). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:chestplate`, `apotheosis:leggings`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | — | — | — | — | — |
| uncommon | — | — | — | — | — |
| rare | 0.1 → 0.25; passo 0.01 (default) | 0.1 | 0.18 | 0.25 | 0.4 |
| epic | 0.15 → 0.3; passo 0.01 (default) | 0.15 | 0.23 | 0.3 | 0.45 |
| mythic | 0.2 → 0.4; passo 0.01 (default) | 0.2 | 0.3 | 0.4 | 0.6 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor confirmado — Apothic Attributes 2.10.1
[ALObjects.Attributes.HEALING_RECEIVED](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java) registra atributo percentual, base 1, mínimo 0, máximo 1000, sincronizável. [AttributeEvents.heal(LivingHealEvent): void](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) é assinante HIGH: lê o atributo efetivo da entidade do evento, converte para float, multiplica a quantidade solicitada e cancela se resultado ≤0. Exemplo isolado, base 1 sem outros modificadores: ADD_MULTIPLIED_BASE +0,25 torna fator 1,25; cura solicitada de 8 pontos passa a 10 antes do restante do pipeline. Cura final aceita depende de outros handlers, vida máxima e host. Alvo é o portador que recebe cura, não o caster. Não gera segundo evento de cura, dano ou custo adicional. Não assumir que cura custom de outro mod use LivingHealEvent. Perks devem preservar composição e evitar multiplicação duplicada.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
