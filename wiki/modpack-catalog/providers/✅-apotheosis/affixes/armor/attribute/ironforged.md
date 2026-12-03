# Ironforged

**⚠️ Parcial — produtor, parâmetros e filtros comprovados em fonte; consumidor final pendente** · Apotheosis 8.8.0

Aumenta armadura por valor aditivo; não implica redução de dano em pontos fixos.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/ironforged`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [ironforged.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/ironforged.json), Git blob `d05e31a42efa6c4d9da19d29f589eb2184d3337a`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.armor`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`, `apotheosis:chestplate`, `apotheosis:leggings`, `apotheosis:boots`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 1 → 1.5; passo 0.25 | 1 | 1.25 | 1.5 | 2 |
| uncommon | 1 → 1.5; passo 0.25 | 1 | 1.25 | 1.5 | 2 |
| rare | 1.5 → 3; passo 0.25 | 1.5 | 2.25 | 3 | 4.5 |
| epic | 2 → 5; passo 0.25 | 2 | 3.5 | 5 | 8 |
| mythic | 4 → 8; passo 0.25 | 4 | 6 | 8 | 12 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Lacuna funcional material
Consumidores de armadura/penetração e composição defensiva. O produtor está comprovado em fonte; falta o consumidor downstream necessário para fechar nível 2. Distinguir efeito direto do modificador de dano, cura ou movimento resultante. Não inferir fórmula final pelo nome do atributo.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PARTIAL_SOURCE_CONSUMER_PENDING`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
