# Essência Mire — Ars Elemancy 1.18.3

✅ **`ars_elemancy:mire_essence`** · `ars_elemancy-1.21.1-1.18.3.jar` · SHA-1 `f7e01437c86fc74e2abb2ad93554dc20c30b214b` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

Descrição técnica própria. [Registro, hashes e reprodução](../../EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Consumidores do host](../../HOST-CONSUMERS.md) · [Família Mire](../../EQUIPMENT-CATALOG.md).

A [ficha da família](../mire.md) relaciona os demais itens. Escolas da família em `ModRegistry`, Earth + Water.

## Transformação e uso

`ModItems.<clinit>` @268 registra a essência como insumo da progressão Mire. `lyrellion.ars_elemancy.common.items.MireEssence.<init>(Item.Properties)` @2–5 só encaminha as propriedades de `itemProps()` ao item base. A classe não registra uso ativo ou estado próprio. N/A para caster, seleção de entidade, dano, amplificação, alcance, duração, recarga, projétil e desconto de mana. Transportar a essência não concede as escolas da família.

Na Imbuement Chamber, `ImbuementRecipe.matches` confere centro e pedestais no cubo de raio 1. `ImbuementTile.tick` inicia o contador em 100 e exige saldo de 3.000 Source para a montagem e o débito. A máquina e a pilha central carregam o estado. Não há dono persistente nem atribuição automática da fabricação ao jogador mais próximo.

A saída participa de **27 arquivos para 14 produtos** no aparato de raio 3. Como reagente central usa uma unidade em 1 rota(s) de [`mire_focus`](../mire.md) a zero Source. Como ingrediente dos pedestais requer duas unidades e um Mark of Mastery, além das peças correspondentes, por 7.000 Source. O componente a preservar vem da peça central. Os consumidores desse segundo caminho são [`mire_bangle`](../bangles/mire-bangle.md), [`mire_boots`](../armor/mire-boots.md), [`mire_boots_heavy`](../armor/mire-boots-heavy.md), [`mire_chestplate`](../armor/mire-chestplate.md), [`mire_hat`](../armor/mire-hat.md), [`mire_helmet`](../armor/mire-helmet.md), [`mire_hood`](../armor/mire-hood.md), [`mire_leggings`](../armor/mire-leggings.md), [`mire_leggings_heavy`](../armor/mire-leggings-heavy.md), [`mire_pants`](../armor/mire-pants.md), [`mire_robes`](../armor/mire-robes.md), [`mire_shoes`](../armor/mire-shoes.md), [`mire_tunic`](../armor/mire-tunic.md).

## Obtenção de `ars_elemancy:mire_essence`

| JSON em `data/ars_elemancy/recipe/` | Tipo | Reagente central | Pedestais | Source |
| --- | --- | --- | --- | ---: |
| `mire_essence.json` | `ars_nouveau:imbuement` | `ars_nouveau:manipulation_essence` | `ars_nouveau:water_essence` + `ars_nouveau:earth_essence` | 3000 |

A lista de pedestais é requisito da receita. A retirada efetiva segue a máquina de Ars Nouveau. [Máquina, geometria, custo e recarga de dados](../../ACQUISITION.md).

## Integração e validação

Para investigar custo ou transmutação, correlacionar o ID de receita e o resultado em assemble. A mera consulta de matches não garante entrega nem autoriza crédito. [Limites das três integrações](../../INTEGRATION-RULES.md). O servidor resolve o estado. Na ausência do contrato, manter a integração desativada.

**Teste físico pendente.** Testar centro errado, pedestais incompletos, Source abaixo do preço, interrupção e recarga de datapack. Conferir uma saída e o desconto na máquina.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
