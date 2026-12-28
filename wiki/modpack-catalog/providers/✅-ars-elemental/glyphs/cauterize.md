# Ars Elemental 0.7.12.1 — Cauterize

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @72, `EffectCauterize.INSTANCE`, mana padrão 80, tier THREE. `data/ars_elemental/recipe/glyph_cauterize.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `ars_nouveau:fire_essence` + `ars_nouveau:abjuration_essence` + `minecraft:blaze_powder` + `minecraft:ghast_tear`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_cauterize`; classe `alexthw.ars_elemental.common.glyphs.EffectCauterize`, init estático offsets 0–14 com `cauterize` / `Cauterize` → `ElementalAbstractEffect`; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 72–75. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` (offsets 0–290) exige `LivingEntity` (offsets 8–16) e só prossegue para o cleanse se `attemptDamage(...)` retornar verdadeiro (offset 54); sem dano aceito, nada é removido. A descrição do livro declarava explicitamente que apenas efeitos curáveis com leite são alvo.
3. **Efeitos primários e secundários:** dano primário de fogo via `buildDamageSource` (fonte `DamageTypesRegistry.FLARE`, offset 177 do dump) e `attemptDamage` com `DAMAGE.get()`. Secundariamente, varre `getActiveEffects()` e remove `MobEffectCategory.HARMFUL` cujas curas contêm `EffectCures.MILK` (offsets 163–232), exceto quando o efeito pertence a `PotionEffectTags.DISPEL_DENY`; o ramo seguinte (offsets 241–280) também remove efeitos em `PotionEffectTags.DISPEL_ALLOW`. Dano e cleanse são o mesmo cast, não dois eventos independentes.
4. **Parâmetros e fórmulas exatos:** mana default `80` (offsets 0–3); `SpellTier.THREE`; escola `ELEMENTAL_FIRE`; `getCompatibleAugments()` = `Set.of()` vazio (offsets 0–3). `buildConfig` offsets 2–13: `addDamageConfig(3.0)`. O dano entregue a `attemptDamage` é `DAMAGE.get()` convertido para `float` (offsets 39–51); o resultado da tentativa é condicionante. Conteúdo das tags `DISPEL_DENY`/`DISPEL_ALLOW` no pack instalado: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectCauterize.onResolveEntity` → `attemptDamage` → `LivingEntity.getActiveEffects` → `Registries.MOB_EFFECT` + tags → `LivingEntity.removeEffect`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; alvo é a entidade do `EntityHitResult`, caster vem do resolver. Classe stateless além de `DAMAGE`; `N/A` para NBT/sincronização/reload próprios, com justificativa. Efeitos removidos são estado do alvo, não persistência deste glyph.
7. **Interoperabilidade e design de perks:** pontos observáveis são mana/tier, dano configurável, a fonte `FLARE`, as duas tags de dispel e o gate de dano aceito. Um perk que conceda cleanse sem dano aceito contradiz o bytecode; duplicar `attemptDamage` duplicaria o settle. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos reproduzíveis no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config efetiva, tags instaladas, imunidades específicas, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Cauterize

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_cauterize` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Cauterize**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 80.
- **Schools:** Fire.
- **Compatible augments:** none.
- **Provider-specific defaults/limits:** damage 3.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Cauterize damages first, then removes eligible effects according to harmful/milk-cure logic plus Ars dispel allow/deny tags.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe exata:** [`EffectCauterize.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectCauterize.java) fonte pinned 0.7.10.1, sem prova de byte-equality ao JAR.
- **Admissão:** `onResolveEntity` requer `LivingEntity`; `IDamageEffect.attemptDamage` com dano base de `DAMAGE.get()` default 3, fonte `DamageTypesRegistry.FLARE`. A cura de status só ocorre **quando o ataque é aceito**, e `canDamage` desta classe permite dano no próprio caster salvo health<=0.
- **Remoção de status:** remove efeito `MobEffectCategory.HARMFUL` curável com `EffectCures.MILK` salvo blacklist `PotionEffectTags.DISPEL_DENY`; o ramo `else if` também remove efeitos na whitelist `DISPEL_ALLOW`. Não equivale a `EffectDispel` genérico em todos os caminhos.
- **Perks:** dano de fogo e cleanse estão causalmente ligados, mas não são dois casts; callback de cura sem dano aceito não é respaldado pelo método.
- **Estado:** ✅ ID JAR + código exato no source commit; ⚠️ gameplay/config/host/auxiliares requerem confirmação; ⛔ adapter de perk RPG não implementado, sem duplicar status, mana ou dano.


---
