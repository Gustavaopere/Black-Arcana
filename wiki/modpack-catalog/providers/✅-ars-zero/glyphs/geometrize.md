# Ars Zero 2.0.2 — Geometrize

**Adendo binário 2026-10-13:** ✅ `ars_zero:effect_geometrize` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Geometrize.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page + 2.0.2 packet security.
- **Papel semântico publicado:** geometric resolution of forwarded spells; can combine with terrain/break behavior.
- **Fronteira de integração Black Arcana:** geometry-process lifecycle provider-owned; client move/cancel is not authority.
- **Leitura restrita:** Resolução geométrica de spells adiante e proteção de processos/packets na release; não tomar client packets por autoridade.
- **Posição editorial:** 9/12, sem representar um número de registro, classe ou API.
- **Contagem:** identidade já incluída entre 12 capacidades singulares `COUNTED_RELEASE_BOUNDED`; a individualização desta ficha adiciona **+0 novas identidades** ao catálogo.

## Campos ainda não comprovados

- **Registry ID, ResourceLocation, holder Java, classe, escola/tier individual, requisitos e receitas:** `NÃO VERIFICADO` na build física 2.0.2.
- **Mana, Source, cast-time, cooldown, targeting, alcance, dano, duração, voxel/barrier ownership, world safety/config e autenticação dos packets:** `NÃO VERIFICADO` para este glifo além da semântica pública explicitada acima. Não inferir números, flags ou APIs.
- **Aquisição em Survival, compatibilidade com todos os mods e eventos causais:** `NÃO VERIFICADO` por teste físico. Evidência de documentação pública não substitui execução no modpack.
- **Semântica como glyph vs runtime:** o termo "capacidade" do inventário não certifica que cada nome seja uma única entrada específica de `DeferredRegister` no JAR exato; somente o surface semântico publicado foi contabilizado.

## Authority e deduplicação

Ars Nouveau/Ars Zero são autoridade de execução de glifos, lifecycle Begin/Tick/End e dispositivos, mana, Source, voxels/barreiras e world effects nativos. Black Arcana não cria novo mana ledger, fluxo paralelo para contextos temporais, segundo loop Beam, estado Blight/Corruption unificado ou duplicação de efeitos. Qualquer adapter depende de hook/API exatos, ownership causal e settlement comprovados; até lá é **fail-closed**.

Os quatro glifos compatíveis e desativados por padrão (`AOE II`, `AOE III`, `Amplifier II`, `Amplifier III`) são conteúdo copiado/condicional e não geram identidades singulares adicionais.

**Fonte canônica:** [matriz das 12 capacidades](../GLYPH-CATALOG.md) · [proveniência da release 2.0.2](../EVIDENCE-AND-PROVENANCE.md) · [sistemas e equipamentos](../SYSTEMS-AND-EQUIPMENT.md).

**Clean-room:** apenas nome e semântica factual resumidos do catálogo já auditado, sem copiar implementação, código, assets ou textos protegidos.

---

## Contrato vigente 2.0.2 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito (AbstractEffect) de geometria com ISubsequentEffectProvider; ID `ars_zero:effect_geometrize`; classe `com.github.ars_zero.common.glyph.geometrize.EffectGeometrize`; litais `effect_geometrize` (1) e `Geometrize` (6); `INSTANCE` (7) e `ResourceLocation[]` estático (11/32) no init. Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.geometrize.EffectGeometrize`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolve` exige servidor (1), usa `safelyGetHitPos` (26) e `findFirstGeometryEffect` (34); roteia conforme o efeito seguinte para `GeometrizeTerrainHelper.handleConjureTerrain` (58), `GeometrizeBreakHelper.handleBreak` (92) ou `GeometrizeMageBlockHelper.handleMageBlock` (109). `updateTemporalContext` lê `AbstractGeometryProcessEntity.getUserOffset` (65), `getDepth` (75) e `SpellResult.depth` (78).

3. **Efeitos primários e secundários:** o array estático registra `EffectConjureTerrain` (11/16/19) e `EffectBreak` (25/28) como efeitos seguintes elegíveis. `consumeEffect` clona o contexto (1), percorre os próximos efeitos (6–25) e consome o primeiro que corresponde (34/38). `triggerResolveEffects` instala `GeometrizeTimeline` (18/31) e `createStaticEmitter` (40). A construção/demolição efetiva pertence aos helpers e à entidade de geometria, não a esta classe.

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–2 = `bipush 100`; `defaultTier()` = THREE; `getSchools()` = ELEMENTAL_EARTH; `getCompatibleAugments()` = Hollow (8), Sphere (14), Cube (20), Flatten (26), Sensitive (32), Accelerate (38), Decelerate (45). `addDefaultAugmentLimits()` chama o pai (2) e declara Hollow=1 (12), Sphere=1 (29), Cube=1 (46), Flatten=1 (63).

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `EffectGeometrize.onResolve` → `GeometrizeTerrainHelper`/`GeometrizeBreakHelper`/`GeometrizeMageBlockHelper` → `AbstractGeometryProcessEntity`. Os quatro augments de geometria desta release são consumidos por `getCompatibleAugments`/`addDefaultAugmentLimits` desta classe.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` e array estático. `N/A` para NBT: deslocamento e profundidade vivem em `AbstractGeometryProcessEntity`/`SpellResult`.

7. **Interoperabilidade e design de perks:** observáveis são os dois efeitos seguintes, os quatro augments de forma e os limites 1. Um perk não deve criar geometria fora do consumidor do provider nem duplicar procs de construção; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.geometrize.EffectGeometrize` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Corpo dos helpers e da entidade de geometria, config, claims/protection e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
