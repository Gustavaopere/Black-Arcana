# Ars Zero 2.0.2 — Temporal Context Form

**Adendo binário 2026-10-13:** ✅ `ars_zero:temporal_context_form` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Temporal Context Form.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page.
- **Papel semântico publicado:** resolves a later phase from prior-phase output; staff Tick/End context.
- **Fronteira de integração Black Arcana:** provider-native multiphase authority; do not duplicate context engine.
- **Leitura restrita:** Contexto de fases Begin/Tick/End do dispositivo; não atribuir snapshots, persistence ou hooks além do texto público.
- **Posição editorial:** 1/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** forma de cast (AbstractCastMethod); ID `ars_zero:temporal_context_form`; classe `com.github.ars_zero.common.glyph.TemporalContextForm`; litais `temporal_context_form` (offset 1) e `Temporal Context Form` (6) via `ArsZero.prefix` (3); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.TemporalContextForm`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onCast` delega a `resolveFromStoredContext` (7); as sobrecargas de bloco/entidade fazem o mesmo (UseOnContext 19, BlockHitResult 10, onCastOnEntity 10). `resolveFromStoredContext` obtém `IMultiPhaseCaster.from` (35) e `getCastContext` (51), extrai a fase com `WrappedSpellResolver.extractPhase` (180) e só trata `SpellPhase.TICK` (208) ou `END` (216), clonando o contexto (294/499), criando novo resolver (502), chamando `onResolveEffect` (519) e `triggerResolveEffects` (538).

3. **Efeitos primários e secundários:** não cria dano ou bloco próprio; redireciona a resolução para o contexto temporal de fases anteriores. Lê `BlockEntity` do caster (78), `BlockPos`/`Vec3.atCenterOf` (90/97) e, para turrets, `BasicSpellTurret.FACING` (107/124) convertido por `directionToYaw` (134) e `directionToPitch` (141). `computeTargetPositions`coleta entidades vivas (22/35), posições de `BlockGroupEntity` (59) e transforma coordenadas locais com `SpellResult.transformLocalToWorld` (250). `triggerResolveEffects` instala `TemporalContextTimeline` (75/88) e `resolveSound` (95).

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–1 = `iconst_0`; `getCompatibleAugments()` 0–3 = `Set.of()` (vazio). Não declara `defaultTier()` nem `getSchools()`; os valores herdados do host Ars Nouveau 5.13.5 são ONE (`AbstractSpellPart.defaultTier`, offset 0) e conjunto vazio (`getSchools`, offsets 0–8). Nenhum limite de augment é declarado nesta classe.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `TemporalContextForm.onCast*` → `IMultiPhaseCaster/MultiPhaseCastContext` → `WrappedSpellResolver.extractPhase` → `SpellPhase.TICK/END` → `SpellContext.clone` → `SpellResolver.onResolveEffect`/`triggerResolveEffects` → `TemporalContextTimeline`. Nenhum consumidor Black Arcana é criado.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; campo `INSTANCE` e init estático. `N/A` para NBT do glyph, com justificativa: o estado temporal vive em `MultiPhaseCastContext`/`SpellResult`, não na instância registrada.

7. **Interoperabilidade e design de perks:** observável é apenas o redirecionamento dependente de fase (TICK/END) e a lista de posições-alvo. Um perk não deve tratar o contexto do provider como fonte independente de procs nem duplicar o resolver; sem contrato mutador seguro demonstrado, permanece fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.TemporalContextForm` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Corpo de `IMultiPhaseCaster`, `MultiPhaseCastContext`, `WrappedSpellResolver` e `TemporalContextTimeline`, bem como custo, ciclo de vida e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
