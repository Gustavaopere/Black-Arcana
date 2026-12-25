# Soulbound — `ars_elemental:soulbound`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Encantamento de `data/ars_elemental/enchantment/soulbound.json` para `#ars_elemental:soulbound_extra`, slot `any`.

## Gatilho e fluxo nativo

`Events.onPlayerDrop` no evento de drops requer jogador, holder, sem FakePlayer e sem keepInventory. Retira da coleção as pilhas com nível positivo e guarda cada uma via `saveOptional`, mais `tagSoulboundDC`, em `PlayerPersisted.tagSoulbound`. `soulboundCurio` estabelece ALWAYS_KEEP para Curios elegíveis.

## Parâmetros e condições

`onPlayerRespawnHW(PlayerEvent.Clone)` em morte usa `parseOptional`, copia as pilhas válidas e tenta ocupar o slot de armadura vazio ou a segunda mão vazia para ShieldItem. O restante passa a `ItemHandlerHelper.giveItemToPlayer` e a chave é removida. Não repetir restauração ou mover Curios em paralelo. Peso 5, bigorna 1, nível máximo 1, custos de seleção 1+10×(nível−1) e 12+15×(nível−1).

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O encantamento é lido da pilha via holder. Distinguir custo de seleção, efeitos no portador e eventos de combate. Sem novo cast ou projétil criado pelo registro. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve testar nível mínimo e máximo, troca de equipamento, morte, holder ausente e duplicidade de eventos.
