# Ars Elemental 0.7.12.1 — Summon Slime

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @126, `EffectSummonSlime.INSTANCE`, mana padrão 100, tier TWO. `data/ars_elemental/recipe/glyph_summon_slime.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `ars_nouveau:water_essence` + `ars_nouveau:conjuration_essence` + 2 × `minecraft:slime_ball`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito de invocação; ID `ars_elemental:glyph_summon_slime`; classe `alexthw.ars_elemental.common.glyphs.EffectSummonSlime`, construtor `(String,String)` offsets 0–3 delega a `ElementalAbstractEffect.<init>`; literais `summon_slime`/`Summon Slime` no init estático offsets 4–6; `INSTANCE` no offset 11; `mk = UUID.fromString("7f4b964d-7661-41bf-b71e-33ff01f3994d")` offsets 14–20; registro incondicional em `registerGlyphs()` offsets 126–129 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolve` retorna se `canSummon(caster)` for falso (offsets 0–8). Calcula posição e `ticksLeft` com `stats.getDurationMultiplier()` (offsets 10–40), obtém variante via `getVariant(resolver)` (offset 50), define `owner` e `ticksLeft` em `SummonSlime`, `setPos`, `setSize(1 + (int)ampMultiplier, true)` (offsets 60–105), registra via `summonLivingEntity(...)`, chama `tryResetGoals()` e configura `target`/`aggressive`/`variant`.
3. **Efeitos primários e secundários:** cria `1 + buffCount(Split)` entidades `SummonSlime` (offsets 55–75), com tamanho dependente de `Amplify`, `owner` = caster, `target` = `getLastHurtMob()`, `setAggressive(true)` e `setVariant(variant)`. Aplica `applySummoningSickness` com fator `CompatUtils.isSummonRework()`. IA e dano da slime pertencem à entidade, não auditados.
4. **Parâmetros e fórmulas exatos:** mana default `100`; `SpellTier.TWO`; escolas `CONJURATION` + `ELEMENTAL_WATER`; augments `ExtendTime`, `DurationDown`, `Split`. Sem `buildConfig` próprio. A UUID estática `mk` é declarada no init; sua finalidade em runtime: `NÃO VERIFICADO`. Tamanho `setSize` usa `1 + (int) stats.getAmpMultiplier()` — constante `1` declarada, não config medida.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectSummonSlime.onResolve` → `canSummon` → `getVariant(resolver)` → `SummonSlime.<init>` → `setSize`/`summonLivingEntity`/`tryResetGoals`/`setVariant` → `applySummoningSickness`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; `owner`/`target`/`variant` são estado da entidade invocada. `mk` é campo estático da classe. `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são o gate `canSummon`, contagem `1+Split`, tamanho por Amplify, variante por resolver, `owner`/`target`, chamada `tryResetGoals` e escolas. Um perk não deve duplicar invocações nem redefinir `owner`/`variant`. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Corpo de `SummonSlime`, `getVariant`, `summonLivingEntity`, `applySummoningSickness`, uso de `mk`, config efetiva e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Summon Slime

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_summon_slime` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Summon Slime**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 100.
- **Schools:** Conjuration, Water.
- **Compatible augments:** Extend Time, Duration Down, Split.
- **Provider-specific defaults/limits:** summons 3 + Split; lifetime 60 + 60×durationMultiplier seconds; slime size reads 2 + ampMultiplier although Amplify is not exposed as compatible; same 80% sickness rule when Summon Rework is inactive.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe fonte:** [`EffectSummonSlime.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectSummonSlime.java) pin fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d, não igualdade criptográfica source/JAR.
- **Gates/quantidade:** exige `canSummon`; `ticks=(int)(20*(60+60*durationMultiplier))`; `count=3+getBuffCount(Split)`; cada SummonSlime recebe owner, agressividade e `setSize((int)(2+ampMultiplier),true)`.
- **Variantes:** `getVariant(resolver)` prioriza UUID especial (MK), depois focus Fire/Water/Earth/Air, `SHAPERS_FOCUS`, ou SUMMON genérico. Isso define variante de minion, não nova escola/cast. Sickness `0.8*ticks` apenas quando Summon Rework inativo.
- **Perks:** tamanho, variante, quantidade e duração são eixos distintos, exigindo clamps em integração validada; efeitos de kills posteriores não são novo cast.
- **Estado:** ✅ símbolo/assinatura reais e ID registral física; ⚠️ config, helper, entidade e Survival runtime pendentes; ⛔ perks RPG/adapters não implementados nem comprovados, settlement/cast pertence ao Ars.

---
