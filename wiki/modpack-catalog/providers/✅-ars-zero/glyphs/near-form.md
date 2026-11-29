# Ars Zero 2.0.2 — Near Form

**Adendo binário 2026-10-13:** ✅ `ars_zero:near_form` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Near Form.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page.
- **Papel semântico publicado:** resolves one block ahead of look direction.
- **Fronteira de integração Black Arcana:** targeting overlap only; no BA targeting takeover.
- **Leitura restrita:** Posicionamento em um bloco à frente da direção do olhar; alcance e condições reais não confirmados no registry.
- **Posição editorial:** 2/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** forma de cast (AbstractCastMethod); ID `ars_zero:near_form`; classe `com.github.ars_zero.common.glyph.NearForm`; litais `near_form` (1) e `Near` (6) via `ArsZero.prefix` (3); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.NearForm`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onCast` → `performNearCast` (9); `onCastOnEntity` (12), `onCastOnBlock`/UseOnContext (26) e `onCastOnBlock`/BlockHitResult (11) convergem para o mesmo método. Não há gate de servidor próprio nesta classe; a branch de resolução pertence ao `SpellResolver` do host.

3. **Efeitos primários e secundários:** `performNearCast` calcula `distancia = 1.0 + ampMultiplier*0.5` (`dconst_1` 0, `getAmpMultiplier` 6, `0.5d` 9, `dmul` 12, `dadd` 13) e o alvo `eyePosition + lookAngle.scale(distancia)` (18/24/35/38). Constrói `BlockHitResult` via `Direction.getNearest` (58), `BlockPos.containing` (65) e construtor com `miss=false` (`iconst_0` 80; chamada 81); dispara `SpellResolver.onResolveEffect` (91) e `triggerResolveEffects` (103), com `NearTimeline` (18/25), `createStaticEmitter` (34) e `ConfiguredSpellSound.playSound` (70).

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–1 = `iconst_0`; `getCompatibleAugments()` = `AugmentAmplify` (0), `AugmentDampen` (3), `Set.of` (6). Sem `defaultTier()`/`getSchools()` próprios: herdam ONE e conjunto vazio do host 5.13.5. A descrição do livro declara 1 bloco por padrão; o literal `1.0` e o fator `0.5` são bytecode, não config medida.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `NearForm.onCast*` → `performNearCast` → `SpellResolver.onResolveEffect`/`triggerResolveEffects` → `NearTimeline` + partículas/som. Nenhum consumidor Black Arcana é criado.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` estático. `N/A` para NBT: o glyph apenas produz um `HitResult` transitório.

7. **Interoperabilidade e design de perks:** observáveis são distância, augments Amplify/Dampen e o `BlockHitResult` sintético. Black Arcana não deve abrir um segundo caminho de targeting; sem hook mutador demonstrado, fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.NearForm` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Implementação de `NearTimeline`, configs de partícula/som, custo debitado e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
