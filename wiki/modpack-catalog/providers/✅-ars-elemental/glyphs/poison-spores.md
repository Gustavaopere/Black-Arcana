# Ars Elemental 0.7.12.1 — Poison Spores

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @36, `EffectSpores.INSTANCE`, mana padrão 30, tier TWO. `data/ars_elemental/recipe/glyph_poison_spores.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `minecraft:spore_blossom` + `minecraft:red_mushroom` + `ars_nouveau:earth_essence`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_poison_spores`; classe `alexthw.ars_elemental.common.glyphs.EffectSpores`, construtor offsets 0–5 com `ldc poison_spores`/`Poison Spores` e delegação a `ElementalAbstractEffect.<init>`; `INSTANCE` no init estático offsets 0–10; registro incondicional em `registerGlyphs()` offsets 36–39 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` obtém `LivingEntity` e `ServerLevel` (offsets 0–25), calcula dano e duração, chama `damage(...)` no alvo (offset 195) e varre `getEntitiesOfClass(LivingEntity, AABB)` ao redor (offsets 245–306), excluindo caster e alvo por `equals` (offsets 269–285) e aplicando `canDamage` a cada um (offset 300). `canDamage` exige `health>0` e presença de `POISON`, `HUNGER` ou `VENOM` (offsets 0–60), não apenas `IDamageEffect`.
3. **Efeitos primários e secundários:** `damage` (offsets 0–330) multiplica dano por `1.25f` se `EntityTypeTags.UNDEAD` (offsets 0–12), chama `attemptDamage` com fonte `DamageTypes.POISON` (offsets 14–20; resultado ignorado), emite partículas `SPORE_BLOSSOM_AIR` e, com `isDeadOrDying()` e `nextInt(100)<5` e `CompatUtils.earthCheck`, substitui bloco por `GROUND_BLOSSOM` se solo é MOSS/DIRT/LEAVES e há ar acima (offsets 200–280). Dispara `ModAdvTriggers.BLOSSOM` somente para `ServerPlayer` não-`FakePlayer` (offsets 282–300). Aplica `POISON` e `HUNGER` com duração `20*amplifier` ticks (offsets 309–330).
4. **Parâmetros e fórmulas exatos:** mana default `30`; `SpellTier.TWO`; escola `ELEMENTAL_EARTH`; augments `Amplify`, `Dampen`, `ExtendTime`, `DurationDown`, `AOE`, `Fortune`, `Randomize`, limite `Amplify=2`. `buildConfig` offsets 7–34: `addDamageConfig(6.0)`, `addAmpConfig(2.5)`, `addPotionConfig(10)` e `addExtendTimeConfig(3)`; `getBaseDuration()` fallback `30` e `getExtendTimeDuration()` fallback `8`. Dano = `DAMAGE + AMP_VALUE*ampMultiplier + aoeMultiplier + 2*getEffect(VENOM).getAmplifier()`; duração de potion = `(int)(POTION_TIME + EXTEND_TIME*durationMultiplier)`. O gatilho de morte é probabilístico 5% (0–4 de 100): constante declarada, não resultado de QA.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectSpores.onResolveEntity` → `damage` → `attemptDamage(POISON)` + partículas + `setBlockAndUpdate(GROUND_BLOSSOM)` + `PlayerTrigger.trigger(BLOSSOM)` → `addEffect(POISON/HUNGER)`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; alvo e vizinhos vêm de AABB, caster do resolver. `FakePlayer` é excluído apenas do gatilho de advancing. Classe declara `INSTANCE` e campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa. Estado de efeitos/bloco pertence ao alvo/mundo.
7. **Interoperabilidade e design de perks:** observáveis são o gate `canDamage` com status, o multiplicador UNDEAD, o resultado ignorado de `attemptDamage`, os 5% de `GROUND_BLOSSOM`, o gate de Solo/ar, o gatilho BLOSSOM e as durações. Um perk não deve conceder dano a alvo sem POISON/HUNGER/VENOM nem duplicar o bloco. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Conteúdo de tags, probabilidade efetiva em runtime, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Poison Spores

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_poison_spores` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Poison Spores**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 30.
- **Schools:** Earth.
- **Compatible augments:** Amplify, Dampen, Extend Time, Duration Down, AoE, Fortune, Randomize.
- **Provider-specific defaults/limits:** damage 6; amplify 2.5; potion 10s; extend 3; Amplify limit 2.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Source commit:** [`EffectSpores.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectSpores.java) na versão de código fixada, não prova binária dos métodos no JAR.
- **Gatilho:** target primário só entra no dano quando vivo e possui POISON, HUNGER ou VENOM; default dano `6+2.5*ampMultiplier`, com bônus `2+3*venomAmplifier` se VENOM no alvo inicial. Varre LivingEntity em AABB `inflate(3+aoeMultiplier)` e separa secundários elegíveis para dano dos não elegíveis, que recebem POISON e HUNGER por `20*effectSec`.
- **Dano/efeitos:** `damage(...)` multiplica 1.25 se EntityTypeTags.UNDEAD, tenta dano e gera partículas. Se morte, 5% de chance por `random.nextInt(100)<5` mais `CompatUtils.earthCheck(resolver)` e solo moss/dirt/leaves com espaço livre podem gerar `GROUND_BLOSSOM`; senão aplica HUNGER. Este último branch não exige sucesso explícito de `attemptDamage`.
- **Config default:** potion 10s, Extend Time +3s, Amplify scalar +2.5, amp limit 2. Getters sem config retornam 30/8, portanto separar fallback. **Perks:** mundo, dano, DOT e cultivo dependem de gates diferentes; não multiplicar drops ou status por segunda liquidação.
- **Status:** ✅ objeto com ID de JAR física comprovada e source observado; ⚠️ runtime, API host, config deploy e controle de claims ainda condicionados; ⛔ nenhum adapter RPG implementado, sem duplicação de settle/hit/Source/mana.

---
