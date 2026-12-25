# Ars Elemental 0.7.12.1 — Cavitate

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @108, `EffectCavitate.INSTANCE`, mana padrão 80, tier THREE. `data/ars_elemental/recipe/glyph_cavitate.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `ars_nouveau:water_essence` + `minecraft:heart_of_the_sea` + `minecraft:pufferfish` + `minecraft:sponge`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_cavitate`; classe `alexthw.ars_elemental.common.glyphs.EffectCavitate`, init estático offsets 0–16 com `cavitate` / `Cavitate` → `ElementalAbstractEffect`; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 108–111. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige `ServerLevel` (offsets 7–14), exige que o alvo seja `BubbleEntity` **ou** passageiro de uma `BubbleEntity` (offsets 80–102) e que `attemptDamage` direto no alvo retorne verdadeiro (offset 120–123). Fora dessas condições, a função retorna sem onda de choque nem dano secundário.
3. **Efeitos primários e secundários:** dano primário `DAMAGE + AMP_VALUE * ampMultiplier` enviado a `attemptDamage` no alvo da bolha. A seguir, busca `LivingEntity` em AABB construída em `blockPosition()` e inflada em `2 + getAoeMultiplier()` (offsets 129–154), excluindo caster e o próprio alvo pelo predicado; em cada uma tenta dano e chama `applyConfigPotion(..., ModPotions.SOAKED_EFFECT, ...)` (offsets 201–213). A aplicação de `SOAKED_EFFECT` **não** está guardada pelo retorno de `attemptDamage` no alvo secundário, portanto pode ocorrer mesmo quando esse dano é recusado. Partículas `SHOCKWAVE_SMALL`/`SHOCKWAVE` são enviadas pelo `ServerLevel` (offsets 221–339) e não são dano.
4. **Parâmetros e fórmulas exatos:** mana default `80`; `SpellTier.THREE`; escola `ELEMENTAL_WATER`; augments compatíveis `AOE`, `Amplify`, `ExtendTime`, `DurationDown`, `Randomize`, `Dampen` (offsets 0–21). `buildConfig` offsets 2–26: `addDamageConfig(8.0)`, `addAmpConfig(3.0)`, `addDefaultPotionConfig`. `getBaseDuration()` fallback `15`; `getExtendTimeDuration()` fallback `5`. AABB = `inflate(2.0 + aoeMultiplier)`. Config efetiva: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectCavitate.onResolveEntity` → `attemptDamage` → `Level.getEntitiesOfClass` → `applyConfigPotion(SOAKED_EFFECT)` → `ServerLevel.sendParticles`. `BubbleEntity` é entidade do Ars Nouveau; sua física não foi reauditada neste lote. Nenhum callsite Black Arcana é assumido.
6. **Autoria, estado e persistência:** autor Alexthw; owner/caster fornecido pelo resolver. A classe não declara NBT, sincronização ou reload próprios: `N/A` com justificativa de efeito stateless além dos campos de config.
7. **Interoperabilidade e design de perks:** observáveis são o gate de bolha, `DAMAGE`/`AMP_VALUE`, o raio `2+AOE`, a aplicação incondicional de `SOAKED_EFFECT` e as partículas. Um perk não deve tratar partículas como procs independentes nem duplicar o dano em cadeia; o gate de bolha é provider-native. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** hashes/comandos no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config implantada, conteúdo de `SOAKED_EFFECT`, comportamento de `BubbleEntity`, C2S/multiplayer e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Cavitate

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_cavitate` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Cavitate**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 80.
- **Schools:** Water.
- **Compatible augments:** AoE, Amplify, Extend Time, Duration Down, Randomize, Dampen.
- **Provider-specific defaults/limits:** damage 8; amplify 3; `addDefaultPotionConfig` => potion 30s / extend 8; pre-config fallback getters are 15/5.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe exata:** [`EffectCavitate.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectCavitate.java) fonte pinned 0.7.10.1, sem prova de byte-equality ao JAR.
- **Gatilho:** target deve ser `BubbleEntity` ou passageiro de uma `BubbleEntity`, no `ServerLevel`, **e** `attemptDamage` direto no target deve retornar true. Fora da bolha não há shockwave.
- **Escala e AOE:** dano nominal `DAMAGE+AMP_VALUE*ampMultiplier`, defaults 8+3*amp; busca outras `LivingEntity` em AABB `inflate(2+getAoeMultiplier())`, excluindo caster e o objeto target. Para cada uma tenta dano e aplica `SOAKED_EFFECT` mesmo quando o resultado de `attemptDamage` no alvo secundário foi false (a aplicação não está guardada pelo retorno).
- **Perks:** dano inicial, dano secundário, status e ondas visuais não são multiplicadores independentes; conferir entidade Bubble real e prevenção de procs recursivos, sem atribuir Mastery por ring particles.
- **Estado:** ✅ ID JAR + código exato no source commit; ⚠️ gameplay/config/host/auxiliares requerem confirmação; ⛔ adapter de perk RPG não implementado, sem duplicar status, mana ou dano.


---
