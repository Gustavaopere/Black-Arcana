# Ars Elemental 0.7.12.1 — Spike

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @48, `EffectSpike.INSTANCE`, mana padrão 30, tier TWO. `data/ars_elemental/recipe/glyph_spike.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `minecraft:pointed_dripstone` + `minecraft:netherite_ingot` + `ars_nouveau:earth_essence`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_spike`; classe `alexthw.ars_elemental.common.glyphs.EffectSpike`, construtor offsets 0–5 com `ldc spike`/`Spike` e delegação a `ElementalAbstractEffect.<init>`; `INSTANCE` no init estático offsets 0–10; registro incondicional em `registerGlyphs()` offsets 48–51 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` usa `entity.getOnPos().below(3)` e exige bloco `isAir()` (offsets 0–30) para invocar `summonSpike` com a posição do alvo; `onResolveBlock` usa `getBlockPos().below(-3)` com o mesmo gate `isAir()` (offsets 0–30 do método de bloco). Em ambos, cria `EnchantedDripstoneEntity` e registra via `addFreshEntity`.
3. **Efeitos primários e secundários:** `summonSpike` calcula dano `DAMAGE.get() + AMP_VALUE.get()*ampMultiplier` e escolhe `IceSpikeEntity` quando `CompatUtils.waterCheck(resolver)` é verdadeiro, senão `DripstoneSpikeEntity` (offsets 0–70), posiciona a entidade e a registra. `EnchantedDripstoneEntity.<init>(level,pos,resolver,stats)` recebe `setHurtsEntities(dano, GENERIC_INT.get())` (offsets 60–90) e o spell é propagado via `ShapersFocus.tryPropagateEntitySpell` (offset 100). Dano de queda escala com altura até o limite configurado.
4. **Parâmetros e fórmulas exatos:** mana default `30`; `SpellTier.TWO`; escolas `ELEMENTAL_EARTH` + `ELEMENTAL_WATER`; augments `Amplify`, `Dampen`, `AOE`, `Pierce`, `ExtendTime`, `Randomize`, `Fortune`, com limite `Amplify=2`. `buildConfig` offsets 7–39: `addDamageConfig(8.0)`, `addAmpConfig(2.5)`, `addExtendTimeConfig(10)` e `addGenericInt(40, "maxFallDamage", ...)`. Descrições de augment: AOE aumenta largura, Pierce altura, ExtendTime retrasa retração. `below(3)`, `above(2)` e o limite `40` são constantes declaradas.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectSpike.onResolveEntity|onResolveBlock` → `summonSpike` → `CompatUtils.waterCheck` → `IceSpikeEntity|DripstoneSpikeEntity` → `addFreshEntity`; ramo perpendicular `EnchantedDripstoneEntity` → `setHurtsEntities` → `ShapersFocus.tryPropagateEntitySpell`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; posições derivadas do hit, resolver e stats propagados às entidades. `N/A` para NBT/sincronização/reload próprios, com justificativa. Estado das espadas pertence às entidades.
7. **Interoperabilidade e design de perks:** observáveis são o gate `isAir` e o deslocamento `below(3)`, a escolha gelo/dripstone por `waterCheck`, a fórmula de dano, o limite `maxFallDamage=40`, os augments AOE/Pierce/ExtendTime e a propagação via ShapersFocus. Um perk não deve duplicar entidades nem ignorar o limite de queda. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Corpo de `IceSpikeEntity`/`DripstoneSpikeEntity`/`EnchantedDripstoneEntity`, escala real de queda, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Spike

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_spike` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Spike**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 30.
- **Schools:** Earth, Water.
- **Compatible augments:** Amplify, Dampen, AoE, Pierce, Extend Time, Randomize, Fortune.
- **Provider-specific defaults/limits:** damage 8; amplify 2.5; extend 10; maxFallDamage 40; Amplify limit 2.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe fonte:** [`EffectSpike.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectSpike.java) pin fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d, não igualdade criptográfica source/JAR.
- **Ramos:** em entidade procura chão nos 3 blocos próximos abaixo; em bloco procura posições de `i=-1..2`. Ao encontrar suporte cria `DripstoneSpikeEntity` ou `IceSpikeEntity` quando `CompatUtils.waterCheck(resolver)`. Sem suporte cria `EnchantedDripstoneEntity` em queda, com `setHurtsEntities(damagePerDistance,GENERIC_INT.get())`.
- **Escala:** `damagePerDistance=DAMAGE.get()+AMP_VALUE.get()*ampMultiplier`, defaults 8+2.5*amp; `addGenericInt` default 40 marca teto de dano de queda, cuja aplicação real é responsabilidade da `EnchantedDripstoneEntity`. Amplify limit 2. **Perks:** hit de spike persistente e dano de caída são executores diferentes, e spawn não equivale a hit confirmado.
- **Estado:** ✅ símbolo/assinatura reais e ID registral física; ⚠️ config, helper, entidade e Survival runtime pendentes; ⛔ perks RPG/adapters não implementados nem comprovados, settlement/cast pertence ao Ars.

---
