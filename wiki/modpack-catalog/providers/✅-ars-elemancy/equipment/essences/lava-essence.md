# Essência Lava — Ars Elemancy 1.18.3

✅ **`ars_elemancy:lava_essence`** · `ars_elemancy-1.21.1-1.18.3.jar` · SHA-1 `f7e01437c86fc74e2abb2ad93554dc20c30b214b` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

Descrição técnica própria. [Registro, hashes e reprodução](../../EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Consumidores do host](../../HOST-CONSUMERS.md) · [Família Lava](../../EQUIPMENT-CATALOG.md).

A [ficha da família](../lava.md) relaciona os demais itens. Escolas da família em `ModRegistry`, Fire + Earth.

## Transformação e uso

`ModItems.<clinit>` @284 registra a essência como insumo da progressão Lava. `lyrellion.ars_elemancy.common.items.LavaEssence.<init>(Item.Properties)` @2–5 só encaminha as propriedades de `itemProps()` ao item base. A classe não registra uso ativo ou estado próprio. N/A para caster, seleção de entidade, dano, amplificação, alcance, duração, recarga, projétil e desconto de mana. Transportar a essência não concede as escolas da família.

Na Imbuement Chamber, `ImbuementRecipe.matches` confere centro e pedestais no cubo de raio 1. `ImbuementTile.tick` inicia o contador em 100 e exige saldo de 3.000 Source para a montagem e o débito. A máquina e a pilha central carregam o estado. Não há dono persistente nem atribuição automática da fabricação ao jogador mais próximo.

A saída participa de **27 arquivos para 14 produtos** no aparato de raio 3. Como reagente central usa uma unidade em 1 rota(s) de [`lava_focus`](../lava.md) a zero Source. Como ingrediente dos pedestais requer duas unidades e um Mark of Mastery, além das peças correspondentes, por 7.000 Source. O componente a preservar vem da peça central. Os consumidores desse segundo caminho são [`lava_bangle`](../bangles/lava-bangle.md), [`lava_boots`](../armor/lava-boots.md), [`lava_boots_heavy`](../armor/lava-boots-heavy.md), [`lava_chestplate`](../armor/lava-chestplate.md), [`lava_hat`](../armor/lava-hat.md), [`lava_helmet`](../armor/lava-helmet.md), [`lava_hood`](../armor/lava-hood.md), [`lava_leggings`](../armor/lava-leggings.md), [`lava_leggings_heavy`](../armor/lava-leggings-heavy.md), [`lava_pants`](../armor/lava-pants.md), [`lava_robes`](../armor/lava-robes.md), [`lava_shoes`](../armor/lava-shoes.md), [`lava_tunic`](../armor/lava-tunic.md).

## Obtenção de `ars_elemancy:lava_essence`

| JSON em `data/ars_elemancy/recipe/` | Tipo | Reagente central | Pedestais | Source |
| --- | --- | --- | --- | ---: |
| `lava_essence.json` | `ars_nouveau:imbuement` | `ars_nouveau:manipulation_essence` | `ars_nouveau:fire_essence` + `ars_nouveau:earth_essence` | 3000 |

A lista de pedestais é requisito da receita. A retirada efetiva segue a máquina de Ars Nouveau. [Máquina, geometria, custo e recarga de dados](../../ACQUISITION.md).

## Integração e validação

Para investigar custo ou transmutação, correlacionar o ID de receita e o resultado em assemble. A mera consulta de matches não garante entrega nem autoriza crédito. [Limites das três integrações](../../INTEGRATION-RULES.md). O servidor resolve o estado. Na ausência do contrato, manter a integração desativada.

**Teste físico pendente.** Testar centro errado, pedestais incompletos, Source abaixo do preço, interrupção e recarga de datapack. Conferir uma saída e o desconto na máquina.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
