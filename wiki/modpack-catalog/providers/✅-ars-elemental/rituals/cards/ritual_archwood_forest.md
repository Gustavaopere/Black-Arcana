# Ars Elemental 0.7.12.1 — `ars_elemental:ritual_archwood_forest`

Status: `✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / ⛔ HOOK MUTADOR NÃO VERIFICADO / ⚠️ QA FÍSICO NÃO TESTADO`

- Provider: **Ars Elemental** (`ars_elemental`)
- Versão: `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- [Origem e reprodução](../../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Rituais](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) · [inventário RITUALS.md](../../RITUALS.md). Classe sem alteração binária em relação a 0.7.11.3.
- Classe: `alexthw.ars_elemental.common.rituals.forest.ArchwoodForestRitual extends ConjureBiomeRitual` (host Ars Nouveau 5.14.0, SHA-256 `f2cf7ea99cf4cb3db1aa4e02c9ef3cdcaff6ee65eb992f7b560e99741c0b904`)
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Ritual de conjuração de ilha/bioma. `ID = "ritual_archwood_forest"` é atribuído em `<clinit>()` PCs 0–5; `getRegistryName()` chama `ArsElemental.prefix(ID)` (PCs 0–6), produzindo `ars_elemental:ritual_archwood_forest`. `ArsNouveauRegistry.registerRituals()` PCs 60–67 instancia a classe e chama `registerRitual(...)` incondicionalmente. `getLangName()` = `Conjure Island: Archwood Forest`. O texto de `getLangDescription()` é descrição do provider; a interpretação técnica segue o bytecode citado abaixo.

## 2. Ativação, causalidade e condições

O construtor (PCs 0–11) chama `ConjureBiomeRitual.<init>(BiomeRegistry.ARCHWOOD_FOREST)`. `onStart(Player)` (PCs 0–60) primeiro delega ao host e depois percorre `getConsumedItems()`: converte cada `Item` em `BlockItem.getBlock()`, filtra `instanceof ArchfruitPod`, pega o primeiro e aplica o bioma do variant correspondente. Se nenhum pod elegível existe, o bioma permanece o default `ARCHWOOD_FOREST`. O host executa a geração em `ServerLevel` (guarda `isClientSide` no `onStart` herdado) e exige Source próximo a cada `blocksBeforeSourceNeeded=5` blocos colocados, chamando `setNeedsSource(true)`.

## 3. Efeitos primários e secundários

Primário: conversão da área circular ao bioma escolhido, com colocação de blocos via `stateForPos`. Secundário: seleção temática do bioma por Archfruit consumido. `stateForPos(BlockPos)` (PCs 0–53) devolve `GRASS_BLOCK.defaultBlockState()` quando `pos.getY() == getPos().getY() - 1`, caso contrário `DIRT.defaultBlockState()`. A geração de blocos e a troca de bioma são operações do host/vanilla; o ritual fornece o biome key e o estado de bloco. `setNeedsSource(true)` é sinalizador de necessidade de Source, não um efeito aplicado diretamente.

## 4. Parâmetros e fórmulas exatas

- `radius = 7` (host `ConjureBiomeRitual` PCs 4–7); cada Source gem soma `ItemStack.getCount()` ao raio (host `onStart` PCs 16–68).
- `blocksBeforeSourceNeeded = 5` (host PCs 10–12); `ManhattenTracker(getPos().below(3), radius, 2, radius)` (host PCs 71–89).
- `getSourceCost() = 50` (host PCs 0–2), **herdado**: a classe não declara override.
- Mapeamento de pods: `ArchwoodVariantsRegistry.getByPod(block.asItem())` → `variant.biome().get()`; fallback `ARCHWOOD_FOREST` se variant ou supplier nulo (`lambda$onStart$2` PCs 0–46). Cinco variantes registradas em `init()`: Blazing/Bombegrante, Cascading/Frostaya, Vexing/Bastion, Flourishing/Mendosteen, Flashing/Flashing Pod.
- Constantes acima são declaradas no bytecode; nenhuma config de raio/custo foi lida em runtime.

## 5. Grafo técnico e consumidores

Produtor: `registerRituals` → `ArchwoodForestRitual.<init>` → `onStart` → stream de itens consumidos → `ArchwoodVariantsRegistry.getByPod` → campo `biome`. Consumidor: `ConjureBiomeRitual` → `ManhattenTracker` → `setState`/geração de blocos → `setNeedsSource`. `canConsumeItem` (PCs 0–86) aceita Source gems via `super` **ou** um `ArchfruitPod` ainda não consumido (`anyMatch` do lambda 3). Nenhum consumidor Black Arcana existe na `main`.

## 6. Autoria, estado e persistência

Autor Alexthw; hosting e autoridade de geração em Ars Nouveau. `write` (PCs 0–32) persiste `putString("biome", ...)` somente quando o bioma difere de `ARCHWOOD_FOREST`; `read` (PCs 0–34) reconstrói `ResourceKey` via `ResourceLocation.parse`. Não há owner/caster próprio além do `Player` passado ao `onStart`; sincronização/reload pertencem ao host. `N/A` para NBT de dano ou inventário próprio, com justificativa: o único estado gravado é a chave `biome`.

## 7. Interoperabilidade e design de perks

Pontos observáveis: o `radius` herdado e sua soma por Source gem, o `blocksBeforeSourceNeeded`, o `ManhattenTracker(getPos().below(3), ...)`, o fallback de bioma, o filtro `ArchfruitPod` e a chave NBT `biome`. Um perk não deve duplicar geração de blocos nem cobrar Source fora do contrato do host. Não há API, evento ou boundary mutador verificado; `NO_MUTATION`/fail-closed. Potencial conceitual de alterar raio/bioma **não** equivale a hook homologado.

## 8. Validação e pendências

Comandos reproduzíveis e PCs no [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §1–3.7: `javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.rituals.forest.ArchwoodForestRitual` e o mesmo para `ConjureBiomeRitual` no JAR do host. Segunda leitura própria confirmou os PCs citados. `NÃO VERIFICADO`: conteúdo efetivo de `SOURCE_GEM_TAG`, geração real de bioma, compatibilidade de features de outros mods, C2S. `NOT_TESTED`: boot, Survival, QA física. Sem hook homologado, implementação na main ou homologação de perk.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID `ars_elemental:ritual_archwood_forest`, classe e registro incondicional no JAR SHA-exato. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | `onStart` herdado + seleção de bioma por pod; geração de blocos via host. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Raio 7, Source gems por `getCount`, 5 blocos por Source, `below(3)`, custo 50 herdado. | Esta ficha, seção 4 |
| Alvo, área, duração | Área circular raio 7 configurável por gems; N/A para duração própria (ritual de geração). | Esta ficha, seção 4 |
| Custos e aprendizagem | `getSourceCost=50` herdado; Source exigido durante geração; sem XP/Mastery. | Esta ficha, seções 2 e 4 |
| Integração e autoridade | Ars Elemental/Ars Nouveau detêm geração e Source; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; runtime, datapack e QA pendentes. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

### Obtenção da tábua

`data/ars_elemental/recipe/ritual_archwood_forest.json` · `minecraft:crafting_shapeless`. `#c:logs/archwood` + `ars_nouveau:abjuration_essence` + `ars_nouveau:conjuration_essence`.
