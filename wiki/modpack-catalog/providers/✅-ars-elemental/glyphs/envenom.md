# Ars Elemental 0.7.12.1 — Envenom

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @42, `EffectEnvenom.INSTANCE`, mana padrão 20, tier TWO. `data/ars_elemental/recipe/glyph_envenom.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `minecraft:poisonous_potato` + `minecraft:fermented_spider_eye` + `minecraft:suspicious_stew`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_envenom`; classe `alexthw.ars_elemental.common.glyphs.EffectEnvenom`, construtor offsets 0–8 com `envenom` / `Envenom` → `ElementalAbstractEffect`, `INSTANCE` no init estático offsets 0–10; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 42–45. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige `LivingEntity` (offsets 1–16) e `canDamage(living, stats, context, resolver, entity)` verdadeiro (offset 31–34). A partir daí há dois ramos: com `MobEffects.POISON` ativo (offsets 39–95) ou sem ele (offsets 97–151).
3. **Efeitos primários e secundários:** no ramo com poison, o código **muta a própria instância** de `SpellStats`: `setAmpMultiplier(poison.getAmplifier()/2F + stats.getAmpMultiplier())` (offsets 56–69), aplica `ModPotions.VENOM` e remove `MobEffects.POISON` (offsets 75–88). Essa mutação é observável por listeners `EffectResolveEvent.Pre/Post` subsequentes e não é um buff genérico somável. No ramo sem poison, aplica `VENOM` somente quando o tipo pertence a `EntityTypeTags.IGNORES_POISON_AND_REGEN` ou é `Spider` com `CompatUtils.earthCheck(resolver)` verdadeiro; caso contrário aplica `MobEffects.POISON` (offsets 97–151). A aplicação é tentativa via `applyConfigPotion`, não prova de efeito aceito.
4. **Parâmetros e fórmulas exatos:** mana default `20`; `SpellTier.TWO`; escola `ELEMENTAL_EARTH`; augments = `getPotionAugments()`. `buildConfig` offsets 2–25: `addPotionConfig(5)`, `addExtendTimeConfig(5)`, `addAmpConfig(5.0)`. `getBaseDuration()` usa `POTION_TIME` com fallback `30`; `getExtendTimeDuration()` usa `EXTEND_TIME` com fallback `8`. Fórmula de conversão: `novoAmpMultiplier = amplifierPoison / 2F + ampMultiplierAnterior`. Config efetiva e tags instaladas: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectEnvenom.onResolveEntity` → `canDamage` → `SpellStats.setAmpMultiplier` → `applyConfigPotion(VENOM|POISON)` → `removeEffect(POISON)` → `CompatUtils.earthCheck`. Nenhum callback Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; a mutação de `SpellStats` é estado transitório compartilhado com o restante da resolução; efeitos ficam no alvo. A classe declara apenas campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são o gate `canDamage`, a presença de POISON, a mutação de `SpellStats`, os valores 5/5/5, os fallbacks 30/8 e o gate `earthCheck`. Um perk não deve reConverter o mesmo poison, somar o amp duas vezes nem assumir que `VENOM` foi aplicado sem checar o ramo. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config efetiva, tags, implementação de `VENOM`, ordem de listeners de `SpellStats`, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Envenom

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_envenom` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Envenom**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 20.
- **Schools:** Earth.
- **Compatible augments:** Extend Time, Duration Down, Amplify.
- **Provider-specific defaults/limits:** potion 5s; extend 5; amplify 5.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Source commit:** [`EffectEnvenom.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectEnvenom.java) na versão de código fixada, não prova binária dos métodos no JAR.
- **Transformação:** em `onResolveEntity`, alvo vivo admissível com POISON existente converte a Venom: antes chama `spellStats.setAmpMultiplier(poison.getAmplifier()/2F + spellStats.getAmpMultiplier())`, aplica `ModPotions.VENOM` e remove `MobEffects.POISON`. Isto **muta a instância SpellStats**, relevante para listeners `EffectResolveEvent.Pre/Post`.
- **Sem poison prévio:** aplica POISON comum, exceto quando tipo ignora poison/regeneration ou é Spider e `CompatUtils.earthCheck(resolver)` é true, então aplica VENOM. Config default `addPotionConfig(5)` e `addExtendTimeConfig(5)`, mas getters em estado não configurado retornam 30/8; o valor deploy deve ser lido da config efetiva.
- **Perks:** amplificação pelo poison anterior não é buff genericamente somável para outros efeitos. Hooks devem controlar mutação persistente do SpellStats ao longo da cadeia e evitar segunda conversão/consumo do status.
- **Status:** ✅ objeto com ID de JAR física comprovada e source observado; ⚠️ runtime, API host, config deploy e controle de claims ainda condicionados; ⛔ nenhum adapter RPG implementado, sem duplicação de settle/hit/Source/mana.


---
