# Warp Index / Stabilized Warp Index / Warp Nexus

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / AQUISIÇÃO PARCIAL (NEXUS NÃO PROVADA) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `...common.item.curios.WarpIndex`, `...common.item.curios.StabilizedWarpIndex`, `...common.block.WarpNexus`, `...common.block.tile.WarpNexusTile`, `...setup.networking.TeleportNexusPacket`, `...setup.registry.AddonAttachmentRegistry`
- Suporte: `WarpBindData`, `WARP_NEXUS_INVENTORY` (ItemStackHandler 9 slots), `WARP_SCROLL`/`WarpScrollData`, `SourceUtil.takeSourceMultiple`, `TeleportUtil.teleport`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Três identidades com comportamento próprio, não aliases: `ars_additions:warp_index` (acesso remoto a lectern na mesma dimensão), `ars_additions:stabilized_warp_index` (subclasse que remove a checagem de dimensão) e `ars_additions:warp_nexus` (superfície de teleporte com custo de Source opcional). Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §9; dumps `javap-com.github.jarva.arsadditions.common.item.curios.WarpIndex.txt`, `...StabilizedWarpIndex.txt`, `javap-com.github.jarva.arsadditions.setup.networking.TeleportNexusPacket.txt`, `javap-com.github.jarva.arsadditions.setup.registry.AddonAttachmentRegistry.txt`.

## 2. Ativação, causalidade e condições

- `WarpIndex.activateTerminal`: lê `WarpBindData.fromItemStack`; falha fechado se `Optional.isEmpty()`, se a dimensão vinculada não existe, se `level.isLoaded(pos)` é falso (offsets 154-161, mensagem `out_of_range`) ou se o bloco não é mais o lectern esperado. `canActivate` base exige `WarpBindData.isIn(level.dimension())` — **mesma dimensão** (`lambda$canActivate$1`, offsets 314-321).
- `StabilizedWarpIndex.canActivate` é `iconst_1; ireturn` (offsets 10-14): remove somente a checagem de dimensão; **não** remove `isLoaded`/bloco válido em `activateTerminal`.
- `TeleportNexusPacket.lambda$handleData$0` (via `enqueueWork`) valida em ordem: (1) `instanceof ServerPlayer` senão `return` (offsets 0-22); (2) `WarpNexusTile.getWarpNexus(level, pos).orElse(null) != null` (offsets 23-48); (3) `player.blockPosition().distToCenterSqr(pos) <= Attributes.BLOCK_INTERACTION_RANGE²` (`Math.pow`, offsets 49-97); (4) `index >= 0 && index < handler.getSlots()` (offsets 98-129); (5) lê `WARP_SCROLL` do slot selecionado; (6) aplica custo/teleporte.

## 3. Efeitos primários e secundários

- Warp Index / Stabilized: ativação remota de um Crafting/Storage Lectern vinculado — não é spell cast e não consome Source/mana declarados.
- Warp Nexus: teleporte do jogador para o destino do Warp Scroll, com Source opcional. Se `WarpNexus.REQUIRES_SOURCE == true`, `SourceUtil.takeSourceMultiple(pos, serverLevel, 5, 1000)` (offsets 182-197) e o teleporte só ocorre se a operação retorna não-nulo, senão mensagem `nomana`; se `false`, teleporta direto. O `TeleportUtil.teleport` é a fronteira funcional.
- Não há XP, dano, inventário alterado além da attachment de scrolls nem cooldown próprio declarado nestas classes. A aceitação em jogo do teleporte não é afirmada.

## 4. Parâmetros e fórmulas exatas

- Attachment `WARP_NEXUS_INVENTORY`: `AddonAttachmentRegistry.lambda$static$2` cria `new ItemStackHandler(9)` (`bipush 9`, offsets 61-67) — **9 slots** no jogador.
- Alcance do Nexus: `distToCenterSqr <= (valor de BLOCK_INTERACTION_RANGE)^2` (distância central, `Math.pow(range, 2)`).
- Custo: `SourceUtil.takeSourceMultiple(pos, level, 5, 1000)` — raio **5** e **1000 Source**, executado no **packet**, não em `WarpNexusTile` (correção de atribuição).
- Receitas no ZIP: `recipe/apparatus/warp_index.json` — reagent `ars_nouveau:mundane_belt`, pedestais `ars_nouveau:enchanters_eye`, `ars_nouveau:scryers_crystal`, `ars_nouveau:starbuncle_charm`, `ars_nouveau:bookwyrm_charm`, `sourceCost: 0`. **Correção:** o pedestal é `ars_nouveau:enchanters_eye`, não "Scry Caster". `recipe/apparatus/stabilized_warp_index.json` — reagent `ars_additions:warp_index`, pedestais `minecraft:netherite_ingot`, `minecraft:nether_star`, `minecraft:ender_chest`, `sourceCost: 0`.
- `WarpNexusTile.tick` (offsets 75-113): somente metade `LOWER`, `getGameTime() % 10 == 0`, `getNearestPlayer(..., 5.0d, false)` para o flag visual `hasNearbyPlayer` — 5 blocos é detecção de presença, não raio de custo.
- Aquisição do Warp Nexus: **sem recipe** no ZIP 21.3.0 (somente assets e `loot_table/blocks/warp_nexus.json`) — `UNPROVEN`, não inventada.
- N/A para AOE, duração e XP de spell.

## 5. Grafo técnico e consumidores

- Warp Index: `use`/`useOn` → `WarpBindData` → `canActivate` (dimensão) → `activateTerminal` (binding, dimensão, `isLoaded`, bloco) → lectern do provedor.
- Nexus: `TeleportNexusPacket` → validações servidor → `WARP_NEXUS_INVENTORY[index]` → `WARP_SCROLL` → (`REQUIRES_SOURCE` → `SourceUtil.takeSourceMultiple`) → `TeleportUtil.teleport`. A cadeia para no `TeleportUtil` e no lectern; destinos/force-loading além disso não são assumidos.

## 6. Autoria, estado e persistência

Owner é o portador: binding em `WarpBindData` no item; scrolls na attachment `warp_nexus_inventory` (9 slots) do jogador; estado do bloco em `WarpNexusTile` (flag visual + `HALF`/`REQUIRES_SOURCE` do block state). Não há ledger paralelo, cooldown próprio, SavedData novo nem hook homologado. Estruturas geradas podem definir `requires_source=false` via processor de worldgen; isso é state do bloco, não config global.

## 7. Interoperabilidade e design de perks

Pontos observáveis: binding e checagem de dimensão, `StabilizedWarpIndex` (sem checagem de dimensão), 9 slots, as validações do packet, o custo 5/1000 e as duas receitas. Um perk não deve tratar acesso remoto como spell cast, não deve replayar teleporte nem cobrar mana/Source/cooldown adicional, e não deve usar a existência de um ritual de force-load do provedor como permissão para force-load. Deslocamento Black Arcana independente continua sujeito às regras canônicas de destino já carregado e seguro. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: `canActivate` base via `isIn(dimension())` e `StabilizedWarpIndex.canActivate → true`; `activateTerminal` com `isLoaded`; as seis validações do packet; `ItemStackHandler(9)`; `SourceUtil.takeSourceMultiple(..., 5, 1000)` no packet (corrigindo atribuição anterior); pedestal `enchanters_eye` nas receitas (corrigindo "Scry Caster"); ausência de recipe do Nexus. Não verificados: aceitação em jogo do teleporte, config efetiva, teor de `TeleportUtil` e QA físico. `provider_universe_closed=false`; o recorte observado `systems/` fecha em 11/11 neste lote, sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §9, `javap -p -s -c -constants` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only dos JSONs. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não certifica aquisição do Nexus.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Três ids com classes/packets distintos no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §9; dumps `WarpIndex`/`TeleportNexusPacket` |
| Comportamento | Binding fail-closed; Stability sem checagem de dimensão; packet valida teleporte. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §9 |
| Parâmetros e escala | 9 slots; alcance por atributo; Source raio 5 / 1000; `sourceCost: 0`. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §9 |
| Alvo, área, duração | Lectern vinculado / block state do Nexus; N/A para AOE e duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | 1000 Source opcional no Nexus; sem XP; Nexus sem recipe. | Esta ficha, seção 4 |
| Integração e autoridade | Provedor é dono do teleporte e do custo; sem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §1, §9 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

## Consumidor em Ars Nouveau 5.14.0

`WarpNexusTile.loadAdditional/saveAdditional` @13 encaminham `color` a `ParticleColorRegistry.from` e `ParticleColor.serialize`. Além da representação RGB para tipos constante e legado, 5.14.0 usa o codec para outros tipos. Na leitura sem provider reconhecido há tentativa de codec e fallback padrão. A cor persiste como apresentação e não dá permissão de viagem. Testar a leitura de uma cor antiga e uma cor do novo codec com o mesmo destino.

[Conferência do JAR 21.3.0 e do host Ars Nouveau 5.14.0](../HOST-GLYPH-IDS-EXACT-5.14.0.md). `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
