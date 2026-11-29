# Ars Zero 2.0.2 — Beam

**Adendo binário 2026-10-13:** ✅ `ars_zero:effect_beam` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Beam.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page + exact 2.0.2 lifetime change.
- **Papel semântico publicado:** repeated hit resolver with mana drain per hit.
- **Fronteira de integração Black Arcana:** continuous delivery/resource overlap; no double debit or second hit loop.
- **Leitura restrita:** Atingimento repetido com consumo de mana por acerto; loop, targets e contabilização financeira permanecem provider-owned.
- **Posição editorial:** 11/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** efeito (AbstractEffect) de feixe persistente; ID `ars_zero:effect_beam`; classe `com.github.ars_zero.common.glyph.EffectBeam`; litais `effect_beam` (1) e `Effect Beam` (6); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.EffectBeam`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolve` retorna no cliente (1), usa `safelyGetHitPos` (31) e `SableCompanion.projectOutOfSubLevel` (34) para hits em sub-levels, e distingue caster comum de `TileCaster` via `IWrappedCaster.getCasterType` (49–90). `getBeamAimTarget` cria `FakePlayer` (1), consulta `TurretHelper.findTurretAim` (33), `turretPos`/`facing` (45/50) e `BasicSpellTurret.getDispensePosition` (53).

3. **Efeitos primários e secundários:** `getBaseDamage()` retorna o default `0.5f` (`ldc` 106) quando `BEAM_BASE_DAMAGE` é nulo (offset 4), senão `DoubleValue.get()` (14) convertido para `float` (17–20); `getAmplifyDamageBonus()` usa o mesmo default `0.5f` (121) ou `BEAM_AMPLIFY_DAMAGE_BONUS.get()` (14) convertido para `float` (17–20). `onResolve` consulta ambos (374/381), usa `5.0d` (229), cria `EffectBeamEntity` (403) e registra em `ServerLevel.addFreshEntity` (499/796). Efeitos seguintes são convertidos em `SpellResult` com `SpellEffectType.RESOLVED` (162–181) e adicionados a `MultiPhaseCastContext.beginResults` (176/181). `updateTemporalContext` registra hits de beam (28–65).

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–2 = `bipush 50`; `defaultTier()` = THREE; `getSchools()` = MANIPULATION; `getCompatibleAugments()` = ExtendTime (0), Sensitive (3), Split (6), Dampen (9), AOE (12), Amplify (15). `addDefaultAugmentLimits()` declara Split=3 (7), Sensitive=1 (24), Dampen=1 (41) e Amplify=10 (`bipush 10` 58). Os danos `0.5f` são defaults declarados; valores consumidos dependem de config não verificada.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `EffectBeam.onResolve` → `EffectBeamEntity` → `addFreshEntity`; `FakePlayer`/`TurretHelper` e `SpellResult.fromHitResultWithCaster` conectam feixe, turrets e efeitos seguintes.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE`, `BEAM_BASE_DAMAGE` e `BEAM_AMPLIFY_DAMAGE_BONUS`. `N/A` para NBT do glyph: dano e duração vivem na entidade/config.

7. **Interoperabilidade e design de perks:** observáveis são dano base/bônus, seis augments e a ponte com efeitos seguintes. Um perk não deve somar procs por hit nem reutilizar o `FakePlayer` do provider como origem própria; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.EffectBeam` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Corpo de `EffectBeamEntity`, sub-levels/SableCompanion, turrets, valores de config efetivos e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
