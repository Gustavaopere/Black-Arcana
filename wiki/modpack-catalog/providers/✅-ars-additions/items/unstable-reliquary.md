# Unstable Reliquary — `ars_additions:unstable_reliquary`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classe: `com.github.jarva.arsadditions.common.item.UnstableReliquary`
- Suporte: `EntityMarkData`, `LocationMarkData`, `EmptyMarkData`, `BrokenMarkData`, `MethodRecall`, `EffectMark`, `ServerConfig`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`UnstableReliquary` tem `stacksTo(1)` (offsets 8-11), `durability(1000)` (offsets 12-15) e `isEnchantable` false. O componente `MARK_DATA` pode conter `EntityMarkData`, `LocationMarkData`, `EmptyMarkData` ou `BrokenMarkData`. É o estado usado por `EffectMark` (marcar) e `MethodRecall` (recall); não é idêntico ao efeito `marked`, que tem ficha própria. Evidência: [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2, §6; dumps `javap-...UnstableReliquary.txt`, `javap-...mark/*.txt`, JSON `recipe/apparatus/unstable_reliquary.json`.

## 2. Ativação, causalidade e condições

`EffectMark.onResolveEntity/onResolveBlock` exigem `UnstableReliquary.getReliquaryFromCaster` e gravam `EntityMarkData`/`LocationMarkData` em `MARK_DATA`. `MethodRecall.cast` exige o mesmo item, `ServerLevel` e `MARK_DATA` presente; delega a `MarkData.cast(...)`. `MarkData` é obtido de Tile Caster (`TileCaster`) ou das mãos do caster conforme `getReliquaryFromCaster` (offsets 83-138 do dump). Sem esses requisitos, o bytecode retorna `FAILURE` ou não executa.

`EntityMarkData.inventoryTick` chama `breakReliquary` quando a entidade não é encontrada no `ServerLevel`, não está viva ou é `ServerPlayer` sem `MARKED_EFFECT`. `LocationMarkData.cast` falha quando `GlobalPos.dimension()` difere da dimensão corrente. Não há resolução cross-dimension de entidade: `EntityMarkData.cast` usa `ServerLevel.getEntity(uuid)` do nível de execução.

## 3. Efeitos primários e secundários

Marcação: `EntityMarkData` guarda `UUID`, `Holder<EntityType<?>>` e nome opcional; `LocationMarkData` guarda `GlobalPos`. Recall: `EntityMarkData.cast` (offsets 118-145) chama `SpellResolver.onResolveEffect(EntityHitResult)` e `UnstableReliquary.damage(...)`; `LocationMarkData.cast` (offsets 64-115) chama `onResolveEffect(BlockHitResult)` e `damage(...)`. `breakReliquary` grava `BrokenMarkData.INSTANCE`; `EmptyMarkData` é o estado vazio. São operações tentadas no bytecode; aceitação final em runtime não é afirmada.

Não há summon, dano próprio directo ou mudança de bloco na classe; a spell resolvida pode ter seus próprios efeitos, fora da fronteira deste objeto.

## 4. Parâmetros e fórmulas exatas

- Item: `stacksTo(1)`, `durability(1000)`, não encantável.
- `ServerConfig` grupo `mark_and_recall`: `effect_duration` default `300` s, faixa `0–900` (`lambda$new$15` offsets 240-251); `cost_player=1000` (`$12`, 279-290); `cost_entity=250` (`$13`, 266-277); `cost_location=50` (`$14`, 253-264), todos em `0–1000` durability.
- Duração aplicada pelo `EffectMark` a um jogador: `config * 20` ticks (default efetivo `6000` ticks, se config default). `MethodRecall` custa `50` mana (literal do glyph), separado da durability.
- Receita `apparatus` no ZIP: reagent `ars_nouveau:mob_jar`; pedestais `ars_nouveau:conjuration_essence`, `ars_nouveau:manipulation_essence`, `minecraft:ender_pearl`; `sourceCost: 0`, `count: 1`.
- N/A para AOE; alvo único por `MARK_DATA`.

## 5. Grafo técnico e consumidores

`EffectMark` → `MARK_DATA` ← `UnstableReliquary.getReliquaryFromCaster`; `MethodRecall.cast` → `MarkData.cast` → `EntityMarkData.cast`/`LocationMarkData.cast` → `SpellResolver.onResolveEffect` + `UnstableReliquary.damage` → `ItemStack.hurtAndBreak`. Configuração `ServerConfig` fornece duração/custos. Comandos: `javap -classpath "$JAR" -p -s -c` nas classes do grafo; [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2 e §6.

## 6. Autoria, estado e persistência

Owner é o portador/caster; alvo é a entidade ou localização marcada. Estado: `MARK_DATA` na stack, com codecs `entity_uuid`/`entity_type`/`entity_name` e `global`; durability é o recurso consumido. Não há handle global de entidade, ledger Black Arcana ou persistência externa; UUID é apenas referência interna do provider. Projeto N/A; localização inclui dimensão via `GlobalPos`, mas Recall falha se divergente.

## 7. Interoperabilidade e design de perks

Pontos observáveis: 4 tipos de `MarkData`, durability `1000`, custos `1000/250/50`, duração configurável `0–900` s, guarda de dimensão, quebra de marca em `inventoryTick`. Um perk não deve copiar marcação para persistência própria, inferir handle global a partir do UUID ou liquidar um segundo cast remoto quando `MethodRecall` já roteia o resolvedor. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou `stacksTo(1)`, `sipush 1000` em durability, os quatro `defineInRange` em `ServerConfig`, `getEntity(uuid)`, a comparação de dimensão em `LocationMarkData.cast`, `hurtAndBreak` em `UnstableReliquary.damage` e os pedestais da receita. Config efetiva do pack, resultados de `hurtAndBreak` em jogo e comportamento de Tile Caster em multiplayer: `NÃO VERIFICADOS`. `provider_universe_closed=false`.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md), `javap -p -s -c` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only do JSON de receita. Sem QA física, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:unstable_reliquary` e quatro estados `MARK_DATA`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2, §6 |
| Comportamento | Marcar, quebrar marca e Recall com resolução de entidade/localização. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2 |
| Parâmetros e escala | `1000` durability; `300`/`0–900` s; `1000/250/50`; mana `50`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2 |
| Alvo, área, duração | Alvo único; sem AOE; falha cross-dimension; duração configurável. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Durability e mana separados; sem XP/Mastery. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2 |
| Integração e autoridade | Provider-owned; sem ledger paralelo; nenhum hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; config/QA pendentes. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §1, §2 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

## Consumidor em Ars Nouveau 5.14.0

`UnstableReliquary.getReliquaryFromCaster` @9–61 resolve `TileCaster.getInvManager` pelo contrato de `IWrappedCaster`, que cria o gerenciador a partir de `getInventory()`. A pesquisa usa `InteractType.EXTRACT`. Retorna nulo com referência vazia ou lê a pilha do slot encontrado, sem retirar o item nesse trecho. Para outros casters @62–109 tenta a mão principal antes da secundária. A direção de [Recall](../glyphs/recall.md) é resolvida depois. Testar slot válido sem marca e marca em outra dimensão sem transferir autoria para o bloco.

[Conferência do JAR 21.3.0 e do host Ars Nouveau 5.14.0](../HOST-GLYPH-IDS-EXACT-5.14.0.md). `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
