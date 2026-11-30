# Wayfinder — `ars_additions:wayfinder`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classe: `com.github.jarva.arsadditions.common.item.Wayfinder`
- Suporte: `WayfinderData`, `AddonDataComponentRegistry.WAYFINDER_DATA`, `DataComponents.LODESTONE_TRACKER`, `RitualLocateStructure`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`Wayfinder` usa `AddonItemRegistry.defaultItemProperties()` com `stacksTo(1)` (offsets 3-11). Recebe dois componentes: o do provider (`WAYFINDER_DATA`, do tipo `WayfinderData`) e o vanilla `DataComponents.LODESTONE_TRACKER` (`LodestoneTracker`). É uma identidade de item própria; o ritual `Locate Structure` é o produtor do dado, não uma segunda identidade. Evidência: [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §6; dumps `javap-...Wayfinder.txt`, `javap-...RitualLocateStructure.txt`, JSON `recipe/wayfinder.json`.

## 2. Ativação, causalidade e condições

`appendHoverText` (offsets 13-44) só adiciona texto quando os componentes estão presentes: se `WAYFINDER_DATA` existe, inclui `WayfinderData.text()`; se `LODESTONE_TRACKER` existe, aplica `LodestoneTracker.target().ifPresent(...)` ao consumer `lambda$appendHoverText$0`.

`lambda$appendHoverText$0` (linhas 63-102 do dump) obtém o jogador via `ArsNouveau.proxy.getPlayer()` e retorna se jogador ou nível forem nulos. Compara `GlobalPos.dimension()` com `player.level().dimension()` e retorna se divergirem (`ifne 39` / `return` em 38). Somente na mesma dimensão calcula `GlobalPos.pos().distManhattan(player.blockPosition())` e adiciona `Component.translatable("tooltip.ars_additions.wayfinder.distance", distância)`.

`getDescriptionId` (offsets 46-61) retorna `item.ars_additions.bound_wayfinder` quando `WAYFINDER_DATA` presente; caso contrário delega a `Item.getDescriptionId`.

Não há `use`, tick, scan de estrutura ou teleporte na classe: o item apenas apresenta dados já escritos.

## 3. Efeitos primários e secundários

O efeito observável é exclusivamente informativo: tooltip de distância Manhattan e nome vinculado. A distância é `BlockPos.distManhattan` (soma das diferenças absolutas de coordenadas), não distância euclidiana. Não há summon, dano, alteração de bloco ou deslocamento. A escrita de `WAYFINDER_DATA` pelo ritual é uma operação de outro objeto; aceitação final em execução não é afirmada nesta ficha.

## 4. Parâmetros e fórmulas exatas

- `stacksTo(1)`; sem `Rarity` própria declarada no construtor.
- `distManhattan` somente se `GlobalPos.dimension() == player.level().dimension()`; N/A para outra dimensão (nenhum tooltip de distância).
- Chave de tooltip: `tooltip.ars_additions.wayfinder.distance`; ID de nome vinculado: `item.ars_additions.bound_wayfinder`.
- Produtor: `RitualLocateStructure.lambda$onStart$2` (linhas 331-342 do dump; offsets de bytecode 0-16) escreve `new WayfinderData(Component)` em `WAYFINDER_DATA`; o `Component` vem da resolução de localização do ritual.
- Receita `minecraft:crafting_shaped` no ZIP: padrão ` g `/`gag`/` g `, `g = minecraft:gold_ingot`, `a = minecraft:amethyst_shard`, `count: 1`.
- N/A para custo Source, XP, AOE e duração no item isolado.

## 5. Grafo técnico e consumidores

`RitualLocateStructure.onStart`/`locateCenter` → `lambda$onStart$2` → `ItemStack.set(WAYFINDER_DATA, WayfinderData)`; separadamente, vanilla lodestone pode popular `LODESTONE_TRACKER`. Consumidor: `Wayfinder.appendHoverText` → `WayfinderData.text()` e `lambda$appendHoverText$0` → `BlockPos.distManhattan`. `Wayfinder` também é ingrediente do tablet do ritual `Locate Structure` (ficha `../rituals/locate-structure.md`). A cadeia para na leitura de componentes; networking/renderização além do tooltip não foram perseguidos.

## 6. Autoria, estado e persistência

Owner é o portador; alvo é o `GlobalPos` contido nos componentes. Estado: `WAYFINDER_DATA` e `LODESTONE_TRACKER` no `ItemStack` (dados vanilla/provider, serialização gerenciada por seus componentes). Não há ledger Black Arcana, cooldown ou contador próprio. Projeto N/A; mudança de dimensão é tratada como ausência de distância no tooltip, não como falha de estado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: presença dos dois componentes, nome vinculado, distância Manhattan apenas na mesma dimensão, padrão de craft com ouro/amestista. Um perk não deve tratar o tooltip como autoridade de adivinhação geral, copiar `GlobalPos` para ledger próprio nem disparar a localização do ritual como efeito colateral. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou `iconst_1`/`stacksTo(1)`, as duas checagens de componente em `appendHoverText`, `distManhattan` no offsets 47, a guarda de dimensão (offsets 21-38), a chave `tooltip.ars_additions.wayfinder.distance`, o `new WayfinderData(Component)` em `lambda$onStart$2` e o padrão `gag` com ouro/amestista no JSON. Resolução efetiva do jogador pelo proxy em cliente/servidor e conteúdo de `WayfinderData.text()` em jogo: `NÃO VERIFICADOS`. `provider_universe_closed=false`; sistemas de localização permanecem fora deste lote.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md), `javap -p -s -c` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only do JSON. Sem QA física, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:wayfinder`, `stacksTo(1)`, dois componentes no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §6; dump `Wayfinder` |
| Comportamento | Tooltip condicional, nome vinculado e distância Manhattan na mesma dimensão. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §6 |
| Parâmetros e escala | `distManhattan`, guarda de dimensão, chaves de tooltip e craft `gag`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §6 |
| Alvo, área, duração | `GlobalPos` nos componentes; N/A para AOE/duração; outra dimensão sem distância. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | N/A: item informativo; craft não consome Source; sem XP/Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Provider-owned; produtor é o ritual; sem ledger paralelo; hook não homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime/QA pendentes. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §1, §6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
