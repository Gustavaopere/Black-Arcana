# Ars Elemental 0.7.12.1 — `ars_elemental:ritual_archwood_forestation`

Status: `✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / ⛔ HOOK MUTADOR NÃO VERIFICADO / ⚠️ QA FÍSICO NÃO TESTADO`

- Provider: **Ars Elemental** (`ars_elemental`)
- Versão: `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- [Origem e reprodução](../../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Rituais](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) · [inventário RITUALS.md](../../RITUALS.md). Classe sem alteração binária em relação a 0.7.11.3.
- Classe: `alexthw.ars_elemental.common.rituals.forest.ArchwoodForestationRitual extends FeaturePlacementRitual` (host Ars Nouveau 5.14.0, SHA-256 `f2cf7ea99cf4cb3db1aa4e02c9ef3cdcaff6ee65eb992f7b560e99741c0b904`)
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Ritual de plantio/floresta. `ID = "ritual_archwood_forestation"` é campo `public static final` (dump, linha 3); `getRegistryName()` usa `ldc` direto (PCs 0–5) e `ArsElemental.prefix(...)`, produzindo `ars_elemental:ritual_archwood_forestation`. `ArsNouveauRegistry.registerRituals()` PCs 70–77 registra a classe incondicionalmente. `getLangName()` = `Forestation - Archwood`. A descrição em `getLangDescription()` ("7x7 circular", "source gem aumenta raio", "sapling temático") é interpretação editorial; os parâmetros executados estão na seção 4.

## 2. Ativação, causalidade e condições

O construtor chama `FeaturePlacementRitual.<init>()` (PCs 0–14). No host, `onStart(Player)` soma `ItemStack.getCount()` de cada Source gem consumida a `checkRadius` (PCs 5–60) e chama `setup()`, que dispara `addFeatures(...)` e `getTargetPositions()`. A seleção de sapling ocorre via `canConsumeItem(ItemStack)`: se `ArchwoodVariantsRegistry.get(stack.getItem())` encontra um variant, o campo `selectedSapling` é gravado e o item é aceito; caso contrário o campo é zerado e a decisão é delegada ao host (SOURCE_GEM_TAG). Assim, um item não-sapling consumido depois de um sapling **apaga** a seleção.

## 3. Efeitos primários e secundários

`addFeatures(List)` (PCs 0–281) sempre registra `BonemealFeature(6.0d, 0.4d)` (PCs 0–26) e `PlaceableLightFeature(4.0d, 0.1d)` (PCs 261–280). Com sapling selecionado, são adicionados `treeFeature`, `plantFeature` e `podFeature` daquele variant (PCs 28–89). Sem sapling, todos os saplings de `ArchwoodVariantsRegistry.getAll()` têm seus `defaultBlockState()` coletados (PCs 92–153) e, se a lista não é vazia, entra `RandomTreeFeature(list, 8.0d, 0.8d)` (PCs 156–185); em seguida `plantFeature` e `podFeature` de todos os variants (PCs 186–258). O resultado é tentativa de placement de blocos pelo host, não efeito aplicado por esta ficha.

## 4. Parâmetros e fórmulas exatas

- `checkRadius = 7` no host (PCs 15–18); cada Source gem acrescenta `getCount()` ao raio (PCs 34–54).
- `BonemealFeature(6.0, 0.4)`, `PlaceableLightFeature(4.0, 0.1)`, `RandomTreeFeature(List<BlockState>, 8.0, 0.8)` — constantes declaradas nos PCs citados.
- **`getSourceCost()` não é sobrescrito** nesta classe nem em `FeaturePlacementRitual`; `AbstractRitual.getSourceCost()` retorna `0` (PCs 0–1). Custo Source direto do ritual = 0; o custo de execução das features pertence ao host.
- `selectedSapling` é um campo `Item` (sem `transient` no bytecode); não há override de `write`/`read`, então **não persiste** em reload. `FeaturePlacementRitual.read/write` persistem `checkRadius` e índices de feature, não o sapling.
- Cinco variants possíveis (mesma tabela do ritual de bioma): Blazing, Cascading, Vexing, Flourishing, Flashing. `ArchwoodVariantsRegistry.register` rejeita sapling duplicado com `IllegalArgumentException`.

## 5. Grafo técnico e consumidores

Produtor: `registerRituals` → `ArchwoodForestationRitual` → `canConsumeItem` (grava `selectedSapling`) → host `onStart`/`setup` → `addFeatures` → `BonemealFeature`, `RandomTreeFeature` ou features do variant, `PlaceableLightFeature` → `getTargetPositions`. Consumidores auxiliares: `PlaceableLightFeature(double,double)` usa `BlockRegistry.LIGHT_BLOCK.get()` com `Objects.requireNonNull`; `ArchpodFeature` implementa `IPlaceableFeature` com `distance`, `chance` e `cocoaStates`. Ambos são componentes, não raízes independentes. Nenhum consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Autor Alexthw; placement e sincronização pertencem ao host Ars Nouveau. Estado em memória: `selectedSapling`, `checkRadius`, listas de features e posições-alvo. Persistência confirmada apenas para os campos do host; `NÃO VERIFICADO` para reconstrução de `selectedSapling` após reload (o bytecode não a restaura). `N/A` para dano/NBT próprio, com justificativa: o ritual apenas agrega features de placement.

## 7. Interoperabilidade e design de perks

Pontos observáveis: as três tuplas `(distância, chance)` das features, o `RandomTreeFeature` com todos os saplings, o gate de `selectedSapling`, o custo direto 0 herdado e a não-persistência do sapling. Um perk não deve reimplementar placement nem assumir que a seleção sobrevive a reload. Sem API/evento mutador verificado: `NO_MUTATION`/fail-closed. Hipótese de ajuste de raio ou features é apenas candidata observável, não hook homologado.

## 8. Validação e pendências

Comandos e PCs no [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §1–3.8: `javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.rituals.forest.ArchwoodForestationRitual` e o mesmo para `FeaturePlacementRitual`/`AbstractRitual` no host. Segunda leitura confirmou a ausência de `getSourceCost` e de `write/read` na classe. `NÃO VERIFICADO`: corpo das features do host, vagens de bioma efetivas, tags, resultado real de placement. `NOT_TESTED`: boot, Survival, QA física. Sem hook homologado, implementação na main ou homologação de perk.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID `ars_elemental:ritual_archwood_forestation`, classe e registro incondicional no JAR SHA-exato. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Agregação de features com/sem sapling; seleção via `canConsumeItem`. | Esta ficha, seções 2–3 |
| Parâmetros e escala | `(6.0,0.4)`, `(4.0,0.1)`, `(8.0,0.8)`, raio 7 + gems. | Esta ficha, seção 4 |
| Alvo, área, duração | Área circular configurável; N/A para duração própria (sem timer no override). | Esta ficha, seções 3–4 |
| Custos e aprendizagem | Custo Source direto 0 herdado; features consumem recursos do host; sem XP/Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Ars Nouveau detém placement; sem hook homologado; sapling não persiste. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; runtime, features e QA pendentes. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

### Obtenção da tábua

`data/ars_elemental/recipe/ritual_archwood_forestation.json` · `minecraft:crafting_shapeless`. `#c:logs/archwood` + `ars_nouveau:ritual_forestation` + `ars_nouveau:air_essence` + `ars_nouveau:earth_essence` + `ars_nouveau:water_essence` + `ars_nouveau:fire_essence`.
