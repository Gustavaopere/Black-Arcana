# Ars Elemental 0.7.12.1 — Rage

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @78, `EffectRage.INSTANCE`, mana padrão 100, tier THREE. `data/ars_elemental/recipe/glyph_rage.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `ars_nouveau:fire_essence` + `sauce:anima_essence` + `ars_nouveau:wilden_horn` + `minecraft:red_carpet` + `minecraft:fermented_spider_eye`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_rage`; classe `alexthw.ars_elemental.common.glyphs.EffectRage`, construtor `(String,String)` offsets 0–3 delega a `ElementalAbstractEffect.<init>`; literais `rage`/`Rage` no init estático offsets 4–6; `INSTANCE` no offset 11; registro incondicional em `registerGlyphs()` offsets 78–81 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` obtém a entidade do hit (offsets 0–4), exige `instanceof Mob` (offsets 6–11) e aplica `applyConfigPotion((LivingEntity) mob, com.alexthw.sauce.registry.ModRegistry.RAGE, stats)` (offsets 12–26). Não afeta jogadores nem entidades não-`Mob`; não há gate de dano.
3. **Efeitos primários e secundários:** efeito único: aplicação do potion `RAGE` (registrado no módulo sauce) ao mob alvo via helper `applyConfigPotion`. Nenhum dano, cura ou movimento é resolvido por esta classe; comportamento do `RAGE` nos mobs pertence ao módulo sauce e **não foi auditado neste lote**.
4. **Parâmetros e fórmulas exatos:** mana default `100`; `SpellTier.THREE`; escolas `ELEMENTAL_FIRE` + `NECROMANCY` (`Set.of` de 2 elementos, offset 6); `getCompatibleAugments()` vazio. Sem `buildConfig` próprio. `getBaseDuration()` retorna literal `60` (offset 2) e `getExtendTimeDuration()` retorna literal `120` (offset 2) — constantes declaradas, não config medida.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectRage.onResolveEntity` → `applyConfigPotion(ModRegistry.RAGE)` → `LivingEntity.addEffect`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; alvo é o `Mob` do hit. Classe declara apenas `INSTANCE`; `N/A` para NBT/sincronização/reload próprios, com justificativa. Estado do potion pertence ao mob.
7. **Interoperabilidade e design de perks:** observáveis são o gate `Mob`, as durações literais 60/120, as escolas Fire+Necromancy, mana/tier e a ausência de augments. Um perk não deve aplicar `RAGE` a jogadores nem duplicar `addEffect`. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Implementação de `ModRegistry.RAGE` no JAR aninhado sauce, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Rage

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_rage` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Rage**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 100.
- **Schools:** Fire, Necromancy.
- **Compatible augments:** Extend Time, Duration Down, Amplify.
- **Provider-specific defaults/limits:** duration getter 60s; extend-time getter 120.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Source commit:** [`EffectRage.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectRage.java) na versão de código fixada, não prova binária dos métodos no JAR.
- **Alvo/status:** `onResolveEntity` só aplica potion provider `ModRegistry.RAGE` quando hit target é `Mob`; Player não passa nessa branch. A classe não altera IA ou dano diretamente, isso pertence ao MobEffect.
- **Duração:** o próprio `getBaseDuration()` retorna literal `60` e `getExtendTimeDuration()` retorna literal `120`; helper IPotionEffect define ticks com stats. Default mana 100, Tier III, `getPotionAugments()`; não inferir limite de controle para outros tipos sem ler o effect.
- **Perks:** evitar criar segunda camada de seleção de inimigos por observers; cada mudança de target no mob sob Rage não é cast original novo.
- **Status:** ✅ objeto com ID de JAR física comprovada e source observado; ⚠️ runtime, API host, config deploy e controle de claims ainda condicionados; ⛔ nenhum adapter RPG implementado, sem duplicação de settle/hit/Source/mana.

---
