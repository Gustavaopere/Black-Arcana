# Handy Haversack — `ars_additions:handy_haversack`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `com.github.jarva.arsadditions.common.item.HandyHaversack`, `...common.item.data.HaversackData`
- Suporte: `FilterableItemHandler`, `FilterSet.forPosition`, `InventoryManager`, `Capabilities.ItemHandler.BLOCK`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:handy_haversack` é um item de transporte com estado próprio em `HaversackData`: `GlobalPos pos`, `Direction side`, `Boolean active`, `List<ItemStack> items` e `Boolean loaded`, com `Codec`/`StreamCodec` e métodos de transformação imutável (`toggle`, `toggleLoaded`, `add`, `remove`, `write`). É uma identidade única; o contêiner remoto é apenas o alvo do binding, não uma segunda identidade. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §4; dumps `javap-com.github.jarva.arsadditions.common.item.HandyHaversack.txt` e `javap-...HaversackData.txt`; JSONs `recipe/handy_haversack.json` e `recipe/clear_handy_haversack.json`.

## 2. Ativação, causalidade e condições

- Binding (`useOn`): exige shift (`isSecondaryUseActive() == true`); sem shift retorna `PASS` (offsets 0-10). No cliente retorna `CONSUME` sem gravar estado (11-24). No servidor, exige `BlockEntity` no bloco clicado e capacidade `Capabilities.ItemHandler.BLOCK` resolvível (25-66).
- Gravado: `new HaversackData(new GlobalPos(level.dimension(), clickedPos), context.getClickedFace(), true, ...)` — `side` é a face clicada e `active = iconst_1` (offsets 69-98).
- Resolução do handler (`HaversackData.getItemHandler(Player)`) falha fechado, em ordem: `player.getServer() == null`; `server.getLevel(pos.dimension()) == null`; `!level.isLoaded(pos.pos())`; `level.getBlockEntity(pos.pos()) == null`. Qualquer guarda falha → `null` (offsets 0-64).
- `transportItem`: jogador criativo, ausência de `HaversackData` ou handler `null` → retorna `true` sem transferência (offsets 0-49).
- Observação: `inventoryTick` exige servidor e `getGameTime() % 10 == 0`.

## 3. Efeitos primários e secundários

Efeito observável: quando ativo e com destino carregado, itens correspondentes ao filtro podem ser inseridos no contêiner vinculado por `InventoryManager(List.of(handler)).insertStack(stack.copy())`, com o remainder devolvido ao `Consumer`. A decisão final de inserção pertence ao provedor (`FilterableItemHandler`/`InventoryManager`). O tick apenas registra mudanças do estado `loaded` (a cada 10 ticks) — não force-load, não move itens. Não há mana, Source, XP, dano ou teleporte. A aceitação efetiva da inserção em jogo não é afirmada.

## 4. Parâmetros e fórmulas exatas

- Estado serializado: `pos: GlobalPos`, `side: Direction`, `active: Boolean`, `items: List<ItemStack>`, `loaded: Boolean`; leituras `pos()`, `side()`, `active()`, `items()`, `loaded()`, `containsStack(stack)`, `fromItemStack(stack): Optional<HaversackData>`.
- Binding: `active=true` (`iconst_1`), `side = clickedFace`, `pos.dimension() = level.dimension()`, `pos.pos() = clickedPos`.
- Handler: `new FilterableItemHandler(level.getCapability(Capabilities.ItemHandler.BLOCK, pos.pos(), side), FilterSet.forPosition(level, pos.pos()))` (offsets 65-104).
- Transferência: `new InventoryManager(List.of(handler)).insertStack(stack.copy())` → remainder ao `Consumer`; retorno `true` (offsets 50-85).
- `lambda$inventoryTick$0`: `loaded = serverLevel.isLoaded(pos.pos())`; se `data.loaded().booleanValue() != loaded`, chama `data.toggleLoaded()` e regrava no stack. Período: `getGameTime() % 10 == 0` → **10 ticks**.
- Tooltip: chave `tooltip.ars_additions.handy_haversack.instructions` quando Shift está pressionado (`TooltipFlag.hasShiftDown()`).
- Receita (`recipe/handy_haversack.json`): `minecraft:crafting_shaped`, padrão `sgs`/`mem`/`mmm`, `s=string`, `g=gold_ingot`, `m=purple_wool`, `e=ender_pearl`, resultado ×1. `recipe/clear_handy_haversack.json`: shapeless do próprio item → próprio item ×1.
- N/A para AOE, duração, tier, custo Source no uso, XP e aprendizagem de spell.

## 5. Grafo técnico e consumidores

`useOn` (shift + servidor + `IItemHandler`) → `HaversackData(...)` gravado no stack → `writeStack`/`onScribe` (filtros, via caminhos do provedor). `entityPickup`/`tryStoreStack` → `HandyHaversack.transportItem` → `HaversackData.getItemHandler(player)` → `InventoryManager.insertStack` → capacidade do contêiner. `inventoryTick` → `lambda$inventoryTick$0` → `toggleLoaded()` + regravação. A cadeia para no `FilterableItemHandler`/`InventoryManager`; filtros internos e networking além do necessário ao contrato não foram perseguidos.

## 6. Autoria, estado e persistência

Owner é o portador; alvo é o `GlobalPos` com face. Estado: `HaversackData` no `ItemStack` via componente do provedor, serializado por `Codec`/`StreamCodec` (o campo `loaded` é cache do estado de carregamento, não uma promessa de force-load). Não há ledger paralelo, cooldown próprio, contador independente nem hook homologado. A mudança de dimensão é resolvida pela guarda `getLevel(pos.dimension())`, resultando em handler `null` — não é erro de estado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: presença/ausência de `HaversackData`, `active`, `side`, lista de filtros, `loaded`, `GlobalPos`, receitas e o fato de `getItemHandler` falhar fechado sem servidor/dimensão/chunk carregado/capacidade. Um perk não deve executar um segundo caminho de transferência de pickup, inferir armazenamento remoto bem-sucedido a partir de estado cliente, nem forçar carregamento do destino para fazer o recurso do provedor funcionar. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: `useOn` com shift/`PASS`/cliente `CONSUME`/exigência de `BlockEntity` e capacidade; `new HaversackData(GlobalPos, clickedFace, true, ...)`; as quatro guardas fail-closed de `getItemHandler` e o `FilterableItemHandler`/`FilterSet.forPosition`; `transportItem` com os três retornos antecipados e `insertStack(stack.copy())`; `inventoryTick` com `% 10` e `lambda$inventoryTick$0` comparando `loaded()` com `isLoaded`; tooltip com Shift; e as duas receitas lidas do ZIP com SHA-1 `ce2440b6`. Não verificados: aceitação da inserção em execução, conteúdo de `FilterSet`, efeito de `writeStack`/`onScribe` em jogo e QA físico. `provider_universe_closed=false`; demais objetos `systems/` seguem fora deste lote.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §4, `javap -p -s -c` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only dos JSONs. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:handy_haversack` com `HaversackData` no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §4; dumps `HandyHaversack`/`HaversackData` |
| Comportamento | Binding por shift+capacidade; transferência via `InventoryManager`; tick só registra `loaded`. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §4 |
| Parâmetros e escala | `active=true`, `side=clickedFace`, quatro guardas fail-closed, período 10 ticks. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §4 |
| Alvo, área, duração | `GlobalPos`+face; N/A para AOE e duração; sem force-load. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | N/A: sem Source, XP, Mastery; receitas shaped e shapeless. | Esta ficha, seção 4 |
| Integração e autoridade | Provedor é dono do binding/filtro/inserção; sem ledger paralelo nem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime, inserção efetiva e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §1, §4 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

## Consumidor em Ars Nouveau 5.14.0

`HandyHaversack.transportItem` @64–85 passa uma cópia ao gerenciador, entrega a sobra ao callback e retorna verdadeiro nesse caminho. `InventoryManager.insertStack` @2–9 em 5.14.0 chama `insertStackWithReference(stack,false)` e lê `getRemainder()`. Conferir espaço parcial e destino cheio pelo remanescente, sem creditar o tamanho inicial pelo retorno booleano.

[Conferência do JAR 21.3.0 e do host Ars Nouveau 5.14.0](../HOST-GLYPH-IDS-EXACT-5.14.0.md). `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
