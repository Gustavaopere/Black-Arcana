# Ars Elemental 0.7.12.1 — Charm

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @18, `EffectCharm.INSTANCE`, mana padrão 30, tier TWO. `data/ars_elemental/recipe/glyph_charm.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `sauce:anima_essence` + `minecraft:golden_carrot` + `ars_nouveau:source_berry_pie` + `minecraft:cake`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_charm`; classe `alexthw.ars_elemental.common.glyphs.EffectCharm`, construtor offsets 0–8 com `charm` / `Charm` → `ElementalAbstractEffect`, `INSTANCE` no init estático offsets 0–10; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 18–21. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige caster `Player` e `ServerLevel` (offsets 0–21), alvo `Mob` cujo `EntityType` não pertence a `ModRegistry.CHARM_BLACKLIST` (offsets 27–42), e `maxHealth < GENERIC_INT` ou UUID igual a `ArsElemental.Dev` (offsets 66–98). Falha em qualquer gate encerra sem efeito.
3. **Efeitos primários e secundários:** para `Enemy`/`NeutralMob` não passível de amor, calcula `base = 10 + 100 * (health / maxHealth)` e `bonus = 10 + 5 * ampMultiplier`, com `+50` quando o alvo é `UNDEAD` e `NecroticFocus.hasFocus(level, entity)` é verdadeiro (offsets 140–198); chama `rollToSeduce(base, bonus, random)` (offset 215) e, no sucesso, aplica `ModPotions.ENTHRALLED` via `applyPotion` e emite partículas de coração (offsets 226–239). Para animais, há tentativas separadas e cumulativas por ramo: `TamableAnimal` não domesticado `base=100`/`bonus=25*(1+amp)` → `tame(player)` (offsets 290–318); `AbstractHorse` não domesticado com os mesmos números → `setTamed(true)` (348–375); `Fox` sem confiança → `callAddTrustedUUID(player.getUUID())` via `FoxInvoker` (415–449); por fim `Animal.canFallInLove()` com `base=90` → `setInLove(player)` (466–494). Cada ramo é uma tentativa de RNG distinta, não um único controle global. `applyPotion` (offsets 10–54) constrói `EntityCarryMEI` com duração `getBaseDuration()*20 + getExtendTimeDuration()*getDurationInTicks()` e amplifier derivado de `getAmpMultiplier()`. Tentativa de sedução ≠ efeito aceito.
4. **Parâmetros e fórmulas exatos:** mana default `30`; `SpellTier.TWO`; augments = `getPotionAugments()`. Escola: `N/A` com justificativa — `EffectCharm` não sobrescreve `getSchools()` e a implementação herdada em `AbstractSpellPart` (JAR `ars_nouveau-1.21.1-5.14.0.jar`) retorna `setOf()` vazio. `buildConfig` offsets 2–22: `addDefaultPotionConfig` e `charm_hp_limit` default `150`. `getBaseDuration()` fallback `30`, `getExtendTimeDuration()` fallback `8`. `rollToSeduce(int,double,RandomSource)` (offsets 0–23) usa `random.nextInt(0, base) + (int)bonus >= base`; a conversão para `int` acontece na chamada. Conteúdo de `CHARM_BLACKLIST` e config efetiva: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectCharm.onResolveEntity` → `rollToSeduce` → `applyPotion`/`EntityCarryMEI` (ENTHRALLED) ou `tame`/`setTamed`/`callAddTrustedUUID`/`setInLove` → `playHeartParticles`. `NecroticFocus.hasFocus` e `FoxInvoker` são componentes do provedor, não adaptadores Black Arcana.
6. **Autoria, estado e persistência:** autor Alexthw; owner é o `Player` caster gravado no `EntityCarryMEI`; estado de tamagem/confiança pertence à entidade-alvo. A classe declara apenas campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são o blacklist, o limite de HP, as quatro tentativas com seus `base`/`bonus`, o bônus de Necrotic Focus e o efeito `ENTHRALLED`. Um perk não deve burlar blacklist/HP cap, duplicar owner ou transformar tame em controle de players; o RNG é interno ao servidor, não à UI. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config efetiva, tags, rewards de tame, C2S/multiplayer e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Charm

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_charm` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Charm**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 30.
- **Schools:** provider registry plus Necromancy added in post-init.
- **Compatible augments:** Extend Time, Duration Down, Amplify.
- **Provider-specific defaults/limits:** potion 30s; extend 8; charm_hp_limit 150.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Charm is server/player-driven, blacklist-aware and source-default health-limited to targets below 150 max HP.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe exata:** [`EffectCharm.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectCharm.java) fonte pinned 0.7.10.1, sem prova de byte-equality ao JAR.
- **Admissão:** cast válido só para shooter `Player` em `ServerLevel`, alvo `Mob` não `CHARM_BLACKLIST`; admite `mob.getMaxHealth()<GENERIC_INT` (default 150) ou UUID especial de desenvolvimento, depois divide Enemy/NeutralMob e Animal.
- **Chance hostil:** `resistance=10+100*(currentHealth/maxHealth)` convertido para int na chamada; `chanceBoost=10+5*ampMultiplier`, com +50 se undead e `NecroticFocus.hasFocus`; sucesso quando `rand.nextInt(0,resistance)+chanceBoost>=resistance`. No sucesso aplica `ENTHRALLED` com duração `getBaseDuration()*20+getExtendTimeDuration()*getDurationInTicks` e owner.
- **Domesticadores:** TamableAnimal, AbstractHorse, Fox e Animal love têm tentativas individuais com `rollToSeduce(100 ou 90,25*(1+ampMultiplier),random)`; isso não equivale a controle de inimigos e não garante sucesso em todos os mobs.
- **Perks:** evitar bônus que ignorem blacklist/HP cap, duplicação de tame/owner ou uso de efeitos de controle em players; sorteio não é função da UI.
- **Estado:** ✅ ID JAR + código exato no source commit; ⚠️ gameplay/config/host/auxiliares requerem confirmação; ⛔ adapter de perk RPG não implementado, sem duplicar status, mana ou dano.


---
