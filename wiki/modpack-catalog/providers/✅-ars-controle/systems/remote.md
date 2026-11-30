# Remote — `ars_controle:remote`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Controle** (`ars_controle`)
- Versão: `1.21.1-1.6.16` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_controle-1.21.1-1.6.16.jar`, 313828 bytes, SHA-1 `795567371450debec83fe634fd0114c295f7da5a`, SHA-256 `595990B532B7E8CF23A5897C39EDCDD9ADD52F208BE9517FF7304E3B35361441`
- Classes: `dev.qther.ars_controle.item.RemoteItem`, `...RemoteItem$RemoteData`, `...LockModeSlot`, `...SelectionModeSlot`, `...packets.serverbound.PacketClearRemote`, `...PacketSetRemoteLockMode`, `...PacketSetRemoteSelectionMode`, `...packets.ACNetworking`
- Proveniência histórica preservada: `Vonr/Ars-Controle@ecbb83ba512bc9ca7a025556fb9c62dbd32b6430` (fonte 1.6.15; divergência resolvida, prova atual é bytecode 1.6.16)
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_controle:remote` é um item (sem BlockEntityType — §2.1) com data component `ars_controle:remote_data`. `RemoteData` guarda `Optional<GlobalPos> block`, `Optional<UUID> entity`, `boolean lockedFirst`, `boolean multiple`, `Optional<GlobalPos> firstCorner` e `Component targetName`, com `CODEC`/`STREAM_CODEC` (persistente e sincronizado). Identidade única; os três packets e os enums são controle/estado, não objetos independentes. Evidência: [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §8; `recipe/remote.json`.

## 2. Ativação, causalidade e condições

`useOn(UseOnContext)` `(Lnet/minecraft/world/item/context/UseOnContext;)Lnet/minecraft/world/InteractionResult;` posta `BlockEvent.BreakEvent` @69–79 (falha se veto) e resolve dimensão via `Cached.getLevelByKey`; `interactLivingEntity` @671+. Modo múltiplo itera `BlockPos.betweenClosed(first, second)` @381/@667/@982/@1268 — **sem checagem explícita de volume/range nesses paths**. `ACNetworking` registra três packets client→server; cada handler obtém `ServerPlayer.getMainHandItem()` e só muta se o stack for o Remote (`ACRegistry$Items.REMOTE`) — clear não carrega coordenadas; mode packets carregam só enums. Nenhum packet autoriza coordenadas/entidades arbitrárias. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §8.

## 3. Efeitos primários e secundários

Efeito observável: ferramenta persistente de configuração que vincula alvo memorizado ao endpoint `IWandable` recém-interacionado, segundo modo first/last. `empty()` @52–64: sem alvo, `lockedFirst=true`, `multiple=false`, sem first corner e nome vazio. `cleared()` @221 remove alvos preservando modos; `withLockingMode`/`withSelectionMode` trocam apenas o enum. Em modo múltiplo, `betweenClosed` invoca callbacks wandable em cada posição elegível. A aceitação dos callbacks em jogo não é afirmada. **Tamanho de seleção múltipla é `NÃO LIMITADO NO CAMINHO AUDITADO / QA DE SEGURANÇA EM RUNTIME REQUIRED`.** [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §8.

## 4. Parâmetros e fórmulas exatas

- Defaults (`RemoteData.empty()`): `lockedFirst=true` (`iconst_1` @59), `multiple=false` (`iconst_0` @60), `Optional.empty()` para block/entity/firstCorner, `Component.empty()` @62.
- Highlight: `inventoryTick(ItemStack, Level, Entity, int, boolean)` `(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/Entity;IZ)V` — somente servidor e `getGameTime() % 5L == 0` @23–33; envia `HighlightAreaPacket(lista, 10)` via `Networking.sendToPlayerClient` para `IDimensionalHighlighter` @163–202 ou `IWandable` @208–248. É feedback de seleção, não autoridade.
- Iteração `betweenClosed` em quatro callsites @381/@667/@982/@1268 sem limite de volume observado.
- Aquisição (`recipe/remote.json`): apparatus, reagente `ars_nouveau:dominion_wand`, 4× `c:ender_pearls`, 4× `popped_chorus_fruit`, `sourceCost: 0`.
- N/A para custo de uso, duração e AOE próprias (a seleção múltipla é ferramenta de config, não área de efeito homologada).

## 5. Grafo técnico e consumidores

Packets servidor (`PacketClearRemote`, `PacketSetRemoteLockMode`, `PacketSetRemoteSelectionMode`) → `RemoteData` (componente) → `useOn`/`interactLivingEntity` (`BreakEvent`, dimensão, `betweenClosed`) → callbacks `IWandable` → highlight `HighlightAreaPacket`. A cadeia para nos callbacks do provedor; o efeito final pertence ao alvo. Sem consumidor Black Arcana na main. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §8.

## 6. Autoria, estado e persistência

Owner é o portador do item. Estado integral em `RemoteData` via data component (`CODEC`/`STREAM_CODEC`) — persistente e sincronizado; os packets de controle não carregam estado arbitrário, apenas enums/clear. Sem ledger paralelo, cooldown próprio, SavedData ou hook homologado. `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`.

## 7. Interoperabilidade e design de perks

Pontos observáveis: item/componente, alvos `GlobalPos`/UUID, modos first/last e single/multiple, `betweenClosed`, três packets com autoridade servidor-side, highlight 5-tick. Um perk não deve: importar `GlobalPos`/UUID do Remote como alvo Black Arcana válido, duplicar callbacks/transferências, copiar a iteração de seleção múltipla como implementação de área, tratar os packets de UI como autorização de coordenadas nem homologar hook mutador. `mutation=NO_MUTATION` (fail-closed).

## 8. Validação e pendências

Segunda leitura confirmou no bytecode `1.6.16`: `RemoteData` campos e `empty()` @52–64, `cleared()` @221, `BreakEvent` @69–79, quatro `betweenClosed` @381/@667/@982/@1268, `inventoryTick` `getGameTime() % 5L` @23–33 e `HighlightAreaPacket(...,10)` @176/@197/@223/@243, três packets com `getMainHandItem`/`instanceof REMOTE`. Receita lida do ZIP com SHA-1 `7955673`. Não verificados: caixas extremas de seleção múltipla e limites práticos, alvos obsoletos após unload/death/restart, claim/protection nos endpoints, estado após inventory moves/relog e presença de CC (não há periférico para Remote). `provider_universe_closed=false`; recorte `systems/` fecha 6/6 sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-30): [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2, §8, `javap -p -s -c -constants` no JAR SHA-1 `795567371450debec83fe634fd0114c295f7da5a` e JSON lido do ZIP. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `remote`, data component `remote_data` e três packets no JAR SHA-exato. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §8 |
| Comportamento | Configuração persistente; callbacks wandable; packets revalidam main-hand no servidor. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §8 |
| Parâmetros e escala | `lockedFirst=true`, `multiple=false`; highlight a cada 5 ticks; `betweenClosed` sem limite auditable. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §8 |
| Alvo, área, duração | `GlobalPos`/UUID; entre esquinas via `betweenClosed`; N/A para duração. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | `sourceCost: 0` na aquisição; sem custo de uso, XP ou Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Autoridade nos packets servidor-side; callbacks do provedor; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §1, §8 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
