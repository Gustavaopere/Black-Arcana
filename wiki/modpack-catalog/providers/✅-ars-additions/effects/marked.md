# Marked — efeito `ars_additions:marked`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`
- Registry ID: `ars_additions:marked` (`AddonEffectNames.MARKED = "marked"`, `AddonEffectRegistry.MARKED_EFFECT`)
- Classe: `com.github.jarva.arsadditions.common.effect.MarkedEffect`; produtor: glyph `ars_additions:effect_mark` (`EffectMark`); consumidor: `MethodRecall` via `MARK_DATA`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**; sem mutação, runtime ou homologação de perks

## 1. Identidade e proveniência

`MarkedEffect` é um `MobEffect` registrado por `AddonEffectRegistry` em `Registries.MOB_EFFECT` sob o namespace `ars_additions` (`AddonEffectRegistry` offsets 26-35; `AddonEffectNames` offsets 16-18). `EffectMark` usa `AddonGlyphNames.EffectMark` e `ArsAdditions.prefix` para formar seu `ResourceLocation` (`EffectMark` offsets 6-14); a descrição própria é "Marks the target and stores the mark in a Reliquary." (offsets 19-20). A raiz é o efeito e o glyph; `EntityMarkData`/`LocationMarkData` são estado do mesmo objeto, não uma segunda identidade.

Evidência: [dossiê SHA-exato](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §1-2; dumps `javap-...MarkedEffect.txt`, `javap-...EffectMark.txt`, `javap-...AddonEffectRegistry.txt`, `javap-...AddonEffectNames.txt`, com `javap -classpath "$JAR" -p -s -c`.

## 2. Ativação, causalidade e condições

`EffectMark.onResolveBlock` (offsets 0-49) exige um `UnstableReliquary` obtido via `UnstableReliquary.getReliquaryFromCaster` e escreve `LocationMarkData(new GlobalPos(level.dimension(), blockPos))` em `MARK_DATA`. `onResolveEntity` (offsets 50-115) usa o mesmo requisito; para uma entidade `Player`, aplica `addEffect(new MobEffectInstance(MARKED_EFFECT, config * 20))` (offsets 50-83) antes de gravar `EntityMarkData(uuid, entityType, Optional<Component>)` (offsets 84-114). Sem Reliquary, ambos retornam antes de qualquer efeito.

`MethodRecall.cast` (offsets 69-108) exige Reliquary, `ServerLevel` e `MARK_DATA` presente, delegando a `MarkData.cast(...)`; sem esses elementos retorna `CastResolveType.FAILURE`. `EntityMarkData.inventoryTick` quebra a marca se a entidade não existe, não está viva ou é `ServerPlayer` sem `MARKED_EFFECT`.

## 3. Efeitos primários e secundários

O efeito é `MobEffectCategory.HARMFUL`, cor `2039587` (construtor, offsets 3-10). Não há método de tick, aplicação ou dano adicional em `MarkedEffect`: toda causalidade observável está no glyph produtor e nos dados de marcação. `EffectMark` não gera summon, projétil ou alteração de blocos; a escrita em `MARK_DATA` é uma **tentativa de gravação registrada no bytecode**, não prova de aceitação em execução. O `addEffect` retorna `boolean` cujo valor é descartado (`pop` no offset 83).

## 4. Parâmetros e fórmulas exatas

- Duração aplicada ao jogador: `ServerConfig.reliquary_effect_duration.get() * 20` ticks; `defineInRange("effect_duration", 300, 0, 900)` segundos (`ServerConfig` `lambda$new$15`, offsets 240-251). `300` é default configurável, não valor fixo de spell.
- Cor: `2039587`, literal passada ao construtor.
- Custo do glyph: `25` (`getDefaultManaCost`, `bipush 25`); tier `SpellTier.THREE`.
- `EntityMarkData` serializa `entity_uuid`, `entity_type` e `entity_name` opcional; `LocationMarkData` serializa `global` (`GlobalPos`). `EmptyMarkData` e `BrokenMarkData` são estados sem alvo.
- Custos de durability do Recall são da reliquary, não do efeito: jogador `1000`, entidade `250`, localização `50`; o custo de mana do glyph `Recall` é `50`. N/A para AOE: alvo único resolvido pelo dado marcado.

## 5. Grafo técnico e consumidores

`EffectMark.onResolveEntity/onResolveBlock` → `UnstableReliquary.getReliquaryFromCaster` → `ItemStack.set(MARK_DATA, EntityMarkData|LocationMarkData)`. `MethodRecall.cast` → `MARK_DATA` → `MarkData.cast` → `EntityMarkData.cast`/`LocationMarkData.cast` → `SpellResolver.onResolveEffect` e `UnstableReliquary.damage`. Comandos: `javap -classpath "$JAR" -p -s -c` nas classes do grafo; [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2. `Marked` não é consumido por `ReachPerk`, `CodexEntry`, scrolls ou Wayfinder.

## 6. Autoria, estado e persistência

Owner é o sistema de efeitos do provider; o alvo é a entidade marcada. Estado: `MobEffectInstance` gerenciado pelo motor vanilla e componente `MARK_DATA` da reliquary (`EntityMarkData`, `LocationMarkData`, `EmptyMarkData`, `BrokenMarkData`). Não há persistência própria de Black Arcana, nem atribuição de dano autoral. Projeto/mudança de mundo: N/A para o efeito isolado; `LocationMarkData` guarda `GlobalPos`, mas `MethodRecall` falha se a dimensão divergir.

## 7. Interoperabilidade e design de perks

Pontos observáveis: categoria/cor do efeito, duração `config × 20`, custo `25`, tier III, UUID/tipo/nome do alvo, e limites de configuração `0–900` segundos. Um perk não deve duplicar `MARKED_EFFECT`, reescrever `MARK_DATA` ou transformar o `addEffect` do provider em grants paralelos sem contrato mutador demonstrado. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura própria confirmou `bipush 20`/`imul` em `EffectMark` (offset 74-76), `sipush 300`/`iconst_0`/`sipush 900` em `lambda$new$15`, `bipush 25` em `getDefaultManaCost`, `getEntity(uuid)` em `EntityMarkData.cast` e a guarda de dimensão em `LocationMarkData.cast`. Aceitação real de `addEffect`, valores efetivos de config do pack e sincronização em multiplayer: `NÃO VERIFICADOS`. `provider_universe_closed=false`; os 11 objetos `systems/` ficam fora deste lote.

Auditoria SHA-exata (2026-11-29): [dossiê de contratos nível 2](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md), `javap -p -s -c` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` (JDK 21). Nenhuma QA física, hook, implementação na main ou homologação integral foi verificado. Autoauditoria não é revisão independente.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não homologa mutação, execução real, configuração efetiva do pack, universo integral do provider nem implementação na main.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:marked` registrado em `MOB_EFFECT`; glyph `EffectMark` e `MARK_DATA` como estado. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2; dumps de registry |
| Comportamento | Aplicação a `Player` e escrita de `EntityMarkData`/`LocationMarkData`; Recall delega a `MarkData.cast`, com falhas explícitas. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2 |
| Parâmetros e escala | `config × 20` ticks, default `300` em `0–900`, cor `2039587`, custo `25`, tier III, custos de durability `1000/250/50`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2 |
| Alvo, área, duração | Alvo único; jogador recebe efeito; sem AOE; marcação por UUID/`GlobalPos`. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Mana do glyph separado da durability da Reliquary; nenhum XP/Mastery envolvido. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2, §3 |
| Integração e autoridade | Provider-owned; sem ledger paralelo; nenhum hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode e registry SHA-exatos; runtime/QA/config pendentes. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §2, §6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
