# Enlightened

**⚠️ Parcial — contrato do produtor comprovado, consumidor material pendente** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/ability/enlightened`; codec `apotheosis:enlightened`; tipo `ability`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [enlightened.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/ability/enlightened.json) blob `44f0e840f02721c0fdc55719695ac1b86efbad35`. Categorias `apotheosis:breaker` (canApplyTo testa cat.isBreaker(), não campo JSON). Peso/qualidade stock `{"quality":0.1,"weight":25}`; exclusividade `[]`, filtro bilateral em geração.   Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | — | — | — | — | — |
| uncommon | — | — | — | — | — |
| rare | {"min":12,"max":8,"step":-1} | 12 | 10 | 8 | 4 |
| epic | {"min":10,"max":5,"step":-1} | 10 | 7 | 5 | 0 |
| mythic | {"min":5,"max":0,"step":-1} | 5 | 2 | 0 | -5 |

Valores representam desgaste solicitado, não custo líquido.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

[ItemStackMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mixin/ItemStackMixin.java) apoth_useItemOnBlockPost(UseOnContext,CallbackInfoReturnable,UseItemOnBlockEvent): void injeta no RETURN de useOn se resultado não consumir ação e evento não cancelado; gemas antes do primeiro retorno não nulo de afixo. [EnlightenedAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/EnlightenedAffix.java) onItemUse(AffixInstance,UseOnContext): InteractionResult chama AdventureConfig.torchItem.useOn(ctx); se consumir ação, grow(1) se stack vazia, solicita hurtAndBreak(getTrueLevel(rarity,L),player,slot da mão), retorna SUCCESS; caso contrário default null. [AdventureConfig.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureConfig.java) default TORCH, fallback TORCH se item inválido, config sincronizada. Alvo é bloco/contexto e face do item configurado; sem projétil/cast. **Pendência material:** consumidor BlockItem/useOn da tocha, settlement de colocação/consumo, evento de proteção e hurtAndBreak (criativo, Unbreaking, quebra). Chamada direta Item.useOn no pós-retorno não prova novo pipeline transacional de ItemStack.useOn. Valores são desgaste solicitado, não custo líquido.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Não certificada; preservar a lacuna descrita. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
