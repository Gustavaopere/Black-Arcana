# Explorer's Warp Scroll — `ars_additions:exploration_warp_scroll`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classe: `com.github.jarva.arsadditions.common.item.ExplorationWarpScroll`; suporte: `ExplorationScrollFunction`, `ExplorationScrollData`, `LocateUtil`, `AsyncLocator`, `TeleportUtil`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ExplorationWarpScroll` tem `stacksTo(1)` e `Rarity.EPIC` (offsets 3-15) e é uma identidade de item distinta de `NexusWarpScroll`. O loot function `ars_additions:exploration_scroll` é o único loot function do JAR e retorna `AddonLootItemFunctionsRegistry.EXPLORATION_SCROLL_TYPE` em `getType()` (offsets 32-38). `jar tf` e leitura direta do ZIP confirmam o recurso `data/ars_additions/loot_table/chests/ruined_portal.json`, cuja função é `ars_additions:exploration_scroll`. Evidência: [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §4.

## 2. Ativação, causalidade e condições

Quando o scroll já contém `WarpScrollData` válido, o uso normal delega ao `TeleportUtil` do provider, que resolve dimensão e helper de portal Ars e consome o item. Quando não há destino válido, `LocateUtil.locateFromStack` inicia lookups assíncronos; `inventoryTick` e `onEntityItemUpdate` resolvem lookups pendentes em `ServerLevel` (offsets 25-43 e 115-135 do dump do item).

`LocateUtil.holderFromTag` usa `registry.getTag(tag).orElseThrow()`: tag ausente gera exceção em vez de destino inventado. `LocateUtil.locateFromStack` usa `holderFromTag(DEFAULT_DESTINATION)`, `pos().orElse(Vec3)` e os literais `50`/`true` (offsets 152-180). Falha de lookup remove o estado pendente e reporta falha via chaves `tooltip.ars_additions.exploration_warp_scroll.failed`/`located` (offsets 88-102).

## 3. Efeitos primários e secundários

Loot function: o método protegido `run` (chamado por `LootItemFunction.apply` do vanilla; offsets 60-97) chama `saveData`, que grava `ExplorationScrollData(destination, pos, searchRadius, skipKnownStructures)` no componente (offsets 99-117), e então chama `LocateUtil.locateWithState`. `ruined_portal.json` gera 1 scroll, 1–4 Codex Entries e 4–64 Sourcestone (`set_count uniform`).

Dropped-item: dentro da tag `ars_additions:ruined_portals` e com `WarpScrollData.isValid()`, `trySpawnPortal(..., "Explorer's Warp Portal")` é tentado; há recompensas `FIND_RUINED_PORTAL`/`CREATE_RUINED_PORTAL` a players num raio de `10` e `TeleportUtil.createTeleportDecoration` (offsets 78-179). São tentativas registradas no bytecode; aceitação em execução não é afirmada.

## 4. Parâmetros e fórmulas exatas

- `ExplorationScrollData.DEFAULT_DESTINATION = ars_additions:on_explorer_warp_scroll`; `DEFAULT_SEARCH_RADIUS = 50`; `DEFAULT_SKIP_EXISTING = true`; codec: `structure`, `pos`, `search_radius`, `skip_existing_chunks`.
- `ExplorationScrollFunction` codec: `conditions` (lista vazia), `structure` opcional, `search_radius` default `50`, `skip_existing_chunks` default `true` (offsets 119-154).
- **Divergência de recurso:** `ruined_portal.json` serializa `tag: "ars_additions:on_explorer_warp_scroll"` e `search_radius: 100`; o codec declara `structure`, não `tag`. `100` é consumido pelo loot function ao gerar o item, mas `locateFromStack` usa `50`/`true` hardcoded e ignora `structure()/searchRadius()/skipKnownStructures()`.
- Cache de lookups: `maximumSize(5)`, `expireAfterWrite(Duration.ofMinutes(5))` (`LocateUtil` offsets 604-613). `ServerConfig.locator.threads` default `1`, faixa `1–2147483647`, `worldRestart()`.
- `setScrollData` grava `WarpScrollData(Optional.of(pos), level.dimension().location().toString(), Vec2.ZERO, true)` (offsets 214-232 e lambda offsets 421-434). N/A para dano próprio; o custo é 1 item consumido quando a teleportação/settlement aceita.

## 5. Grafo técnico e consumidores

`ruined_portal.json` → `ars_additions:exploration_scroll` → `ExplorationScrollFunction.run`/`saveData` → `EXPLORATION_SCROLL_DATA` → `LocateUtil.locateWithState` → `AsyncLocator`/`LocateUtil$LocateState` → `setScrollData` → `WARP_SCROLL` → `TeleportUtil`. Consumidores: `ExplorationWarpScroll.inventoryTick/onEntityItemUpdate`, `TeleportUtil`, advancements do provider. Bytecode de `TeleportUtil` e `AsyncLocator` foi lido; detalhes de networking, renderização e persistência além da fronteira de destino não foram perseguidos.

## 6. Autoria, estado e persistência

Owner é o jogador/portador; alvo é a estrutura localizada e, depois, o destino de warp. Estado: `structure_lookup_data` (UUID pendente), cache Guava em memória, `EXPLORATION_SCROLL_DATA` e `WARP_SCROLL` no `ItemStack`. `GlobalPos`/dimensão ficam no dado de warp. Não há ledger Black Arcana nem persistência própria documentada além dos componentes do item; projeto N/A, mudança de dimensão é resolvida pelo dado de warp.

## 7. Interoperabilidade e design de perks

Pontos observáveis: tag de destino, raio efetivo `50` na reutilização, `100` serializado no loot, cache `5/5 min`, `threads=1` com restart, consumação condicional. O uso de APIs de localização de estruturas pode inspecionar dados fora de chunks carregados; isso não deve ser importado como autoridade de busca de destino do Black Arcana. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou `bipush 50`/`iconst_1` em `locateFromStack`, `ldc2_w 5` + `Duration.ofMinutes(5)` no cache, `tag` no JSON versus `structure` no codec, `1.0–4.0`/`4.0–64.0` nos `set_count` e `trySpawnPortal` no dropped-item. Caminho efetivo de teleport em multiplayer, geração de chunks pela busca e criação de portal em mundo: `NÃO VERIFICADOS`. `provider_universe_closed=false`; sistemas de portal/nexus permanecem fora deste lote.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md), `javap -p -s -c`, `jar tf` e leitura read-only dos JSONs no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`. Sem QA física, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; a divergência `tag`/`structure` é documentada como limite, não como comportamento efetivo presumido.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:exploration_warp_scroll`, loot function único registrado. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §4 |
| Comportamento | Lookup assíncrono, resolução pendente, set de WarpScrollData, portal em ruínas. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §4 |
| Parâmetros e escala | `50`/`true` na reutilização, `100` no JSON, cache `5`/`5 min`, `threads=1`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §4 |
| Alvo, área, duração | Destino de estrutura/tag; N/A para AOE; expiry de cache em minutos. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Consumo de 1 item no settlement aceito; sem XP/Mastery. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §4 |
| Integração e autoridade | Provider-owned; sem espelho de cache/teleport; nenhum hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime/QA pendentes; divergência registrada. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §1, §4 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
