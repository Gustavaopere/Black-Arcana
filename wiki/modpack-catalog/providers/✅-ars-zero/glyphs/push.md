# Ars Zero 2.0.2 — Push

**Adendo binário 2026-10-13:** ✅ `ars_zero:push_effect` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Push.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page.
- **Papel semântico publicado:** forced movement opposite Pull semantics.
- **Fronteira de integração Black Arcana:** movement/CC overlap; preserve provider cast causality.
- **Leitura restrita:** Deslocamento forçado em oposição a Pull; vetores, massa, resistência e exceções não estão comprovados.
- **Posição editorial:** 3/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** efeito (AbstractEffect) de impulse; ID `ars_zero:push_effect`; classe `com.github.ars_zero.common.glyph.PushEffect`; litais `push_effect` (1) e `Push` (6); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.PushEffect`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolveEntity` retorna no cliente (1–7), obtém a entidade (9) e exige não-nulo (16–19). `getBuffCount(AugmentExtract)` (25) escolhe a direção: > 0 usa o vetor caster→alvo (31–77), senão `getLookAngle` (83).

3. **Efeitos primários e secundários:** direção Extract = `normalize(target.position + (0, bbHeight/2, 0) - (caster.position + (0, eyeHeight, 0)))` (`fconst_2` 58, `normalize` 74). `getBuffCount(AugmentRandomize)` (93) aciona `applySpread`, com ângulo `level*10.0d` convertido por `Math.toRadians` (2–8) e rotações aleatórias aplicadas por `Vec3.yRot`/`xRot` (45/50). Força = `1.5d + ampMultiplier*0.5d` (117/126/129/133); aplica `setDeltaMovement` (149), `hurtMarked=true` (154/155) e `fallDistance=0` (160). Som `ModSounds.EFFECT_PUSH` (195) com volume `0.95f + random*0.1f` (164/175) e pitch `1.0f` (207).

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–2 = `bipush 25`; `defaultTier()` = ONE; `getSchools()` = ELEMENTAL_AIR; `getCompatibleAugments()` = Amplify (0), Dampen (3), Randomize (6), Extract (9); `addDefaultAugmentLimits()` declara Extract=1 (`iconst_1` 7).

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `PushEffect.onResolveEntity` → `Entity.setDeltaMovement`/`hurtMarked`/`fallDistance` + `Level.playSound`. Nenhum consumidor Black Arcana é criado.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` e descrições de augment em `addAugmentDescriptions` (184/189/194/199). `N/A` para NBT: o impulse é transitório.

7. **Interoperabilidade e design de perks:** observáveis são direção, força, Randomize, Extract e o som. Um perk não deve aplicar impulse duplicado nem substituir a autoridade de movimento do provider; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.PushEffect` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Colisões, ataques induzidos por `hurtMarked`, config de som e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
