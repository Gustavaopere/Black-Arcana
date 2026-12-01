# Ars Zero 2.0.2 — Conjure Voxel

**Adendo binário 2026-10-13:** ✅ `ars_zero:conjure_voxel_effect` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Conjure Voxel.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page + 2.0.2 voxel fixes.
- **Papel semântico publicado:** creates small mana/elemental voxel entities.
- **Fronteira de integração Black Arcana:** provider entity lifecycle; never re-spawn through BA.
- **Leitura restrita:** Entidades voxel pequenas de mana/elementos; variants/collision/AI/lifecycle exatos do runtime aguardam JAR.
- **Posição editorial:** 5/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** efeito (AbstractEffect) com ISubsequentEffectProvider; ID `ars_zero:conjure_voxel_effect`; classe `com.github.ars_zero.common.glyph.ConjureVoxelEffect`; litais `conjure_voxel_effect` (1) e `Conjure Voxel` (6); `INSTANCE` (7), `VARIANT_CACHE` IdentityHashMap (10/14/17) e `SUBSEQUENT_GLYPHS` (89) no init estático. Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.ConjureVoxelEffect`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolveEntity` e `onResolveBlock` exigem `ServerLevel` (`instanceof` 1/4 e 1/8). Lêem duração (29/22), contagem de `AugmentSplit` (39/32), `clampAmplifyLevel` (47/40), tamanho (55/48) e `getWaterPower` (62/55); com Split > 0 (69/75) chamam `createSplitVoxels` (103/96), senão `createVoxel` (131/124).

3. **Efeitos primários e secundários:** cria `BaseVoxelEntity`/`WaterVoxelEntity`/`ArcaneVoxelEntity`, aplica `applyVoxelSize` (141/134), `setResolver` (178/187/171), `setCaster` (236/199), `setCasterWaterPower` (258) e `setNoGravityCustom(true)` (303) ou `(false)` (325), com `addFreshEntity` (207/297/333). `makeChildContext` + `setCanceled(true)` (158/165 e 192/199) transferem efeitos seguintes para a entidade. `getDuration()` = `(durationMultiplier > 0 ? durationMultiplier : 1) * 1200` convertido para int (`dconst_0` 6, `dconst_1` 11, `1200.0d` 13). `getVoxelSize()` usa limites com `0.1875f` (10/12). `resolveVariantFromContext` consome o próximo efeito (13/20/28/36/43/57) e `VARIANT_CACHE` memoiza variantes por `AbstractEffect`. `SUBSEQUENT_GLYPHS` inclui Conjure Water, Ignite, Wind Shear, Conjure Terrain, Cold Snap, Discharge e Conjure Blight (init estático, 22–89).

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–1 = `iconst_5`; `defaultTier()` 0–3 = `SpellTier.ONE`; `getSchools()` 0–6 = `MANIPULATION`; `getCompatibleAugments()` = Amplify (0), ExtendTime (3), Split (6). `addDefaultAugmentLimits()` declara Amplify=2 (`iconst_2` 7) e Split=3 (`iconst_3` 24). `clampAmplifyLevel` usa `Math.min(...,2)` (`iconst_2` 10); `createSplitVoxels` limita a 3 (`iconst_3` 0).

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `ConjureVoxelEffect.onResolve*` → `BaseVoxelEntity`/`WaterVoxelEntity`/`ArcaneVoxelEntity` → `addFreshEntity` → `SpellResolver` filho. `getSubsequentEffectGlyphs()` e `resolveVariantFromContext` ligam sete efeitos seguintes; `getWaterPower` lê atributo do caster (13/25).

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE`, `VARIANT_CACHE` e `SUBSEQUENT_GLYPHS`. `N/A` para NBT do glyph: duração, resolver e variante vivem na entidade.

7. **Interoperabilidade e design de perks:** observáveis são duração, Split/Amplify/ExtendTime e o mapeamento de sete efeitos seguintes. Um perk não deve reutilizar a entidade do provider como origem independente de voxels; sem contrato mutador demonstrado, fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.ConjureVoxelEffect` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Corpo das entidades de voxel, atributo de água, ciclo de vida e custo de performance: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
