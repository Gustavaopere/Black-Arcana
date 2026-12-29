# Ars Elemental 0.7.12.1 — Watery Grave

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @0, `EffectWaterGrave.INSTANCE`, mana padrão 25, tier TWO. `data/ars_elemental/recipe/glyph_watery_grave.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `minecraft:kelp` + `minecraft:prismarine_shard` + `ars_nouveau:water_essence`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_watery_grave`; classe `alexthw.ars_elemental.common.glyphs.EffectWaterGrave`, construtor `private` offsets 0–5 com `ldc watery_grave`/`Watery Grave` e delegação a `ElementalAbstractEffect.<init>`; `INSTANCE` no init estático offsets 0–10; registro incondicional em `registerGlyphs()` offsets 0–3 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige `LivingEntity` (offsets 0–25), aplica `ModPotions.WATER_GRAVE` via `applyConfigPotion` com o sinalizador `AugmentExtendTime` lido de `stats.hasBuff(...)` (offsets 30–60), e zera a componente vertical do movimento com `Math.min(y, 0)` (offsets 65–90). Se o alvo é `Zombie` e **não** `Drowned`, chama `ZombieInvoker.callStartUnderWaterConversion(20)` e retorna (offsets 95–122). Para os demais, lê `airSupply` e ramifica: `airSupply<=0` ou tag `AQUATIC` → dano; caso contrário reduz o ar (offsets 125–146).
3. **Efeitos primários e secundários:** ramo de dano: `attemptDamage` com fonte `DamageTypes.DROWN` (offsets 149–207) e dano `DAMAGE.get() + AMP_VALUE.get()*ampMultiplier` (offsets 149–181; resultado ignorado). Ramo de afogamento: `setAirSupply((int) Math.max(-19.0, airSupply - 50.0*(3.0 + ampMultiplier)))` (offsets 211–241). Ambos terminam com `hurtMarked=true` (offsets 244–247). A conversão de Zombie e o potion são efeitos colaterais do mesmo cast.
4. **Parâmetros e fórmulas exatos:** mana default `25` (`bipush 25`); `SpellTier.TWO`; escola `ELEMENTAL_WATER`; augments `ExtendTime`, `DurationDown`, `Amplify`, `Dampen`, `Randomize`, limite `Amplify=2`. `buildConfig` offsets 7–26: `addDefaultPotionConfig()`, `addDamageConfig(5.0)`, `addAmpConfig(2.0)`; `getBaseDuration()` fallback `30`, `getExtendTimeDuration()` fallback `8`. Constantes `-19.0`, `50.0`, `3.0`, `20` são declaradas no bytecode, não config medida.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectWaterGrave.onResolveEntity` → `applyConfigPotion(WATER_GRAVE)` → `setDeltaMovement`; `ZombieInvoker.callStartUnderWaterConversion(20)`; `attemptDamage(DROWN)` | `setAirSupply(max(...))` → `hurtMarked`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; usa mixin `ZombieInvoker` presente no próprio JAR. Ar, movimento e tag de dano são estado do alvo; `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são o gate ExtendTime no potion, o `Math.min(y,0)` no movimento, a exclusão de Drowned na conversão, o gatilho de 20 ticks, a ramificação AQUATIC/ar, a fórmula de `airSupply`, a fonte DROWN e as durações. Um perk não deve duplicar dano nem redefinir o ar fora da fórmula observada. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Corpo de `ZombieInvoker`, implementação de `WATER_GRAVE`, comportamento de `hurtMarked`, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Watery Grave

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_watery_grave` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Watery Grave**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 25.
- **Schools:** Water.
- **Compatible augments:** Extend Time, Duration Down, Amplify, Dampen, Randomize.
- **Provider-specific defaults/limits:** damage 5; amplify 2; potion 30s; extend 8; Amplify limit 2.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Watery Grave drains air, can force downward movement with Extend Time, damages through drowning once air is depleted or for aquatic targets, and starts Zombie-to-Drowned conversion.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe fonte:** [`EffectWaterGrave.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectWaterGrave.java) pin fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d, não igualdade criptográfica source/JAR.
- **Controle:** em LivingEntity, com `AugmentExtendTime` aplica `ModPotions.WATER_GRAVE`; sem esse augment impõe `delta.y=min(-1.0,oldY-0.05)` com X/Z mantidos. Portanto Extend Time altera **modo de execução**, não só duração.
- **Conversão:** se target `Zombie` não `Drowned`, chama `ZombieInvoker.callStartUnderWaterConversion(20)` e retorna antes de air/damage; não é conversão instantânea garantida.
- **Ar e dano:** se `getAirSupply()<=0` ou tipo com tag `EntityTypeTags.AQUATIC`, tenta damage `DAMAGE+AMP_VALUE*ampMultiplier` defaults 5+2*amp, DamageTypes.DROWN. Senão reduz ar para `max(-19,oldAir-50*(3+ampMultiplier))` com cast int. **Perks:** drowning damage, forced motion, water-grave debuff e zombie conversion são branches distintos; não bypassar imunidade aquática de addons.
- **Estado:** ✅ símbolo/assinatura reais e ID registral física; ⚠️ config, helper, entidade e Survival runtime pendentes; ⛔ perks RPG/adapters não implementados nem comprovados, settlement/cast pertence ao Ars.

---
