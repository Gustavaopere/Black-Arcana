# Ars Elemental 0.7.12.1 — Create Geyser

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @90, `EffectGeyser.INSTANCE`, mana padrão 40, tier TWO. `data/ars_elemental/recipe/glyph_geyser.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `ars_nouveau:fire_essence` + `ars_nouveau:water_essence` + `minecraft:magma_block` + `minecraft:wind_charge`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_geyser` — o literal da instância é `geyser` com rótulo `Create Geyser` (init estático offsets 0–14); esta ficha `create-geyser.md` documenta `EffectGeyser`, não uma identidade separada chamada `geyser`. Classe `alexthw.ars_elemental.common.glyphs.EffectGeyser` → `ElementalAbstractEffect`; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 90–93. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolve` aborta no cliente e opera em `ServerLevel`; a direção padrão é UP, preservando a face do hit em bloco quando Sensitive está presente. A busca da base recua pelo vetor oposto à direção até encontrar bloco não-ar (limite derivado de `height*2` no checkpoint histórico, não reauditado em offsets neste lote). Ausência de base válida encerra sem spawn.
3. **Efeitos primários e secundários:** cria `EntityLavaGeyser` quando `CompatUtils.fireCheck(resolver)` é verdadeiro, senão `EntityGeyser`. Altura `max(0, 4 + 2 * ampMultiplier)` e duração em ticks `POTION_TIME * 20 + (int)(EXTEND_TIME * durationMultiplier * 20)`. Dano, `SOAKED`, fogo e ciclo de vida são responsabilidade da entidade invocada, não desta classe; o spawn não prova dano aceito em alvo.
4. **Parâmetros e fórmulas exatos:** mana default `40`; `SpellTier.TWO`; escolas `ELEMENTAL_WATER` + `ELEMENTAL_FIRE`; augments `Sensitive`, `AOE`, `Amplify`, `Dampen`, `ExtendTime`, `DurationDown` (offsets 0–21). `buildConfig` offsets 2–17: `addExtendTimeConfig(1)` e `addPotionConfig(5)`. `height = max(0, 4 + 2 * ampMultiplier)`; `durationTicks = POTION_TIME*20 + (int)(EXTEND_TIME*durationMultiplier*20)`; sem clamp local declarado na classe. Config efetiva instalada: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectGeyser.onResolve` → `CompatUtils.fireCheck` → `EntityLavaGeyser`/`EntityGeyser` → ciclo de vida da entidade. `CompatUtils` e as entidades são componentes do provedor; suas tabelas de compatibilidade não foram auditadas aqui. Nenhum callsite Black Arcana é assumido.
6. **Autoria, estado e persistência:** autor Alexthw; caster é o `LivingEntity` do resolver; a entidade gerada é world-owned. A classe declara apenas campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são mana/tier, as duas escolas, os seis augments, `addExtendTimeConfig(1)`, `addPotionConfig(5)`, a altura `4+2*amp`, a duração em ticks e o gate `fireCheck`. Sensitive altera direção e não concede imunidade; mudar altura/raio afeta uma entidade do mundo, portanto exigiria boundary provider-native e QA de nível 3. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** hashes e comandos no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config efetiva, conteúdo de `fireCheck`, dano/loop das entidades, C2S/multiplayer e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Create Geyser

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_geyser` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Create Geyser**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 40.
- **Schools:** Water, Fire.
- **Compatible augments:** Sensitive, AoE, Amplify, Dampen, Extend Time, Duration Down.
- **Provider-specific defaults/limits:** potion/lifetime 5s; extend 1; base height 4 + 2× amplification.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe exata:** [`EffectGeyser.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectGeyser.java) fonte pinned 0.7.10.1, sem prova de byte-equality ao JAR.
- **Dimensão/altura:** `onResolve` aborta client; `height=(float)max(0,4+2*ampMultiplier)`; `aoe=(float)getAoeMultiplier()`. Direção padrão UP; Sensitive preserva face do hit em bloco, permitindo lateral. Procura base não-air recuando pelo vetor oposto à direção até cerca de `height*2` tentativas.
- **Duração/tipo:** `duration=POTION_TIME.get()*20+(int)(EXTEND_TIME.get()*durationMultiplier*20)`, defaults 5 segundos e +1 segundo, sem clamp local. Cria `EntityLavaGeyser` se `fireCheck(resolverContext)` verdadeiro, senão `EntityGeyser`; lifecycle de damage/Soaked/Fire está nessa entidade, não no glyph.
- **Perks:** mudança de altura/raio afeta entidade world-owned; Sensitive não é imunidade. Não inferir alcance de fogo/fluido de um único campo do glyph.
- **Estado:** ✅ ID JAR + código exato no source commit; ⚠️ gameplay/config/host/auxiliares requerem confirmação; ⛔ adapter de perk RPG não implementado, sem duplicar status, mana ou dano.


---
