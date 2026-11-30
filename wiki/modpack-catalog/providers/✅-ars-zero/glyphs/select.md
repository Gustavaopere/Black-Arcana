# Ars Zero 2.0.2 — Select

**Adendo binário 2026-10-13:** ✅ `ars_zero:select_effect` comprovado no JAR oficial/físico por [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242). Identidade agora **`COUNTED_EXACT` para o registro estático** (uma das 18 únicas). As afirmações antigas `COUNTED_RELEASE_BOUNDED` e “ID NÃO VERIFICADO” abaixo permanecem **históricas**; mana/config/Survival continuam ⚠️. [Dossiê 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md).


Estado: **✅ CATALOGADO como capacidade singular da release / `COUNTED_RELEASE_BOUNDED`** · **⚠️ registry binário, API e teste físico ainda condicionados**.

## Identidade com evidência pública

- **Nome exibido pelo provider:** Select.
- **Provedor autoritativo:** Ars Zero, mod ID `ars_zero`, sobre o ecossistema Ars Nouveau.
- **JAR físico documentado:** `ars_zero-1.21.1-2.0.2.jar`, NeoForge 1.21.1, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge `1377482 / 8703997`.
- **Evidência corrente na matriz original:** official current project page.
- **Papel semântico publicado:** marks/selects entities for temporal-context use.
- **Fronteira de integração Black Arcana:** selection/context overlap; not BA mark authority by default.
- **Leitura restrita:** Seleciona ou marca entidades para o contexto temporal; não é automaticamente o sistema de marcação do Black Arcana.
- **Posição editorial:** 4/12, sem representar um número de registro, classe ou API.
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

1. **Identidade e proveniência:** efeito (AbstractEffect) de seleção; ID `ars_zero:select_effect`; classe `com.github.ars_zero.common.glyph.SelectEffect`; litais `select_effect` (1) e `Select` (6); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.SelectEffect`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolveEntity` e `onResolveBlock` retornam imediatamente se `Level.isClientSide` (offset 1, branches 4–7). No servidor, `onResolveBlock` consulta `SpellStats.isSensitive` (44), posição do bloco (52) e verificações de claim/imutabilidade antes de montar o grupo.

3. **Efeitos primários e secundários:** `onResolveBlock` chama `BlockUtil.destroyRespectsClaim` (67), `BlockImmutabilityUtil.canBlockBeDestroyed` (77) e `SpellUtil.calcAOEBlocks` (109). `createBlockGroup` descarta posições fora do limite de construção (52), ar (68), imutáveis (76) e pistões pushable (84), agrupando o restante em um mapa (96/105). `calculateCenter` calcula a média dos centros de bloco com `+0.5d` em x/y/z (58/72/87) dividida pela quantidade (98). Nenhuma modificação de bloco é executada por esta classe.

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–1 = `iconst_0`; `defaultTier()` = ONE; `getSchools()` = MANIPULATION; `getCompatibleAugments()` = AOE (7), Pierce (13), Sensitive (19); `addDefaultAugmentLimits()` declara Sensitive=1 (`iconst_1` 7). `getBuffCount(AugmentPierce)` em 96 amplia a lista de blocos; o centro usa deslocamento `0.5d` por eixo.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `SelectEffect.onResolveBlock` → `BlockUtil.destroyRespectsClaim`/`BlockImmutabilityUtil`/`SpellUtil.calcAOEBlocks` → `BlockGroupEntity`. Nenhum consumidor Black Arcana é criado.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` estático. `N/A` para NBT do glyph: o grupo de blocos selecionado é uma entidade separada.

7. **Interoperabilidade e design de perks:** observáveis são seleção por AOE/Pierce/Sensitive e as verificações de claim/imutabilidade no bytecode. Um perk não deve contornar `WorldEffectPolicy` nem transformar seleção em mutação; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.SelectEffect` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Implementação de `BlockGroupEntity`, comportamento de claims efetivos e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
