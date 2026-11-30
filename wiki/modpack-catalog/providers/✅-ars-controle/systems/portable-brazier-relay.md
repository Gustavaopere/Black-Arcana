# Portable Brazier Relay — `ars_controle:portable_brazier_relay`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Controle** (`ars_controle`)
- Versão: `1.21.1-1.6.16` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_controle-1.21.1-1.6.16.jar`, 313828 bytes, SHA-1 `795567371450debec83fe634fd0114c295f7da5a`, SHA-256 `595990B532B7E8CF23A5897C39EDCDD9ADD52F208BE9517FF7304E3B35361441`
- Classes: `dev.qther.ars_controle.item.PortableBrazierRelayItem`, `...PortableBrazierRelayItem$PortableBrazierRelayData`, mixins `RitualBrazierTileMixin`, `AbstractRitualMixin`, `AbstractRitualInvoker`, `RitualEventQueueMixin`, `...registry.ACRegistry$Attachments`
- Proveniência histórica preservada: `Vonr/Ars-Controle@ecbb83ba512bc9ca7a025556fb9c62dbd32b6430` (fonte 1.6.15; divergência resolvida, prova atual é bytecode 1.6.16)
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_controle:portable_brazier_relay` é um item (sem BlockEntityType — §2.1) com data component `ars_controle:portable_brazier`. `PortableBrazierRelayData` guarda `Optional<GlobalPos> pos`, `Optional<UUID> uuid` e `String ritualName`, com `CODEC`/`STREAM_CODEC` (persistente e sincronizado). O brazier associado recebe attachments `relay_uuid`/`association`. Identidade única; rituais e mixins são superfícies de contexto, não objetos independentes. Evidência: [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §7; `recipe/portable_brazier_relay.json`.

## 2. Ativação, causalidade e condições

`useOn(UseOnContext)` @151+ associa o relay a um `RitualBrazierTile`. `getBrazier(Entity, ItemStack)` `(Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)L...RitualBrazierTile;` filtra fail-closed: pos/uuid vazios → `null` @5–25; dimensão inválida → erro `invalid_dimension` e remove componente @57–81; **`ServerLevel.isLoaded(pos)` @84–89 → se falso, `null` @92–93 sem addRegionTicket**; BlockEntity deve ser `RitualBrazierTile` @103–121; `relay_uuid` deve casar @155–183; `canRelay` @196–204. `canRelay(AbstractRitual)` `(L...AbstractRitual;)Z` rejeita `ConjureBiomeRitual` @1–4, `StructureRitual` @8–11, `FeaturePlacementRitual` @15–18, ausência de mapeamento `RitualRegistry.getRitualItemMap()` @23–44 e tag `RITUAL_BLACKLIST` @45–69. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §7.

## 3. Efeitos primários e secundários

Efeito observável: o **mesmo** ritual Ars continua tickando enquanto o item é carregado. `RitualBrazierTileMixin.tryTick(AbstractRitual, RitualBrazierTile, Operation<Void>)` intercepta o tick normal do brazier; `AbstractRitualMixin` fornece `getWorld()`/`getPos()` do jogador associado; `RitualEventQueueMixin` exclui o brazier físico e reinsere o ritual pelo mapa de relay; o `inventoryTick` do item invoca `AbstractRitualInvoker.invokeTick()` @391. Não há segundo objeto de ritual — é recontextualização causal. A aceitação do efeito do ritual pertence ao Ars e não é afirmada aqui. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §7.

## 4. Parâmetros e fórmulas exatas

- Cache de descoberta: `getRelayedRituals()` atualiza no máximo a cada `LAST_UPDATE + 60` ticks @15–25, varrendo jogadores online e o inventário principal; `clearCache()` em server stop. Um ritual é mapeado para um jogador.
- Recarga: item `inventoryTick` invoca `invokeTick()` a cada tick servidor válido @391 após alvo validado/cacheado.
- Filtro: `NO FORCE LOAD` no caminho auditado (`isLoaded` @84–89 → `null`, sem ticket).
- Aquisição (`recipe/portable_brazier_relay.json`): apparatus, reagente `ars_nouveau:brazier_relay`, 2× `c:ender_pearls`, 2× `popped_chorus_fruit`, 2× `ars_nouveau:manipulation_essence`, 1× `minecraft:nether_star`, 1× `ars_nouveau:wilden_tribute`, `sourceCost: 0`.
- N/A para AOE/duração próprias; o tick é do ritual original.

## 5. Grafo técnico e consumidores

`IWandable`/`useOn` → `PortableBrazierRelayData` (pos/uuid/ritualName) → `getBrazier` (dimensão, `isLoaded`, tipo, uuid, `canRelay`) → mixins (`RitualBrazierTileMixin` supressão, `AbstractRitualMixin` getWorld/getPos, `RitualEventQueueMixin`) → `AbstractRitualInvoker.invokeTick()` via `inventoryTick`. A cadeia para no ritual Ars; o efeito do ritual é do host. Sem consumidor Black Arcana na main. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §7.

## 6. Autoria, estado e persistência

Owner é o jogador associado (`Player` no mapa `ritual -> player`). Estado em data component do item (`CODEC`/`STREAM_CODEC`) e attachments `relay_uuid`/`association` no brazier; `PacketSyncAssociation` sincroniza clientes que rastreiam o chunk. Cache em memória (`rituals`, `LAST_UPDATE`), limpo em server stop — não persistente. Sem ledger paralelo, cooldown próprio ou hook homologado. `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`.

## 7. Interoperabilidade e design de perks

Pontos observáveis: item/component, associação, blacklist de rituais, `isLoaded` (no force-load), supressão de duplo tick, substituição de getWorld/getPos, refresh de 60 ticks. Um perk não deve: duplicar o ritual/cast, conceder Mastery/Danger/proc extra pelo movimento, duplicar saque de Source/inventário, herdar force-load (inexistente) nem aplicar a substituição de mundo/posição a `WorldEffectPolicy` de rituais Black Arcana. `mutation=NO_MUTATION` (fail-closed).

## 8. Validação e pendências

Segunda leitura confirmou no bytecode `1.6.16`: `getRelayedRituals` @21–109 (`+60` @31), `canRelay` @700–734 (três classes + mapa + tag), `getBrazier` @558–699 (`isLoaded` @86–93, sem ticket), mixins `RitualBrazierTileMixin.tryTick`/`AbstractRitualMixin`/`RitualEventQueueMixin`, `invokeTick()` @391 e attachments. Receita lida do ZIP com SHA-1 `7955673`. Não verificados: rituais permitidos em movimento/mudança de dimensão, unlink/logout/death/drop, origem única de Source/inventário, duplo tick com Ars 5.13.1 runtime e tags após datapack reload. `provider_universe_closed=false`; recorte `systems/` fecha 6/6 sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-30): [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2, §7, `javap -p -s -c -constants` no JAR SHA-1 `795567371450debec83fe634fd0114c295f7da5a` e JSON lido do ZIP. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `portable_brazier_relay`, data component e mixins no JAR SHA-exato. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §7 |
| Comportamento | Mesmo ritual recontextualizado; supressão de duplo tick; `isLoaded` sem ticket. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §7 |
| Parâmetros e escala | Cache `+60` ticks; blacklist de 3 rituais + tag + mapa; no force-load. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §7 |
| Alvo, área, duração | `GlobalPos`/UUID do brazier; N/A para AOE/duração próprias. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | `sourceCost: 0` na aquisição; sem custo extra, XP ou Mastery no item. | Esta ficha, seção 4 |
| Integração e autoridade | Ars detém ritual/Source; sem hook homologado nem force-load. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §1, §7 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
