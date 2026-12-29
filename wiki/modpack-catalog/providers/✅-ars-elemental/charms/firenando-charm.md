# Firenando Charm — `ars_elemental:firenando_charm`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Ativa a entidade de trabalho `ars_elemental:firenando_entity`. O familiar de vínculo possui [contrato distinto](../familiars/firenando-familiar.md).

## Gatilho e fluxo nativo

`ModItems` registra `FirenandoCharm`. `AbstractSummonCharm.useOn` do host @1–101 retorna SUCCESS no cliente. O servidor consulta a block entity clicada e escolhe `useOnSummonTile` para `SummoningTile` ou `useOnBlock` nos demais casos. `useOnSummonTile` encaminha a `useOnBlock`. Este rejeita jogador nulo, cria `FirenandoEntity` no clique, lê `fromCharmData`, define casa e chama `setOwner` para o jogador, seguido de `Level.addFreshEntity` @90 e SUCCESS @94.

## Parâmetros e condições

O sucesso consome 1 charm salvo jogador com materiais infinitos. O retorno de inserção ou troca de bloco não é o critério de consumo. N/A mana de cast, raio, cooldown e dano próprio, pois o gatilho é um clique no bloco.

`data/ars_elemental/recipe/firenando_charm.json` · `ars_nouveau:enchanting_apparatus`. Centro `minecraft:magma_block`, pedestais 2 × `ars_nouveau:fire_essence` + `minecraft:netherite_scrap` + 2 × `minecraft:nether_brick`. Source de fabricação `0`. `keepNbtOfReagent=false`.

## Estado e interoperabilidade

A pilha carrega `PERSISTENT_FAMILIAR_DATA`, com cor inicial e leitura com fallback. Casa, validade do bloco e inserção são observáveis separados para progressão. Validar no servidor o estado posterior antes de atribuir autoria. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar clique em tile, bloco alternativo, proteção de área, troca de dimensão e reload.
