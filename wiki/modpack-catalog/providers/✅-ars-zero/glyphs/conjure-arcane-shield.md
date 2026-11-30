# Ars Zero 2.0.2 — Conjure Arcane Shield

**Adendo binário 2026-10-13:** ✅ `ars_zero:conjure_arcane_shield_effect` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Conjure Arcane Shield.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** exact 2.0.2 fixes confirm the active mechanic; older official 2.0.x cross-version notes describe barrier semantics.
- **Papel semântico publicado:** magic barrier/shield capability; exact 2.0.2 registry/cost values unverified.
- **Fronteira de integração Black Arcana:** barrier overlap only; provider barrier lifecycle remains external.
- **Leitura restrita:** Barreira/escudo mágico cuja existência está sustentada por correções 2.0.2 e semântica em notas anteriores; não extrapolar registry exato.
- **Posição editorial:** 12/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** efeito (AbstractEffect); ID `ars_zero:conjure_arcane_shield_effect`; classe `com.github.ars_zero.common.glyph.ConjureArcaneShieldEffect`; litais `conjure_arcane_shield_effect` (1) e `Conjure Arcane Shield` (6); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.ConjureArcaneShieldEffect`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolveEntity` exige `ServerLevel` (1/4), usa o centro da AABB da entidade (17/20) e chama `createShields` (33); `onResolveBlock` também exige `ServerLevel` (1/8), usa `BlockHitResult.getLocation` (17) e chama `createShields` (23).

3. **Efeitos primários e secundários:** `createShields` combina contagem de Split limitada a 3 (`iconst_3` 8), `getAoeMultiplier` (16), `getDurationMultiplier` (33), duração base `1200.0d` (49) com `Math.round` (55), `Math.max` (59), `getAmpMultiplier` (68), segundo `Math.max` (71) e fator `0.5f` (75). `enforceNearbyShieldCap` usa `AABB.inflate(256.0d)` (7/10), `getEntitiesOfClass` (19), ordenação por comparador (52–60) e `ArcaneShieldEntity.discard` (97) para limitar barreiras próximas.

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–2 = `bipush 50`; `defaultTier()` = TWO; `getSchools()` = MANIPULATION; `getCompatibleAugments()` = Amplify (0), ExtendTime (3), Split (6), AOE (9). `addDefaultAugmentLimits()` declara Split=3 (`iconst_3` 7) e AOE=1 (`iconst_1` 24). A descrição do livro atribui reflexividade a AOE e durabilidade a Amplify; os números acima são literais de bytecode, não config medida.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `ConjureArcaneShieldEffect.onResolve*` → `createShields` → `ArcaneShieldEntity` e `enforceNearbyShieldCap`. Nenhum consumidor Black Arcana é criado.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` estático. `N/A` para NBT: raio, durabilidade e contagem vivem na entidade de barreira.

7. **Interoperabilidade e design de perks:** observáveis são AOE, Split, Amplify, ExtendTime e o cap de 256 blocos. Um perk não deve duplicar barreiras nem ignorar o cap do provider; fail-closed sem hook mutador demonstrado.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.ConjureArcaneShieldEffect` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Corpo de `ArcaneShieldEntity`, comportamento reflexivo, claims/protection e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
