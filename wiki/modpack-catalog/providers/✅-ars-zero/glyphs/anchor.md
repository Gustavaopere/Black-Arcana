# Ars Zero 2.0.2 — Anchor

**Adendo binário 2026-10-13:** ✅ `ars_zero:anchor_effect` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Anchor.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page + 2.0.2 live-context fix.
- **Papel semântico publicado:** moves/anchors entities relative to caster; participates in temporal context.
- **Fronteira de integração Black Arcana:** movement/state authority remains Ars Zero.
- **Leitura restrita:** Movimentação/ancoragem relativas ao caster e contexto temporal; registrar apenas a semântica publicada.
- **Posição editorial:** 6/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** efeito (AbstractEffect) de reposicionamento; ID `ars_zero:anchor_effect`; classe `com.github.ars_zero.common.glyph.AnchorEffect`; litais `anchor_effect` (1) e `Anchor` (6); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.AnchorEffect`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolveEntity` e `onResolveBlock` saem no cliente (`isClientSide` 1), obtêm `IMultiPhaseCaster.from` (45) e `getCastContext` (58) e percorrem a lista de `SpellResult` (72–113). A operação depende do contexto temporal de múltiplas fases.

3. **Efeitos primários e secundários:** `getRepositionResult` usa Sensitive (1), `Player.getYRot` (10), `getXRot` (16), `getEyePosition` (23), `SpellResult.casterYaw/casterPitch` (34/40) e o tipo de caster (66/71), incluindo `TileCaster` (86). `canAnchorPlayer` consulta `ModConfigSpec$BooleanValue.get` (7–16), `canInteractWithPlayer` (25) e `ServerPlayer.hasPermissions` (43). `canMoveToPosition` verifica `AbstractGeometryProcessEntity.isBuilding` (13), `BlockImmutabilityUtil.isBlockImmutable` (28) e `BlockState.blocksMotion` (41). `restoreEntityPhysics` reconstrói resultados a partir de UUIDs e posições (20/31/46/50/65).

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–1 = `iconst_0`; `defaultTier()` = TWO; `getSchools()` = MANIPULATION; `getCompatibleAugments()` = Amplify (0), Dampen (3), Sensitive (6), Extract (9). `addAugmentCostOverrides()` chama a implementação pai (2) e define override de custo de Extract = 0 (`iconst_0` 12).

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `AnchorEffect.onResolve*` → `IMultiPhaseCaster`/`MultiPhaseCastContext` → `getRepositionResult` → `SpellResult`; `canAnchorPlayer` e `canMoveToPosition` são gates. Nenhum consumidor Black Arcana é criado.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` estático. `N/A` para NBT: posições e UUIDs são mantidos no contexto de cast/resultado.

7. **Interoperabilidade e design de perks:** observáveis são os gates de permissão/config, o reposicionamento por rotação da câmera e os filtros de bloco. Um perk não deve mover entidades ignorando `blocksMotion`/imutabilidade; não há contrato mutador seguro demonstrado.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.AnchorEffect` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Corpo de `IMultiPhaseCaster`, config de ancoragem, permissões efetivas, claims e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
