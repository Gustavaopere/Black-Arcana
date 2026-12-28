# Ars Elemental 0.7.12.1 — Bubble Shield

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @6, `EffectBubbleShield.INSTANCE`, mana padrão 400, tier TWO. `data/ars_elemental/recipe/glyph_bubble_shield.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `minecraft:heart_of_the_sea` + `minecraft:prismarine_shard` + `ars_nouveau:bastion_pod` + `ars_nouveau:water_essence`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_bubble_shield`; classe `alexthw.ars_elemental.common.glyphs.EffectBubbleShield`, construtor offsets 0–8 com `bubble_shield` / `Bubble Shield` → `ElementalAbstractEffect`, `INSTANCE` no init estático offsets 0–10. Recipe `glyph_\u0001` + `ArsElemental.prefix`; registro incondicional em `registerGlyphs()` offsets 6–9. Provider/JAR/hashes: `ars_elemental`, `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes, Minecraft 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` (offsets 0–40) exige que `EntityHitResult.getEntity()` seja `LivingEntity` e que `CapabilityRegistry.getMana(living) != null`; somente então chama `applyConfigPotion(living, ModPotions.MANA_BUBBLE, stats)`. Alvo sem capability de mana termina sem o efeito. Não há root cast, dano próprio ou segunda checagem de seleção.
3. **Efeitos primários e secundários:** o efeito pedido é `ModPotions.MANA_BUBBLE`, aplicado via helper de potion configurável; a mitigação de dano e o débito de mana pertencem à implementação downstream desse efeito, que não foi auditada neste lote. `applyConfigPotion` é tentativa de aplicação, não prova de absorção aceita. Nenhum outro efeito, movimento ou modificação de mundo é emitido por esta classe.
4. **Parâmetros e fórmulas exatos:** mana default `400` (offsets 0–3); `SpellTier.TWO` (offsets 0–3); escola `SpellSchools.ELEMENTAL_WATER`; augments = `getPotionAugments()` (offsets 1–4). `buildConfig` offsets 2–30: `addDefaultPotionConfig`, `addAmpConfig(2.0)` e `absorption_cost` default `350` (config de absorção por dano mitigado, distinto do custo de cast). `getBaseDuration()` usa `POTION_TIME` com fallback `30`; `getExtendTimeDuration()` usa `EXTEND_TIME` com fallback `8`. Valores de config efetiva: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectBubbleShield.onResolveEntity` → `CapabilityRegistry.getMana` (gate) → `applyConfigPotion` → `ModPotions.MANA_BUBBLE` → implementação do efeito/entidade em Ars Nouveau. Nenhum handler Black Arcana é assumido.
6. **Autoria, estado e persistência:** autor Alexthw; owner/caster vem do `SpellContext` Ars; a classe é stateless além dos campos de config e não declara NBT, sincronização ou reload próprios: `N/A` com justificativa. Capability de mana é estado do provider, não deste glyph.
7. **Interoperabilidade e design de perks:** observáveis são o gate de capability, os quatro números de config (mana, amp, duration, absorption_cost), a escola e `getPotionAugments()`. Modificar absorção ou mana exigiria autoridade sobre o efeito e a capability do provedor, além de QA de nível 3; não há hook homologado. `NO_MUTATION`/fail-closed permanecem.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config implantada, conteúdo/efeito de `MANA_BUBBLE`, Survival, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Bubble Shield

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_bubble_shield` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Bubble Shield**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 400.
- **Schools:** Water.
- **Compatible augments:** Extend Time, Duration Down, Amplify.
- **Provider-specific defaults/limits:** potion 30s; extend 8; amplify 2; absorption_cost 350.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Bubble Shield only applies to a target with an Ars mana capability; its defensive mana consumption remains Ars-owned.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe:** [`EffectBubbleShield.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectBubbleShield.java), commit exato `fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d`, identidade estática do JAR físico já provada separadamente.
- **Admissão:** `onResolveEntity` exige `LivingEntity` com `CapabilityRegistry.getMana(livingEntity)!=null` para aplicar `ModPotions.MANA_BUBBLE` via `IPotionEffect.applyConfigPotion`. Um alvo sem mana capability pode terminar a resolução sem buff.
- **Defaults:** config `addDefaultPotionConfig`, `addAmpConfig(2)` e `addGenericInt(...350,..."absorption_cost")`. O valor 350 é **custo configurado de absorção** descrito pelo effect, não custo do cast (default mana=400). Nenhuma dedução de que o desconto 350 seja cobrado no momento deste glyph; a liquidação de shield exige inspeção do efeito downstream.
- **Perks:** RPG não deve conceder absorção a targets incapazes de portar mana nem debitar uma segunda fonte; o evento de EffectResolve não comprova dano mitigado.
- **Estado:** ✅ fonte/métodos source-located, ID confirmada no JAR; ⚠️ código-fonte→bytes JAR não equivalentes comprovados, config/QA de host não validados; ⛔ hook e adapter de perks RPG/Black Arcana não aprovados, sem duplicar mana ou efeitos.


---
