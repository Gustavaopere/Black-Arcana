# Essência Tempest — Ars Elemancy 1.18.3

✅ **`ars_elemancy:tempest_essence`** · `ars_elemancy-1.21.1-1.18.3.jar` · SHA-1 `f7e01437c86fc74e2abb2ad93554dc20c30b214b` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

Descrição técnica própria. [Registro, hashes e reprodução](../../EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Consumidores do host](../../HOST-CONSUMERS.md) · [Família Tempest](../../EQUIPMENT-CATALOG.md).

A [ficha da família](../tempest.md) relaciona os demais itens. Escolas da família em `ModRegistry`, Air + Water.

## Transformação e uso

`ModItems.<clinit>` @236 registra a essência como insumo da progressão Tempest. `lyrellion.ars_elemancy.common.items.TempestEssence.<init>(Item.Properties)` @2–5 só encaminha as propriedades de `itemProps()` ao item base. A classe não registra uso ativo ou estado próprio. N/A para caster, seleção de entidade, dano, amplificação, alcance, duração, recarga, projétil e desconto de mana. Transportar a essência não concede as escolas da família.

Na Imbuement Chamber, `ImbuementRecipe.matches` confere centro e pedestais no cubo de raio 1. `ImbuementTile.tick` inicia o contador em 100 e exige saldo de 3.000 Source para a montagem e o débito. A máquina e a pilha central carregam o estado. Não há dono persistente nem atribuição automática da fabricação ao jogador mais próximo.

A saída participa de **27 arquivos para 14 produtos** no aparato de raio 3. Como reagente central usa uma unidade em 1 rota(s) de [`tempest_focus`](../tempest.md) a zero Source. Como ingrediente dos pedestais requer duas unidades e um Mark of Mastery, além das peças correspondentes, por 7.000 Source. O componente a preservar vem da peça central. Os consumidores desse segundo caminho são [`tempest_bangle`](../bangles/tempest-bangle.md), [`tempest_boots`](../armor/tempest-boots.md), [`tempest_boots_heavy`](../armor/tempest-boots-heavy.md), [`tempest_chestplate`](../armor/tempest-chestplate.md), [`tempest_hat`](../armor/tempest-hat.md), [`tempest_helmet`](../armor/tempest-helmet.md), [`tempest_hood`](../armor/tempest-hood.md), [`tempest_leggings`](../armor/tempest-leggings.md), [`tempest_leggings_heavy`](../armor/tempest-leggings-heavy.md), [`tempest_pants`](../armor/tempest-pants.md), [`tempest_robes`](../armor/tempest-robes.md), [`tempest_shoes`](../armor/tempest-shoes.md), [`tempest_tunic`](../armor/tempest-tunic.md).

## Obtenção de `ars_elemancy:tempest_essence`

| JSON em `data/ars_elemancy/recipe/` | Tipo | Reagente central | Pedestais | Source |
| --- | --- | --- | --- | ---: |
| `tempest_essence.json` | `ars_nouveau:imbuement` | `ars_nouveau:manipulation_essence` | `ars_nouveau:water_essence` + `ars_nouveau:air_essence` | 3000 |

A lista de pedestais é requisito da receita. A retirada efetiva segue a máquina de Ars Nouveau. [Máquina, geometria, custo e recarga de dados](../../ACQUISITION.md).

## Integração e validação

Para investigar custo ou transmutação, correlacionar o ID de receita e o resultado em assemble. A mera consulta de matches não garante entrega nem autoriza crédito. [Limites das três integrações](../../INTEGRATION-RULES.md). O servidor resolve o estado. Na ausência do contrato, manter a integração desativada.

**Teste físico pendente.** Testar centro errado, pedestais incompletos, Source abaixo do preço, interrupção e recarga de datapack. Conferir uma saída e o desconto na máquina.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
