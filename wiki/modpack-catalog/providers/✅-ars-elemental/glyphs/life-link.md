# Ars Elemental 0.7.12.1 — Life Link

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @30, `EffectLifeLink.INSTANCE`, mana padrão 30, tier THREE. `data/ars_elemental/recipe/glyph_life_link.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `minecraft:lead` + `sauce:anima_essence` + `minecraft:sculk_sensor`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_life_link`; classe `alexthw.ars_elemental.common.glyphs.EffectLifeLink`, construtor offsets 0–8 com `life_link` / `Life Link` → `ElementalAbstractEffect`, `INSTANCE` no init estático offsets 0–10; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 30–33. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige `LivingEntity` do `EntityHitResult` (offsets 1–16). A direção da ligação depende de `SpellStats.isSensitive()` (offsets 29–56): sem Sensitive, `entity=target` e `owner=shooter`; com Sensitive, a ordem é invertida. Com `resolver.hasFocus(ModItems.NECRO_FOCUS.get())` (offsets 61–73) usa `forceApplyPotion`; caso contrário `applyPotion` (offsets 81–102).
3. **Efeitos primários e secundários:** ambos os ramos aplicam `ModPotions.LIFE_LINK` nas duas entidades por meio de `com.alexthw.sauce.util.EntityCarryMEI` (offsets 10–69 do `applyPotion`): duas instâncias com o mesmo par `owner`/`entity`, uma em cada `LivingEntity.addEffect`. É uma única ligação compartilhada, não dois casts. O compartilhamento efetivo de dano/cura é implementado pelo efeito `LIFE_LINK` e seus handlers, que **não** foram auditados neste lote; os parâmetros `dmg_link`/`heal_link` são declarados, mas a forma de consumo em runtime permanece `NÃO VERIFICADO`.
4. **Parâmetros e fórmulas exatos:** mana default `30`; `SpellTier.THREE`; augments `ExtendTime`, `DurationDown`, `Sensitive` (offsets 1–26). `buildConfig` offsets 2–50: `addDefaultPotionConfig`, `dmg_link` default `0.5` em `[0,1]` e `heal_link` default `0.5` em `[0,1]`. Duração em ticks `getBaseDuration()*20 + getExtendTimeDuration()*stats.getDurationInTicks()`; `getBaseDuration()` fallback `30`, `getExtendTimeDuration()` fallback `8`. O construtor de `EntityCarryMEI` recebe os dois booleanos `false,true` no `applyPotion` observado (offsets 37–42 e 57–62). Config efetiva: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectLifeLink.onResolveEntity` → `SpellStats.isSensitive` / `resolver.hasFocus(NECRO_FOCUS)` → `forceApplyPotion|applyPotion` → `EntityCarryMEI` → `LivingEntity.addEffect` em ambas as entidades → handlers de `ModPotions.LIFE_LINK` (não auditados). Nenhum handler Black Arcana é assumido.
6. **Autoria, estado e persistência:** autor Alexthw; `owner` e `entity` são as duas UUIDs ligadas, com ordem inversível por Sensitive. A classe declara apenas campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa. Estado de ligação pertence ao efeito nas entidades.
7. **Interoperabilidade e design de perks:** observáveis são o gate de entidade, a inversão por Sensitive, o gate de Necrotic Focus, os dois fatores em `[0,1]`, a duração em ticks e as duas chamadas de `addEffect`. Um perk deve preservar ambas as UUIDs, consentimento/validade do alvo, atribuição de source e prevenção de ciclos; não deve reimplementar `LIFE_LINK` nem duplicar dano compartilhado. Não é a Vincular do Black Arcana. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config efetiva, handlers de `LIFE_LINK`, `EntityCarryMEI` do JAR aninhado, C2S/multiplayer e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Life Link

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_life_link` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Life Link**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 30.
- **Schools:** provider registry plus Necromancy added in post-init.
- **Compatible augments:** Extend Time, Duration Down, Sensitive.
- **Provider-specific defaults/limits:** potion 30s; extend 8.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Life Link remains an Ars/provider life-link effect and is not a Black Arcana Vincular contract.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe:** [`EffectLifeLink.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectLifeLink.java), commit exato `fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d`, identidade estática do JAR físico já provada separadamente.
- **Alvo e inversão:** `onResolveEntity` só age com `LivingEntity` que não é o caster. Sem Sensitive, `entity=target`/`owner=shooter`; com Sensitive inverte ambos. A mesma `EntityCarryMEI(LIFE_LINK,...,owner,entity)` é aplicada nas duas entidades para partilha futura, portanto não são dois casts.
- **Duração:** `ticks=getBaseDuration()*20+getExtendTimeDuration()*stats.getDurationInTicks()`, defaults configurados 30s+8s de extensão por helper. Com Necromancy Focus detectado por `resolver.hasFocus(ModItems.NECRO_FOCUS.get())` usa `forceAddEffect` em ambos, senão `addEffect`. O comportamento efetivo de compartilhamento de dano/cura fica no `LIFE_LINK` effect/handlers e precisa de auditoria separada.
- **Perks:** gates devem preservar as duas UUIDs, consentimento/validade do alvo, source attribution e prevenção de ciclos. Não reinterpretar este glyph como implementação da Vincular do Black Arcana nem duplicar dano.
- **Estado:** ✅ fonte/métodos source-located, ID confirmada no JAR; ⚠️ código-fonte→bytes JAR não equivalentes comprovados, config/QA de host não validados; ⛔ hook e adapter de perks RPG/Black Arcana não aprovados, sem duplicar mana ou efeitos.


---
