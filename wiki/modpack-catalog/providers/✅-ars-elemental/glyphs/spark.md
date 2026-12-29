# Ars Elemental 0.7.12.1 — Spark

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @60, `EffectSpark.INSTANCE`, mana padrão 15, tier ONE. `data/ars_elemental/recipe/glyph_spark.json` · `ars_nouveau:glyph`. Inscrição com `exp=27` e `ars_nouveau:air_essence` + `#minecraft:wool` + `minecraft:iron_bars`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_spark`; classe `alexthw.ars_elemental.common.glyphs.EffectSpark`, construtor offsets 0–5 com `ldc spark`/`Spark` e delegação a `ElementalAbstractEffect.<init>`; `INSTANCE` no init estático offsets 0–10; registro incondicional em `registerGlyphs()` offsets 60–63 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige `LivingEntity` e `canDamage(...)` (offsets 0–40). Calcula dano `DAMAGE.get() + AMP_VALUE.get()*ampMultiplier + (isInWaterOrRain()?2:0)` (offsets 42–92, `iconst_2`), chama `attemptDamage(...)` (offset 100) e, **independentemente do retorno**, chama `applyConfigPotion(target, CompatUtils.airCheck(resolver)?ModPotions.LIGHTNING_LURE:ModPotions.SHOCKED_EFFECT, stats)` (offsets 110–150).
3. **Efeitos primários e secundários:** dano com fonte construída em `buildDamageSource`: se o shooter é `Player`, usa `ANFakePlayer.getPlayer(ServerLevel)` como atacante; resource key `ModRegistry.SPARK` (offsets 0–30). Secundariamente aplica LIGHTNING_LURE (quando `airCheck` passa) ou SHOCKED. Dano aceito e status são dois resultados do mesmo cast, não dois casts.
4. **Parâmetros e fórmulas exatos:** mana default `15`; **tier `ONE` herdado** — `EffectSpark` não sobrescreve `defaultTier()`, aplicando `AbstractSpellPart.defaultTier()` do JAR `ars_nouveau-1.21.1-5.14.0.jar` (SHA-256 `24cb2ec429f830428fb7d133c6240605431d3ea6dfa0a0e5dc513a0f52b22092`); afirmar Tier III seria erro. Escola `ELEMENTAL_AIR`; augments `ExtendTime`, `DurationDown`, `Amplify`, `Dampen`, `Randomize`, limite `Amplify=2`. `buildConfig` offsets 7–34: `addDamageConfig(3.0)`, `addAmpConfig(1.5)`, `addPotionConfig(15)`, `addExtendTimeConfig(5)`; `getBaseDuration()` fallback `15` e `getExtendTimeDuration()` fallback `5`. Constantes `2` (wet) e as dispersões são declaradas; config efetiva: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectSpark.onResolveEntity` → `canDamage` → `attemptDamage(SPARK)` + `CompatUtils.airCheck` → `applyConfigPotion(LIGHTNING_LURE|SHOCKED)` → `LivingEntity.addEffect`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; alvo é a entidade do hit, atacante pode ser `ANFakePlayer`. Classe declara `INSTANCE` e campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são o gate `canDamage`, o bônus `+2` em alvo molhado, o gate `airCheck` para escolha do potion, a independência entre dano aceito e status, tier herdado `ONE`. Um perk não deve condicionar o status ao retorno de dano nem duplicar dano. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Implementação de `airCheck`, `ANFakePlayer`, `CompatUtils`, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Spark

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_spark` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Spark**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** I.
- **Mana source-default:** 15.
- **Schools:** Air.
- **Compatible augments:** Extend Time, Duration Down, Amplify, Dampen, Randomize.
- **Provider-specific defaults/limits:** damage 3; amplify 1.5; potion 15s; extend 5; Amplify limit 2.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Spark deals +2 source damage against a wet target and uses Lightning Lure instead of Shocked when the provider Air-focus check passes.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe fonte:** [`EffectSpark.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectSpark.java) pin fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d, não igualdade criptográfica source/JAR.
- **Gatilho:** se target LivingEntity e `canDamage(...)`, dano nominal `DAMAGE+AMP_VALUE*ampMultiplier+(target.isInWaterOrRain()?2:0)`, defaults 3+1.5*amp+2 wet. Chama `attemptDamage(...)` **e independentemente de seu retorno** chama `applyConfigPotion(target, CompatUtils.airCheck(resolver)?LIGHTNING_LURE:SHOCKED_EFFECT,stats)`.
- **Config:** duração default 15 segundos, Extend +5, amplificador limit 2; mana 15. **Perks:** status Lightning Lure/Shocked e dano aceito são dois resultados distintos; sem confirmar retorno de dano não conceder bônus on-hit.
- **Estado:** ✅ símbolo/assinatura reais e ID registral física; ⚠️ config, helper, entidade e Survival runtime pendentes; ⛔ perks RPG/adapters não implementados nem comprovados, settlement/cast pertence ao Ars.

---
