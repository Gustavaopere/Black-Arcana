# Ars Zero 2.0.2 — Convergence

**Adendo binário 2026-10-13:** ✅ `ars_zero:effect_convergence` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Convergence.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page.
- **Papel semântico publicado:** concentrates mana; can charge Source jars or modify Explosion/Conjure Water combinations.
- **Fronteira de integração Black Arcana:** Ars mana/Source authority; never second-credit Source.
- **Leitura restrita:** Concentração de mana e interação com Source jars, Explosion e Conjure Water; não gerar crédito duplo.
- **Posição editorial:** 8/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** efeito (AbstractEffect) de convergência com ISubsequentEffectProvider; ID `ars_zero:effect_convergence`; classe `com.github.ars_zero.common.glyph.convergence.EffectConvergence`; litais `effect_convergence` (1) e `Convergence` (6); `INSTANCE` (7) e `ResourceLocation[]` estático (11/32) no init. Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.convergence.EffectConvergence`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolve` exige servidor (1), usa `safelyGetHitPos` (26) e testa efeitos seguintes com `hasEffect(EffectExplosion)` (34/36) e `hasEffect(EffectConjureWater)` (63/65); cria `EntityHitResult`/`BlockHitResult` (88/119) e chama `ChargerHelper.handlePlayerCharger` (112) para carregadores.

3. **Efeitos primários e secundários:** `ExplosionConvergenceHelper.handleExplosionConvergence` (54) e `WaterConvergenceHelper.handleWaterConvergence` (81) implementam as convergências descritas (mega-explosão e área inundada). `consumeFirstConjureWaterEffect` clona o contexto (1), percorre os próximos efeitos (6–25) e consome o primeiro `EffectConjureWater` (34). `updateTemporalContext` lê a tag `ars_zero:turret_pos` (16/49) como long (51), converte em `BlockPos.of` (58), obtém o `BlockEntity` (67) e deriva um `IMultiPhaseCaster` (74/82). `triggerResolveEffects` instala `ConvergenceTimeline` (18/25) e `createStaticEmitter` (34).

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–3 = `sipush 200`; `defaultTier()` = THREE; `getSchools()` = MANIPULATION; `getCompatibleAugments()` = `augmentSetOf` com array de tamanho 0 (`iconst_0` 1), portanto vazio. Nenhum limite de augment é declarado.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `EffectConvergence.onResolve` → `ExplosionConvergenceHelper`/`WaterConvergenceHelper`/`ChargerHelper`; `getSubsequentEffectGlyphs()` e `consumeEffect` ligam Explosion e Conjure Water; a tag `ars_zero:turret_pos` liga turrets ao contexto multi-fase.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` e array estático de ResourceLocations. `N/A` para NBT do glyph: a tag `ars_zero:turret_pos` pertence ao turret, não ao glyph.

7. **Interoperabilidade e design de perks:** observáveis são os dois efeitos convergíveis, o custo 200 e o vínculo com turrets. Um perk não deve disparar explosão ou água fora do contexto consumido; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.convergence.EffectConvergence` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Corpo dos helpers de convergência, tags efetivas, custo debitado, claims e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
