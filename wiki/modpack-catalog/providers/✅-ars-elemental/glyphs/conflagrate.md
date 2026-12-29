# Ars Elemental 0.7.12.1 — Conflagrate

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @66, `EffectConflagrate.INSTANCE`, mana padrão 80, tier THREE. `data/ars_elemental/recipe/glyph_conflagrate.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `minecraft:gunpowder` + `ars_nouveau:fire_essence` + `ars_nouveau:bombegranate_pod` + `minecraft:netherite_scrap`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_conflagrate`; classe `alexthw.ars_elemental.common.glyphs.EffectConflagrate`, construtor offsets 0–8 com `conflagrate` / `Conflagrate` → `ElementalAbstractEffect`, `INSTANCE` no init estático offsets 0–10; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 66–69. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige `LivingEntity` no `ServerLevel` (offsets 1–35), que `target.isOnFire()` seja verdadeiro (offset 103) e que o `attemptDamage` primário seja aceito (offset 128). Sem fogo prévio ou com dano recusado, não há explosão secundária.
3. **Efeitos primários e secundários:** dano primário `DAMAGE + AMP_VALUE * ampMultiplier` enviado a `attemptDamage` no alvo; partículas FLAME/EXPLOSION são sinalização (offsets 133–247). O AABB é construído em torno da posição do alvo e usado em `ServerLevel.getEntities` (offsets 254–292); todas as entidades no volume recebem `setRemainingFireTicks(60)` (offset 325–331), inclusive não-viventes. Em `LivingEntity` secundárias, tenta `attemptDamage(primary * 0.75f)` (offsets 375–378); se aceito e `random.nextDouble() > 0.9` (dcmpl/ifeq em offsets 389–398), aplica `ModPotions.BLAST_EFFECT` com 200 ticks e amplifier 0 (offsets 403–417). A probabilidade ~10% depende de RNG uniforme, não foi medida em runtime. BLAST é efeito tardio sob o mesmo cast, não novo dano imediato.
4. **Parâmetros e fórmulas exatos:** mana default `80`; `SpellTier.THREE`; escola `ELEMENTAL_FIRE`; augments compatíveis `Amplify`, `Dampen`, `AOE`, `Fortune`, `Randomize` (offsets 1–38). `buildConfig` offsets 2–21: `addDamageConfig(9.0)` e `addAmpConfig(5.0)`. AABB = posição do alvo ± vetores de raio derivados de `3 + getAoeMultiplier()` (offset 81); secundário = `0.75 * primário`; fogo = `60` ticks; BLAST = `200` ticks se `nextDouble() > 0.9`. Config efetiva: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectConflagrate.onResolveEntity` → `attemptDamage` → `ServerLevel.getEntities` → `setRemainingFireTicks` → `attemptDamage(0.75x)` → `ModPotions.BLAST_EFFECT` → `sendParticles`. Nenhum callback Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; owner é o `LivingEntity` caster; o exclusion do próprio shooter é feito por `Entity.equals` (offset 338). Classe stateless além de config; `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são o gate `isOnFire`, `DAMAGE`/`AMP_VALUE`, o raio `3+AOE`, o fator `0.75`, os 60 ticks, o gate 0.9 e o BLAST 200 ticks. Dano central, dano em área, queima e BLAST têm atribuições distintas sob um cast; um perk não deve reproduzir fire spread nem liquidação dupla. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** hashes e comandos no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config implantada, implementação de `BLAST_EFFECT`, C2S/multiplayer e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Conflagrate

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_conflagrate` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Conflagrate**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 80.
- **Schools:** Fire.
- **Compatible augments:** Amplify, Dampen, AoE, Fortune, Randomize.
- **Provider-specific defaults/limits:** damage 9; amplify 5; Amplify limit 2.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Conflagrate requires a burning main target; secondary targets receive 75% of the computed damage and have a 10% source chance to receive Ars Blast for 200 ticks.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe exata:** [`EffectConflagrate.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectConflagrate.java) fonte pinned 0.7.10.1, sem prova de byte-equality ao JAR.
- **Gatilho:** no `ServerLevel`, alvo inicial precisa `LivingEntity.isOnFire()` e aceitar `attemptDamage` com `DAMAGE+AMP_VALUE*ampMultiplier` (defaults 9+5*amp). Caso contrário não faz nova explosão.
- **Efeito:** itera `world.getEntities(shooter,AABB(center).inflate(3+aoeMultiplier))` em forma de AABB, adiciona 60 fire ticks inclusive a entidades não-living; nos living secundários que aceitam `attemptDamage(damage*0.75)` pode aplicar BLAST por 200 ticks com chance condicionada a `random.nextDouble()>0.9` (aproximadamente 10% sob RNG uniforme).
- **Perks:** dano central, dano secundário, burning e BLAST atrasado têm atribuições distintas sob um cast; não reproduzir fire spread ou segundo damage settlement por observador.
- **Estado:** ✅ ID JAR + código exato no source commit; ⚠️ gameplay/config/host/auxiliares requerem confirmação; ⛔ adapter de perk RPG não implementado, sem duplicar status, mana ou dano.


---
