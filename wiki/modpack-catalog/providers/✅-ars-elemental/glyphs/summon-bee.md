# Ars Elemental 0.7.12.1 — Summon Bee

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @120, `EffectSummonBee.INSTANCE`, mana padrão 100, tier TWO. `data/ars_elemental/recipe/glyph_summon_bee.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `ars_nouveau:earth_essence` + `ars_nouveau:conjuration_essence` + `ars_nouveau:magebloom` + `minecraft:honeycomb`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito de invocação; ID `ars_elemental:glyph_summon_bee`; classe `alexthw.ars_elemental.common.glyphs.EffectSummonBee`, construtor `(String,String)` offsets 0–3 delega a `ElementalAbstractEffect.<init>`; literais `summon_bee`/`Summon Bee` no init estático offsets 4–6; `INSTANCE` no offset 11; registro incondicional em `registerGlyphs()` offsets 120–123 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolve` retorna se `canSummon(caster)` for falso (offsets 0–8). Deriva a posição de `hitResult.getLocation()` com fator de `stats.getDurationMultiplier()` (offsets 10–30), define `ticksLeft` e `owner` em `SummonBee`, `setPos(x,y,z)` e registra via `summonLivingEntity(...)` (offsets 40–90). Aceita `Split` para multiplicar a contagem (`1 + buffCount(Split)`, offsets 60–75).
3. **Efeitos primários e secundários:** cria uma ou mais entidades `SummonBee` com `owner` = caster, `ticksLeft` derivado de duração, `target` = `caster.getLastHurtMob()` e `setAggressive(true)` (offsets 90–130). Aplica `applySummoningSickness(entity, ticks)` com fator `CompatUtils.isSummonRework()` (offsets 130–170). Nenhum dano direto é resolvido pelo glyph; a IA da abelha pertence à entidade, não auditada.
4. **Parâmetros e fórmulas exatos:** mana default `100`; `SpellTier.TWO`; escolas `CONJURATION` + `ELEMENTAL_EARTH`; augments `ExtendTime`, `DurationDown`, `Split`. Sem `buildConfig` próprio. Constantes `3` e o fator de duração aparecem no `onResolve`; valores efetivos de `ticksLeft` e de `isSummonRework` no pack: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectSummonBee.onResolve` → `canSummon` → `SummonBee.<init>` → `summonLivingEntity` → `setTarget`/`setAggressive` → `applySummoningSickness`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; `owner` é o caster, `target` o último mob ferido. Classe declara apenas `INSTANCE`; `N/A` para NBT/sincronização/reload próprios, com justificativa. Estado da invocação pertence à entidade `SummonBee`.
7. **Interoperabilidade e design de perks:** observáveis são o gate `canSummon`, a contagem `1+Split`, a duração derivada, a atribuição de `owner`/`target`, o `setAggressive(true)` e as escolas. Um perk não deve duplicar invocações nem substituir o `owner`. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Corpo de `SummonBee`, `summonLivingEntity`, `applySummoningSickness`, `CompatUtils.isSummonRework()`, config efetiva e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Summon Bee

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_summon_bee` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Summon Bee**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 100.
- **Schools:** Conjuration, Earth.
- **Compatible augments:** Extend Time, Duration Down, Split.
- **Provider-specific defaults/limits:** summons 3 + Split; lifetime 60 + 60×durationMultiplier seconds; Summoning Sickness 80% of summon lifetime when Summon Rework is inactive.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe fonte:** [`EffectSummonBee.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectSummonBee.java) pin fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d, não igualdade criptográfica source/JAR.
- **Gates:** exige `canSummon(shooter)`; `ticks=(int)(20*(60+60*durationMultiplier))`; quantidade `3+getBuffCount(Split)`; cada `SummonBee` recebe owner, target `shooter.getLastHurtMob()`, aggressive=true e passa por `summonLivingEntity`.
- **Sickness:** quando `!CompatUtils.isSummonRework()`, chama `applySummoningSickness(shooter,(int)(ticks*0.80))`; se Summon Rework estiver ativo, este helper não é chamado neste glyph. **Perks:** count de bees não é count de casts; source não demonstra budget adicional externo, validar entidade e tame/owner.
- **Estado:** ✅ símbolo/assinatura reais e ID registral física; ⚠️ config, helper, entidade e Survival runtime pendentes; ⛔ perks RPG/adapters não implementados nem comprovados, settlement/cast pertence ao Ars.

---
