# Ars Zero 2.0.2 — Conjure Blight

**Adendo binário 2026-10-13:** ✅ `ars_zero:effect_conjure_blight` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Conjure Blight.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page + exact 2.0.2 world-safety fixes.
- **Papel semântico publicado:** places damaging Blight liquid; exact release applies claim/world-bound checks.
- **Fronteira de integração Black Arcana:** **not** Black Arcana Corruption; preserve claim/world safety and provider identity.
- **Leitura restrita:** Blight liquid danoso e controles de world/claim no 2.0.2; Blight não é Corruption/Strain/Arcane Danger do Black Arcana.
- **Posição editorial:** 10/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** efeito (AbstractEffect) de praga líquida; ID `ars_zero:effect_conjure_blight`; classe `com.github.ars_zero.common.glyph.EffectConjureBlight`; construtor privado com litais `effect_conjure_blight` (1) e `Conjure Blight` (6) via `ArsZero.prefix` (3); `INSTANCE` não é `static final` nesta classe. Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.EffectConjureBlight`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolveEntity` exige `ServerLevel` (1/4), obtém a entidade (18), usa `SpellStats.isSensitive` (25) para escolher a origem (blockPosition 41 / Direction 44) e chama `placeBlight` (47). `onResolveBlock` exige `ServerLevel` (1/8), lê `getAoeMultiplier` (19), `getBlockPos` (26), `getBuffCount(AugmentPierce)` (37), `SpellUtil.calcAOEBlocks` (40), itera os blocos (47–66) e usa `getDirection` (87) antes de `placeBlight` (90).

3. **Efeitos primários e secundários:** `placeBlight` verifica jogador (3), `BlockUtil.destroyRespectsClaim` (9), `ServerLevel.isInWorldBounds` (19), `getBlockState` (29/70), cria `LiquidBlockContainer` (43/51), consulta `canPlaceLiquid` (82) e resolve o fluido via `DeferredHolder` (73/76/97). O efeito é a colocação de líquido de praga; o julgamento de claims aparece no bytecode, mas a config/política efetiva não foi testada.

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–2 = `bipush 100`; `defaultTier()` = THREE; `getSchools()` = NECROMANCY; `getCompatibleAugments()` = AOE (7), Pierce (13), Sensitive (19); `addDefaultAugmentLimits()` chama o pai (2) e declara Sensitive=1 (12).

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `EffectConjureBlight.onResolve*` → `placeBlight` → `BlockUtil.destroyRespectsClaim`/`LiquidBlockContainer.canPlaceLiquid`/`DeferredHolder` de fluido. Também é um dos sete efeitos seguintes de `ConjureVoxelEffect`.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; campo `INSTANCE` (não `final` no bytecode). `N/A` para NBT: o estado do líquido pertence ao bloco/mundo.

7. **Interoperabilidade e design de perks:** observáveis são AOE/Pierce/Sensitive, a escolha NECROMANCY e os gates de claim. Um perk não deve despejar praga ignorando `WorldEffectPolicy`/claims; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.EffectConjureBlight` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Identidade do fluido, comportamento de `LiquidBlockContainer`, config de praga e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
