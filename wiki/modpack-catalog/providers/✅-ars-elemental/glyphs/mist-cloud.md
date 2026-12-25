# Ars Elemental 0.7.12.1 — Mist Cloud

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @96, `EffectMist.INSTANCE`, mana padrão 40, tier TWO. `data/ars_elemental/recipe/glyph_mist.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `ars_nouveau:water_essence` + `ars_nouveau:air_essence` + `minecraft:phantom_membrane` + `minecraft:blue_ice`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_mist`; classe `alexthw.ars_elemental.common.glyphs.EffectMist`, construtor `(String,String)` offsets 0–3 delega a `ElementalAbstractEffect.<init>`; literais `mist`/`Mist Cloud` no init estático offsets 4–6; `INSTANCE` no offset 11; registro incondicional em `registerGlyphs()` offsets 96–99 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolve` (offsets 0–56) retorna se `Level.isClientSide` (offset 1): somente servidor. Calcula `ticks=(int)(100.0+20.0*stats.getDurationMultiplier())` (offsets 8–21) e raio `(float)(3.0+stats.getAoeMultiplier())` (offsets 24–32), cria `EntityMistCloud(level, BlockPos.containing(hitResult.getLocation()), ticks, radius)` (offsets 36–51) e `Level.addFreshEntity` (offset 52). Não exige `LivingEntity`; a descrição declara obscurecimento visual e perda de alvo de mobs.
3. **Efeitos primários e secundários:** único efeito é a entidade `EntityMistCloud` persistida no mundo; comportamento interno da nuvem (efeito de visão/IA) **não foi auditado neste lote** e pertence ao provider. Nenhum dano, cura ou potion é aplicado por `EffectMist`.
4. **Parâmetros e fórmulas exatos:** mana default `40` (`getDefaultManaCost`, `bipush 40`); `SpellTier.TWO` (`defaultTier`); escola `ELEMENTAL_WATER`; augments `AugmentAOE`, `AugmentExtendTime`, `AugmentDurationDown` (descrições: AOE aumenta tamanho, Extend aumenta vida, Duration reduz vida). `buildConfig` não é sobrescrito (herdado). Constantes `100.0`, `20.0`, `3.0` são declaradas no `onResolve`, não valores de config medida. Config efetiva do pack: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectMist.onResolve` → `EntityMistCloud.<init>` → `Level.addFreshEntity`. Nenhum consumidor Black Arcana é criado; handlers da nuvem ficam na fronteira funcional.
6. **Autoria, estado e persistência:** autor Alexthw; `owner`/shooter vem do `SpellContext`, sem campo próprio. A classe declara apenas `INSTANCE`; `N/A` para NBT/sincronização/reload próprios, com justificativa. Estado da nuvem pertence à entidade, não ao glyph.
7. **Interoperabilidade e design de perks:** pontos observáveis são o gate server-side, `ticks` e raio derivados de `SpellStats`, a criação de `EntityMistCloud`, mana/tier/escola. Um perk não deve reimplementar a nuvem nem duplicar `addFreshEntity`; não há hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Internals de `EntityMistCloud`, config efetiva, C2S/multiplayer e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Mist Cloud

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_mist` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Mist Cloud**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 40.
- **Schools:** Water.
- **Compatible augments:** AoE, Extend Time, Duration Down.
- **Provider-specific defaults/limits:** hardcoded lifetime 100 + durationMultiplier×20 ticks; radius 3 + AoE multiplier.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe:** [`EffectMist.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectMist.java), commit exato `fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d`, identidade estática do JAR físico já provada separadamente.
- **Criador server-side:** `onResolve` retorna quando `world.isClientSide`; calcula `duration=(int)(100+getDurationMultiplier()*20)` em ticks e `radius=(float)(3.0+getAoeMultiplier())`, cria `EntityMistCloud(world,BlockPos.containing(hitLocation),duration,radius)` e chama `world.addFreshEntity(mist)`.
- **Atributos sem clamp local:** este método não aplica `Math.max` a radius/duration. O efeito de obscurecer visão ou perder target pertence ao `EntityMistCloud` downstream e não é inferido como evento de hit. Config default mana 40, tier II, augments AOE/ExtendTime/DurationDown.
- **Perks:** áreas persistentes requerem limites de raio, lifetime, mobs por tick, carregamento de chunks e deduplicação. Sem contrato validado não alterar o entity runtime via RPG ou reinventar concealment Black Arcana.
- **Estado:** ✅ fonte/métodos source-located, ID confirmada no JAR; ⚠️ código-fonte→bytes JAR não equivalentes comprovados, config/QA de host não validados; ⛔ hook e adapter de perks RPG/Black Arcana não aprovados, sem duplicar mana ou efeitos.

---
