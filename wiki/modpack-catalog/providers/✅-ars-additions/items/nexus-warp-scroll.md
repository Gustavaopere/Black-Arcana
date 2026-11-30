# Nexus Warp Scroll — `ars_additions:nexus_warp_scroll`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classe: `com.github.jarva.arsadditions.common.item.NexusWarpScroll` (estende `com.hollingsworth.arsnouveau.common.items.StableWarpScroll`)
- Suporte: `LocateUtil.setScrollData`, `AddonBlockRegistry.WARP_NEXUS`, Ars `WarpScrollData`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

O construtor usa `stacksTo(1)`, `Rarity.UNCOMMON` e chama `super` com essas propriedades `StableWarpScroll` (offsets 3-15). `NexusWarpScroll` é uma identidade própria, distinta do `ExplorationWarpScroll` (que é `Rarity.EPIC` e tem loot function); herda o comportamento de warp estável do Ars Nouveau. Evidência: [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §6, dump `javap-...NexusWarpScroll.txt`.

## 2. Ativação, causalidade e condições

`useOn` (offsets 23-55) exige `ServerLevel`: se `UseOnContext.getLevel()` não é `ServerLevel`, retorna `InteractionResult.PASS` (offsets 29-37). Com servidor, verifica `level.getBlockState(clickedPos).is(AddonBlockRegistry.WARP_NEXUS.get())` (offsets 38-46) e, somente nesse caso, chama `LocateUtil.setScrollData(serverLevel, getItemInHand(), clickedPos)` (offsets 47-53), cujo retorno é descartado. Ao final, retorna `InteractionResult.PASS` **também** no caminho vinculado (offsets 54-55): o binding é um efeito colateral, não um `SUCCESS` de interação.

`onEntityItemUpdate` retorna `false` (offsets 17-21), desativando explicitamente o caminho de atualização de item drogado do `StableWarpScroll`. `appendHoverText` apenas delega a `super` (offsets 57-66).

`LocateUtil.setScrollData` grava `new WarpScrollData(Optional.of(pos), level.dimension().location().toString(), Vec2.ZERO, true)` (`LocateUtil` offsets 214-232, lambda 421-434). A leitura real do dado de warp é do Ars Nouveau, fora da fronteira deste objeto.

## 3. Efeitos primários e secundários

Efeito primário observável: escrita de um destino Ars `WarpScrollData` estável a partir da posição e dimensão do Warp Nexus clicado. Não há summon, dano próprio, alteração de bloco ou teleporte na classe: a teleportação pertence ao `StableWarpScroll`/`TeleportUtil` e ao Warp Nexus (ficha `../systems/warp-and-nexus.md`). A escrita é uma operação registrada no bytecode; aceitação em execução não é afirmada.

## 4. Parâmetros e fórmulas exatas

- `stacksTo(1)`, `Rarity.UNCOMMON`.
- Guarda de servidor (`instanceof ServerLevel`) e guarda de bloco (`BlockState.is(WARP_NEXUS)`).
- `setScrollData` usa `Optional.of(pos)`, `level.dimension().location().toString()`, `Vec2.ZERO` e booleano `true`; N/A para raio de busca — não há lookup neste item.
- `onEntityItemUpdate = false`; `useOn` retorna `PASS` em todos os caminhos.
- N/A para custo Source, XP, AOE e duração no binding.

## 5. Grafo técnico e consumidores

`useOn` → `ServerLevel` → `WARP_NEXUS` guarda → `LocateUtil.setScrollData` → `DataComponentRegistry.WARP_SCROLL` → `WarpScrollData`. Consumidores posteriores: `StableWarpScroll`/`Warp Nexus` (Ars-owned). A cadeia para no dado de destino; settlement de teleporte é descrito em `../systems/warp-and-nexus.md` e não é reaberto aqui.

## 6. Autoria, estado e persistência

Owner é o provider (binding no Warp Nexus); alvo é a stack do scroll. Estado: componente `WARP_SCROLL` com `WarpScrollData` (dimensão + posição), serializado pelo Ars Nouveau. Não há ledger Black Arcana, cooldown ou persistência própria do provider neste item. Projeto N/A; mudança de dimensão é capturada como string no dado de warp, não resolvida nesta classe.

## 7. Interoperabilidade e design de perks

Pontos observáveis: raridade `UNCOMMON`, guarda de servidor/bloco, `useOn` sempre `PASS`, `onEntityItemUpdate=false`, destino Ars-owned. Um perk não deve copiar o `WarpScrollData` para um ledger de portal próprio, cobrar segunda transação de recursos nem reativar o caminho de item drogado que o provider desativou. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou `iconst_1`/`stacksTo(1)`, `Rarity.UNCOMMON`, `instanceof ServerLevel`, `BlockState.is(WARP_NEXUS)`, `setScrollData`, `iconst_0`/`ireturn` em `onEntityItemUpdate` e `PASS` em ambos os retornos de `useOn`. Receita normal de obtenção: `NÃO VERIFICADA` neste JAR (o recorte de recursos auditados não contém `recipe/*nexus_warp_scroll*`); presença em worldgen de Nexus Tower/Arcane Library permanece como fonte histórica, não como universo fechado. Registro do componente e teleporte em jogo: `NÃO VERIFICADOS`. `provider_universe_closed=false`.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md), `javap -p -s -c` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`. Sem QA física, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não afirma receita de obtenção comum nem universo fechado.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:nexus_warp_scroll` estende `StableWarpScroll`, `UNCOMMON`, `stacksTo(1)`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §6; dump `NexusWarpScroll` |
| Comportamento | `useOn` vincula em Warp Nexus (server-only) e retorna `PASS`; item-dropped desativado. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §6 |
| Parâmetros e escala | `Optional.of(pos)`, dimensão em string, `Vec2.ZERO`, `true`; sem raio. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §6 |
| Alvo, área, duração | Bloco Warp Nexus; N/A para AOE/duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | N/A: binding sem custo Source/XP no bytecode; sem Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Destino Ars-owned; sem ledger paralelo; hook não homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode SHA-exato; receita comum/runtime/QA pendentes. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §1, §6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
