# Ars Elemental 0.7.12.1 — Oxidize

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @114, `EffectOxidize.INSTANCE`, mana padrão 80, tier THREE. `data/ars_elemental/recipe/glyph_oxidize.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `ars_nouveau:water_essence` + `ars_nouveau:air_essence` + `minecraft:oxidized_copper` + `ars_nouveau:abjuration_essence`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_oxidize`; classe `alexthw.ars_elemental.common.glyphs.EffectOxidize`, construtor `(String,String)` offsets 0–3 delega a `ElementalAbstractEffect.<init>`; literais `oxidize`/`Oxidize` no init estático offsets 4–6; `INSTANCE` no offset 11; registro incondicional em `registerGlyphs()` offsets 114–117 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** dois caminhos. `onResolveBlock` usa `SpellUtil.calcAOEBlocks(shooter, blockPos, blockHitResult, stats.getAoeMultiplier(), stats.getBuffCount(Pierce))` (offsets 8–31), filtra `isOutsideBuildHeight`, exige `BlockUtil.destroyRespectsClaim(shooter, level, pos)` (offset 47) e só transforma bloco cujo `getBlock()` é `ChangeOverTimeBlock` com `getNext(state)` presente. `onResolveEntity` exige `LivingEntity` (offsets 0–11) e aplica `ModPotions.RUST` via `applyConfigPotion` (offsets 12–25).
3. **Efeitos primários e secundários:** em blocos, `ChangeOverTimeBlock.getNext()` com gate de chance (`nextFloat()` e fator `0.25f * buffCount(Randomize)` alterando o salto) e `Level.setBlockAndUpdate` (offset 58) — é oxidação/transformação de bloco, com `destroyRespectsClaim` respeitando claims. Em entidades, aplica o potion `RUST` configurado. Caminhos são independentes dentro do mesmo glyph, não dois casts.
4. **Parâmetros e fórmulas exatos:** mana default `80`; `SpellTier.THREE`; escolas `ELEMENTAL_WATER` + `ELEMENTAL_AIR`; augments `Amplify`, `ExtendTime`, `DurationDown`, `Pierce`, `AOE`. `buildConfig` offsets 2–10: `invokespecial ElementalAbstractEffect.buildConfig` (offset 2) e `addDefaultPotionConfig` (offset 7); `getBaseDuration()` fallback `30`, `getExtendTimeDuration()` fallback `8`. Constantes `0.25f` e a chance de `getNext` são lidas do bytecode; conteúdo/config efetiva do pack: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectOxidize.onResolveBlock` → `SpellUtil.calcAOEBlocks` → `BlockUtil.destroyRespectsClaim` → `ChangeOverTimeBlock.getNext` → `Level.setBlockAndUpdate`; e `onResolveEntity` → `applyConfigPotion(RUST)` → `LivingEntity.addEffect`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; `getPlayer(shooter, ServerLevel)` identifica o jogador para o gate de claim. Classe declara `INSTANCE` e campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa. Blocos transformados são estado do mundo, não do glyph.
7. **Interoperabilidade e design de perks:** observáveis são o raio AOE, o contador Pierce, o gate `destroyRespectsClaim`, a transformação via `ChangeOverTimeBlock`, o fator Randomize e o potion RUST. Um perk deve preservar claims e a distinção bloco-entidade; não duplicar `setBlockAndUpdate` ou potion. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Conteúdo de `ChangeOverTimeBlock` por bloco, chance exata consumida em runtime, tags de claim, config efetiva e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Oxidize

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_oxidize` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Oxidize**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 80.
- **Schools:** Water, Air.
- **Compatible augments:** Amplify, Extend Time, Duration Down, Pierce, AoE.
- **Provider-specific defaults/limits:** default potion config 30s / extend 8; executable block path reads Randomize count even though Randomize is not exposed as compatible at this pin.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Source commit:** [`EffectOxidize.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectOxidize.java) na versão de código fixada, não prova binária dos métodos no JAR.
- **Entidade:** aplica `ModPotions.RUST` via IPotionEffect somente em LivingEntity; o modificador de armadura efetivo pertence ao status downstream.
- **Blocos:** calcula AOE/Pierce com `SpellUtil.calcAOEBlocks`, ignora posições fora de altura e faz chance adicional `world.random.nextFloat()<count(Randomize)*0.25` antes de checar claim em cada `pos1`. Depois, para `ChangeOverTimeBlock` com próximo estado e random<0.1, faz `world.setBlockAndUpdate(pos, nextState)` usando **variável original `pos`**, não `pos1` iterada. É discrepância source-level potencial na geometria AOE a registrar, sem confirmar impacto em JAR.
- **Perks:** alterar AOE poderia expandir verificações mas a gravação no `pos` original requer teste; não implementar tratamento de oxidação por interceptação de blocos como se cada pos1 fosse mutado.
- **Status:** ✅ objeto com ID de JAR física comprovada e source observado; ⚠️ runtime, API host, config deploy e controle de claims ainda condicionados; ⛔ nenhum adapter RPG implementado, sem duplicação de settle/hit/Source/mana.

---
