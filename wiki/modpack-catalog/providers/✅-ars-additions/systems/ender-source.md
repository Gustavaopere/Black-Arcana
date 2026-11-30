# Ender Source — `ars_additions:ender_source_jar`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `com.github.jarva.arsadditions.server.storage.EnderSourceData`, `...common.block.tile.EnderSourceJarTile`, `...common.block.EnderSourceJar`, `...common.item.EnderSourceJarItem`
- Suporte: `SourceJarSync`, `SourceJarTile`, `DataComponentRegistry.BLOCK_FILL_CONTENTS`, NBT `owner_uuid`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:ender_source_jar` é um jar de Source com owner, composto por quatro classes com papéis distintos: `EnderSourceJarItem` (item/visual), `EnderSourceJar` (bloco e atribuição de owner), `EnderSourceJarTile` (block entity e sincronização) e `EnderSourceData` (ledger `SavedData` do provedor). Não são quatro identidades independentes: são facetas de um mesmo objeto. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §3; dumps `javap-...EnderSourceData.txt`, `...EnderSourceJarTile.txt`, `...EnderSourceJar.txt`, `...EnderSourceJarItem.txt`; JSON `recipe/apparatus/ender_source_jar.json`.

## 2. Ativação, causalidade e condições

- Colocação: `EnderSourceJar.setPlacedBy` chama a pai e, se houver entidade colocadora (`placer != null`), grava `tile.setOwner(placer.getUUID())` (offsets 43-46). Sem colocador, owner permanece `null`.
- Tile: `tick()` exige `level != null`, servidor, `getGameTime() % 20 == 0`, `registered == false` e `owner != null`; só então sincroniza do ledger e registra a posição (offsets 19-83).
- Aceitação de Source: `canAcceptSource()` e `canAcceptSource(int)` retornam `false` quando `owner == null`; caso contrário delegam ao `SourceJarTile`. `getTooltip` também só chama a pai com owner presente.
- Item no inventário: `inventoryTick` exige servidor e `getGameTime() % 10 == 0` (offsets 8-21).
- `getSource`/`setSource` do tile só tocam o ledger em servidor com owner; fora disso, delegam ao estado local do `SourceJarTile`.

## 3. Efeitos primários e secundários

Efeito observável: todos os jars pertencentes ao mesmo owner passam a refletir um **pool compartilhado de Source** no servidor, em vez de tanques independentes. O tile lê o pool a cada 20 ticks e registra sua posição para sincronização; o item lê o pool a cada 10 ticks e atualiza seu componente visual `BLOCK_FILL_CONTENTS` quando o valor difere. Não há mana, XP, dano, teleporte ou alteração de outros recursos. A mudança do estado local do `SourceJarTile` e a aceitação em jogo dependem do provedor Ars Nouveau e não são afirmadas além do bytecode lido.

## 4. Parâmetros e fórmulas exatas

- Id do `SavedData`: `ender_source_data` (`ldc #130` em `EnderSourceData.getData`).
- Ledger: `HashMap<UUID, Integer> source`; `getSource` usa `computeIfAbsent(uuid, lambda$getSource$0 → 0)` — leitura que **insere** entrada 0 quando ausente (sem `setDirty`); `setSource` só grava (`put` + `setDirty`) e chama `SourceJarSync.updateSourceLevel(server, uuid)` quando o valor difere do atual.
- Chave NBT do owner: `owner_uuid` (`static {}`); gravada via `putUUID`, lida via `getUUID` com `hasUUID`.
- Período do tile: `getGameTime() % 20 == 0` → **20 ticks**; registrado com `SourceJarSync.addPosition(level, worldPosition)`.
- Período do item: `getGameTime() % 10 == 0` → **10 ticks**; componente atualizado é `DataComponentRegistry.BLOCK_FILL_CONTENTS` com `new BlockFillContents(valorCompartilhado)` quando `BlockFillContents.get(stack) != pool`.
- Receita (`recipe/apparatus/ender_source_jar.json`): reagent `ars_nouveau:source_jar`; pedestais 4× `minecraft:ender_pearl` e 4× `minecraft:popped_chorus_fruit`; `sourceCost: 0`; resultado ×1.
- N/A para AOE, tier, custo Source no uso, XP e aprendizagem de spell.

## 5. Grafo técnico e consumidores

`EnderSourceJar.setPlacedBy` → `EnderSourceJarTile.setOwner`; `EnderSourceJarTile.tick` → `EnderSourceData.getSource(server, owner)` → `SourceJarTile.setSource` + `SourceJarSync.addPosition`; `EnderSourceJarItem.inventoryTick` → `EnderSourceData.getSource(server, holderUUID)` → `ItemStack.set(BLOCK_FILL_CONTENTS, ...)`. `EnderSourceData.setSource` → `SourceJarSync.updateSourceLevel`. A cadeia para na fronteira `SourceJarTile`/`SourceJarSync` (capacidade e networking do provedor); não foi perseguida além do necessário ao contrato. `EnderSourceData` não é ledger Black Arcana.

## 6. Autoria, estado e persistência

Owner é o UUID da entidade que colocou o bloco, persistido no block entity como `owner_uuid`. O saldo canônico vive em `EnderSourceData`, um `SavedData` do servidor com id `ender_source_data`, mapa `UUID → Integer`. O `getSource()` do tile chama o ledger e descarta o retorno (`pop`), retornando o valor local do `SourceJarTile` — o contrato afirmado é o acesso ao ledger, não a substituição do retorno local. Múltiplos jars do mesmo owner são views do mesmo pool. Não há ledger paralelo, cooldown próprio, mudança de dimensão relevante nem hook homologado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: owner persistido, pool servidor-side por UUID, períodos 20/10 ticks, chave `ender_source_data` e aceitação recusada sem owner. Um perk não deve espelhar `EnderSourceData` em persistência própria, converter Source em mana/Corruption/Strain/sangue/alma/XP RPG, nem cobrar um segundo custo quando o provedor já alterou o saldo. Qualquer ponte futuro exige contrato de seam verificado; observação de item/bloco não é autoridade para mutação. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: `OWNER_UUID_TAG="owner_uuid"`; `setPlacedBy` com `placer.getUUID()`; `tick` com `% 20`, `!registered`, `owner != null`, `addPosition` e `registered=true`; `canAcceptSource` com guarda de owner; `saveAdditional`/`loadAdditional` com UUID; `EnderSourceData` com id `ender_source_data`, `computeIfAbsent → 0` e `updateSourceLevel` ( guarding valor igual); `inventoryTick` do item com `% 10` e `BLOCK_FILL_CONTENTS`. Receita lida do ZIP com SHA-1 `ce2440b6`. Não verificados: config efetiva, aceitação em jogo de Source, teor de `SourceJarSync` em runtime e QA físico. `provider_universe_closed=false`; demais objetos `systems/` seguem fora deste lote.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §3, `javap -p -s -c` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only do JSON. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ender_source_jar` com item, bloco, tile e `SavedData` no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §3; dumps `EnderSource*` |
| Comportamento | Owner no placement; pool compartilhado; guarda de aceitação sem owner. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §3 |
| Parâmetros e escala | `ender_source_data`, `owner_uuid`, default 0, períodos 20/10 ticks. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Pool por UUID do owner; N/A para AOE, tier e duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | `sourceCost: 0` na aquisição; sem XP, Mastery ou custo de uso. | Esta ficha, seção 4 |
| Integração e autoridade | `SavedData` do provedor + `SourceJarSync`; sem ledger paralelo nem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime, config efetiva e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §1, §3 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
