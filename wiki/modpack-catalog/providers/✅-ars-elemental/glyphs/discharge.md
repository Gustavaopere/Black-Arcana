# Ars Elemental 0.7.12.1 — Discharge

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @54, `EffectDischarge.INSTANCE`, mana padrão 40, tier TWO. `data/ars_elemental/recipe/glyph_discharge.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `minecraft:lightning_rod` + `ars_elemental:flashpine_pod` + `ars_nouveau:air_essence`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_discharge`; classe `alexthw.ars_elemental.common.glyphs.EffectDischarge`, construtor offsets 0–8 com `discharge` / `Discharge` → `ElementalAbstractEffect`, `INSTANCE` no init estático offsets 0–10; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 54–57. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige `LivingEntity` em `ServerLevel` (offsets 1–28) e que o alvo tenha `ModPotions.SHOCKED_EFFECT` **ou** `ModPotions.LIGHTNING_LURE` (offsets 86–103). Sem nenhum dos dois, retorna sem dano.
3. **Efeitos primários e secundários:** com LURE presente, multiplica o dano por `1.3f` e remove o efeito (offsets 108–129). Para cada peça em `getArmorSlots()` com `Capabilities.EnergyStorage.ITEM`, extrai `25%` de `getEnergyStored()` via `extractEnergy(int,false)` e multiplica o dano por `1.1f` de forma cumulativa (offsets 135–209); o código não demonstra rollback se nenhum alvo aceitar dano. Varre `LivingEntity` em AABB inflada em `3 + aoeMultiplier`, excluindo o shooter pelo predicado (offsets 218–243); em cada `attemptDamage` aceito aplica `ModPotions.SHOCKED_EFFECT` (offsets 299–304) e envia `DischargeEffectPacket` com `ParticleColor(225,200,50)` entre as posições (offsets 308–333). `applyPotion` limita o amplifier a `(int) Math.min(ampMultiplier, 5.0)` (offsets 7–34). Energia de armadura e mana do feitiço são recursos distintos; extração não é dano.
4. **Parâmetros e fórmulas exatos:** mana default `40`; `SpellTier.TWO`; escola `ELEMENTAL_AIR`; augments `Amplify`, `Dampen`, `ExtendTime`, `DurationDown`, `AOE`, `Randomize`, `Fortune` (offsets 1–52). `addDefaultAugmentLimits` offsets 0–17 fixa `Amplify=2`. `buildConfig` offsets 2–34: `addDamageConfig(7.0)`, `addAmpConfig(3.0)`, `addPotionConfig(15)`, `addExtendTimeConfig(5)`. Dano base `DAMAGE + AMP_VALUE*ampMultiplier`; LURE ×1.3; cada peça com energia ×1.1 e extrai 25%; AABB `inflate(3+aoeMultiplier)`; amplifier clamp 5. Fonte de dano: `DamageUtil.source(level, ModRegistry.SPARK, caster)` em `buildDamageSource` (offsets 20–24). Config efetiva: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectDischarge.onResolveEntity` → `DamageUtil.source(SPARK)` → `IEnergyStorage.extractEnergy` → `attemptDamage` → `applyConfigPotion(SHOCKED)` → `DischargeEffectPacket.send`. O packet é comunicação do provedor e não foi analisado além do callsite. Nenhum handler Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; owner é o caster da resolução; energia extraída pertence ao item, `SHOCKED` pertence ao alvo. A classe declara apenas campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são o gate SHOCKED/LURE, o multiplicador 1.3 com remoção, a extração 25%/×1.1 por peça, o raio `3+AOE`, o clamp 5, a fonte `SPARK` e o packet. Um perk não deve debitar energia duas vezes, duplicar settle de dano nem confundir mana com energy. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config implantada, efeitos SHOCKED/LURE, capacidades de energia, replication do packet, C2S/multiplayer e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Discharge

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_discharge` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Discharge**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 40.
- **Schools:** Air.
- **Compatible augments:** Amplify, Dampen, Extend Time, Duration Down, AoE, Randomize, Fortune.
- **Provider-specific defaults/limits:** damage 7; amplify 3; potion 15s; extend 5; Amplify limit 2.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Discharge only executes its damage chain when the main target has Shocked or Lightning Lure. Lightning Lure grants a 1.3 damage multiplier and is consumed. Each armor item exposing an energy capability is drained by 25% of stored energy and multiplies damage by 1.1.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe exata:** [`EffectDischarge.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectDischarge.java) fonte pinned 0.7.10.1, sem prova de byte-equality ao JAR.
- **Gatilho:** exige `LivingEntity` com `SHOCKED_EFFECT` ou `LIGHTNING_LURE` prévio, no server. Dano inicial nominal `DAMAGE+AMP_VALUE*ampMultiplier` (defaults 7+3*amp); com `LIGHTNING_LURE`, multiplica por 1.3 e remove esse efeito.
- **Energia/roupa:** para **cada** peça no `getArmorSlots` com `Capabilities.EnergyStorage.ITEM`, extrai `25%` de `getEnergyStored()` (cast para int, não simulação) e multiplica o dano por `1.1` de maneira cumulativa. O código não comprova compensação/rollback se nenhum alvo secundário aceitar dano.
- **AOE/resultado:** varre `LivingEntity` em AABB `inflate(3+aoeMultiplier)`, exclui shooter; para cada `attemptDamage` aceito aplica SHOCKED e envia `DischargeEffectPacket`. A aplicação de potion limita amplifier a `(int)min(ampMultiplier,5)`; status só ocorre com hit aceito.
- **Perks:** energia drenada dos itens, dano em cascata e debuff não podem receber liquidação paralela do RPG. Mana/custo do spell e energia das armaduras são recursos distintos sob autoridade dos respectivos providers.
- **Estado:** ✅ ID JAR + código exato no source commit; ⚠️ gameplay/config/host/auxiliares requerem confirmação; ⛔ adapter de perk RPG não implementado, sem duplicar status, mana ou dano.


---
