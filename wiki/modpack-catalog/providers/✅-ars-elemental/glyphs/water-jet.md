# Ars Elemental 0.7.12.1 — Water Jet

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @84, `EffectWaterJet.INSTANCE`, mana padrão 80, tier THREE. `data/ars_elemental/recipe/glyph_water_jet.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `ars_nouveau:water_essence` + `ars_nouveau:manipulation_essence` + `minecraft:prismarine_shard` + `ars_nouveau:wilden_spike` + `minecraft:breeze_rod`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_water_jet`; classe `alexthw.ars_elemental.common.glyphs.EffectWaterJet`, construtor `(String,String)` offsets 0–3 delega a `ElementalAbstractEffect.<init>`; literais `water_jet`/`Water Jet` no init estático offsets 4–7; `INSTANCE` no offset 13; registro incondicional em `registerGlyphs()` offsets 84–87 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolve` calcula dano `DAMAGE.get() + AMP_VALUE.get()*ampMultiplier` (offsets 0–32), usa `EntityHitResult.getEntity().getEyePosition()` e `hitResult.getLocation()` para montar uma `AABB` em `BlockPos.containing` inflada, seleciona `LivingEntity` `isAlive()` num raio ordenado por `distanceToSqr` (offsets 40–110), seleciona `1 + buffCount(Split)` alvos e cria `EntityWaterJet(level, posições, dano, stats, context, resolver)` registrado via `addFreshEntity` (offsets 190–210). Se `stats.isRandomized()`, escolhe `list[index % size]`, senão `getFirst()`.
3. **Efeitos primários e secundários:** emite partículas `ParticleTypes.SPLASH` no ponto de impacto (offsets 130–160) e cria o jato de água com lista de posições derivada de `cos/sin` ao redor do alvo e `+1.0` em Y (offsets 165–200). `buildDamageSource` usa `ANFakePlayer` quando o shooter é `Player` e resource key `ModRegistry.WATER_JET` (offsets 215–245). Dano/settlement real pertence a `EntityWaterJet`, não auditado.
4. **Parâmetros e fórmulas exatos:** mana default `80`; `SpellTier.THREE`; escola `ELEMENTAL_WATER`; augments `Split`, `Randomize`, `Amplify`. `buildConfig` offsets 7–19: `addDamageConfig(4.0)` e `addAmpConfig(1.0)` (`dconst_1`). Nenhum limite de augment declarado nesta classe. Raio de AABB, contagem `1+Split` e dispersão trigonométrica são declarados no método, não config medida.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectWaterJet.onResolve` → AABB/`getEntitiesOfClass` → `EntityWaterJet.<init>` → `addFreshEntity`; paralelamente `ServerLevel.sendParticles(SPLASH)` e `ANFakePlayer` em `buildDamageSource`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; alvos e posições são derivados do hit, resolver é propagado ao jato. Classe declara `INSTANCE` e campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são a seleção por `distanceToSqr`/`isAlive`, o gate Randomize, a contagem `1+Split`, o dano configurável, as partículas SPLASH e a fonte `WATER_JET`. Um perk não deve duplicar `addFreshEntity` nem substituir a lista de alvos. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Corpo de `EntityWaterJet`, `ANFakePlayer`, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Water Jet

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_water_jet` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Water Jet**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 80.
- **Schools:** Water.
- **Compatible augments:** Split, Randomize, Amplify.
- **Provider-specific defaults/limits:** damage 4; amplify 1; Split cost override 40; target search radius 10.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe fonte:** [`EffectWaterJet.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectWaterJet.java) pin fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d, não igualdade criptográfica source/JAR.
- **Escolha de alvo:** `numJets=1+getBuffCount(Split)`, impacto no olho do EntityHit ou hitPosition; varre `LivingEntity` viva diferente de shooter em AABB `inflate(10)` e ordena por `distanceToSqr(impactPos)`. Se vazio, apenas partículas splash e retorna, sem marker.
- **Randomize e lançamento:** para cada jet calcula posição inicial circular raio 1.5, angle `2π*i/numJets`; sem Randomize escolhe sempre alvo mais próximo, com Randomize cicla por `potentialTargets[i % size]`. Cria **um** `EntityWaterJet` marker com todas origens, targetIds e dano `DAMAGE+AMP_VALUE*ampMultiplier` (defaults 4+1*amp). Dano posterior e atraso são do EntityWaterJet.
- **Custo:** `getDefaultManaCost=80`; custo override da Augment Split **40**. **Perks:** marker, quantidade de jets e impactos posteriores não são múltiplos casts nem garantem que cada target permaneça válido.
- **Estado:** ✅ símbolo/assinatura reais e ID registral física; ⚠️ config, helper, entidade e Survival runtime pendentes; ⛔ perks RPG/adapters não implementados nem comprovados, settlement/cast pertence ao Ars.

---
