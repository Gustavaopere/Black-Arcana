# Ars Elemental 0.7.12.1 — Nullify Defense

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @234, `EffectNullify.INSTANCE`, mana padrão 1000, tier THREE. `data/ars_elemental/recipe/glyph_nullify_defense.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `minecraft:nether_star` + 2 × `ars_elemental:mark_of_mastery` + `minecraft:netherite_block`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_nullify_defense`; classe `alexthw.ars_elemental.common.glyphs.EffectNullify`, construtor offsets 0–5 com `ldc nullify_defense`/`Nullify Defense` e delegação a `ElementalAbstractEffect.<init>`; `INSTANCE` no init estático offsets 0–10; registro incondicional em `registerGlyphs()` offsets 234–237 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` obtém a entidade do `EntityHitResult` (offsets 0–4), exige `instanceof LivingEntity` (offset 6–11) e escreve `invulnerableTime = 0` (offsets 18–22, `iconst_0`/`putfield`). Não há gate de dano aceito, potion ou config; não age em entidades não-vivas.
3. **Efeitos primários e secundários:** efeito único e imediato: zera o contador de invulnerabilidade do alvo vivo. Sem efeitos secundários observados no bytecode do glyph. Efeitos de qualquer `ModPotions` associados a este glyph não aparecem nesta classe.
4. **Parâmetros e fórmulas exatos:** mana default `1000` (`getDefaultManaCost`, `sipush 1000`); `SpellTier.THREE` (`defaultTier`); escola `NECROMANCY` (`getSchools`, `Set.of(NECROMANCY)`); `getCompatibleAugments()` retorna conjunto vazio. Sem `buildConfig` próprio: nenhuma constante de dano/potion configurável declarada nesta classe. A tolerância a `frame_skip_recipe=false` registrada no histórico 0.7.10.1 permanece afirmação histórica, não revalidada neste lote.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectNullify.onResolveEntity` → `LivingEntity.invulnerableTime = 0`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; o campo modificado pertence ao alvo. Classe stateless além de `INSTANCE`; `N/A` para NBT/sincronização/reload próprios, com justificativa. O valor escrito não é persistência do glyph.
7. **Interoperabilidade e design de perks:** observáveis são o gate de `LivingEntity`, a escrita direta de `invulnerableTime=0`, mana/tier/escola e a ausência de augments. Um perk não deve duplicar a escrita nem assuming dano; sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Receita de aprendizado, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Nullify Defense

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_nullify_defense` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Nullify Defense**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 1000.
- **Schools:** Necromancy.
- **Compatible augments:** none.
- **Provider-specific defaults/limits:** executable path sets target `invulnerableTime = 0`; learning recipe is separately config-gated and disabled by source default.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Nullify Defense does not remove armor, resistance or an immunity registry entry in this source path; it resets the vanilla LivingEntity post-hit invulnerability timer.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe:** [`EffectNullify.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectNullify.java), commit exato `fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d`, identidade estática do JAR físico já provada separadamente.
- **Única mutação do método:** se a entidade atingida é `LivingEntity`, faz `entity.invulnerableTime=0` sem dano, remoção de armor, quebra de invulnerabilidade absoluta, ou redução de resistance neste trecho. Custo mana default 1000, Tier III e nenhum augment.
- **Aquisição:** o registry do effect está presente no JAR, mas a receita de aprendizagem permanece default-disabled conforme checkpoint de config (`frame_skip_recipe=false`). Contagem semântica não garante disponibilidade Survival.
- **Perks:** zerar invulnerability frames não autoriza interferir em proteção PvP, de outros mods ou flags `isInvulnerable`. A saída do effect não é confirmação de hit/dano posterior; manter `fail-closed` para haste/double hit.
- **Estado:** ✅ fonte/métodos source-located, ID confirmada no JAR; ⚠️ código-fonte→bytes JAR não equivalentes comprovados, config/QA de host não validados; ⛔ hook e adapter de perks RPG/Black Arcana não aprovados, sem duplicar mana ou efeitos.

---
