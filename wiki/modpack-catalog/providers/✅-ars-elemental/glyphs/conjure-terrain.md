# Ars Elemental 0.7.12.1 — Conjure Terrain

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @12, `EffectConjureTerrain.INSTANCE`, mana padrão 20, tier ONE. `data/ars_elemental/recipe/glyph_conjure_terrain.json` · `ars_nouveau:glyph`. Inscrição com `exp=27` e `ars_nouveau:earth_essence` + `minecraft:dirt`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_conjure_terrain`; classe `alexthw.ars_elemental.common.glyphs.EffectConjureTerrain`, construtor offsets 0–8 com `conjure_terrain` / `Conjure Terrain` → `ElementalAbstractEffect`, `INSTANCE` no init estático offsets 47–57; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 12–15. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveBlock` (offsets 0–498) resolve o bloco a partir de `SpellStats`, do `SpellContext` e das tags; a colocação só ocorre ao chamar `GlyphEffectUtil.placeBlocks` em offset 495. Não cria root cast nem novo evento de mundo fora do helper.
3. **Efeitos primários e secundários:** seleção por `getBuffCount(AugmentAmplify)`: com Randomize, escolhe um elemento aleatório da tag correspondente (`getRandomElement`), com fallback em `Blocks.COBBLESTONE`, `Blocks.DIRT`, `Blocks.SAND` ou `Blocks.STONE`; sem Randomize, os defaults são `DIRT` (count 0), `COBBLESTONE` (1) e `COBBLED_DEEPSLATE` (2). Tags `ars_elemental:conjureable/{dirt,cobble,stone,sand}` criadas no init estático (offsets 0–44) e lidas via `registryOrThrow(Registries.BLOCK).getTag(...).orElseThrow()`. Quando `SpellContext.hasNextPart()`, consome `nextPart()` enquanto for `AbstractEffect`: `EffectConjureWater` troca para `MUD`; `EffectCrush` troca para `SAND` (tag sand quando randomizado) ou `SANDSTONE`/`RED_SANDSTONE`; `EffectSmelt` troca para `STONE` (tag stone) ou `DEEPSLATE`; ao final ajusta `setCurrentIndex(getCurrentIndex()+1)` (offsets 467–472). Parte não reconhecida regredia o cursor no checkpoint histórico; no bytecode vigente o consumo ocorre em ramo próprio e não foi revalidado além dos offsets citados. O bloco final é passado como `defaultBlockState()` a `GlyphEffectUtil.placeBlocks`; claims e regras de colocação pertencem ao helper.
4. **Parâmetros e fórmulas exatos:** mana default `20` (offsets 0–3). `defaultTier()` **não é sobrescrito** nem por `EffectConjureTerrain` nem por `ElementalAbstractEffect` (que só define o construtor); em `AbstractSpellPart.defaultTier()` do JAR `ars_nouveau-1.21.1-5.14.0.jar`, offset 0 retorna `SpellTier.ONE`. Tier efetivo via config: `NÃO VERIFICADO`. Escolas `CONJURATION` + `ELEMENTAL_EARTH`; augments `AOE`, `Pierce`, `Amplify`, `Randomize` (offsets 1–32). `addDefaultAugmentLimits` offsets 0–34 fixa `Amplify=2` e `Randomize=1`. O count de Amplify, não o `ampMultiplier`, seleciona o material.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectConjureTerrain.onResolveBlock` → `Registries.BLOCK`/tags → `SpellContext.nextPart`/`setCurrentIndex` → `com.alexthw.sauce.util.GlyphEffectUtil.placeBlocks`. O helper vem do JAR aninhado `sauce-1.21.1-0.0.74.113.jar` (SHA-256 `E46494D1530F395BD6347F854ED2E381A339FEADC7AE418B9469718B1D7CA652`) e sua semântica completa não foi auditada. Nenhum handler Black Arcana é assumido.
6. **Autoria, estado e persistência:** autor Alexthw; caster é o `LivingEntity` do contexto; o cursor do `SpellContext` é estado transitório do feitiço, não NBT deste glyph. A classe não declara sincronização/reload próprios: `N/A` com justificativa. Blocos colocados são estado do mundo, não deste objeto.
7. **Interoperabilidade e design de perks:** observáveis são o `buffCount(Amplify)`, as quatro tags, os limites 2/1, as combinações com Conjure Water/Crush/Smelt, o cursor do contexto e o callsite de `placeBlocks`. Alterar `ampMultiplier` em `EffectResolveEvent.Pre` não equivale a alterar `getBuffCount(Amplify)`; duplicar colocação ou burlar claims exigiria contrato provider-native e QA de nível 3. Sem hook homologado; `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos, hashes e despejo de `AbstractSpellPart`/`ElementalAbstractEffect` no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config efetiva, conteúdo das tags no pack, `placeBlocks`, recipe de aprendizado, Claims, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Conjure Terrain

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_conjure_terrain` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Conjure Terrain**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** I.
- **Mana source-default:** 20.
- **Schools:** Conjuration, Earth.
- **Compatible augments:** AoE, Pierce, Amplify, Randomize.
- **Provider-specific defaults/limits:** Amplify limit 2; Randomize limit 1.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Conjure Terrain composes provider-side with Conjure Water, Crush and Smelt and uses provider block placement logic; this does not bypass Black Arcana `WorldEffectPolicy` for Black Arcana-owned effects.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Classe:** [`EffectConjureTerrain.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectConjureTerrain.java), commit exato `fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d`, identidade estática do JAR físico já provada separadamente.
- **Escolha de bloco por count:** a classe usa **`spellStats.getBuffCount(AugmentAmplify.INSTANCE)`**, não apenas `getAmpMultiplier()`: zero seleciona DIRT (ou tag terrain com Randomize), um COBBLESTONE (ou tag cobble com Randomize), dois COBBLED_DEEPSLATE. `Randomize` e Amplify default limit 1/2.
- **Interação com próximos glyphs:** quando `spellContext.hasNextPart()`, consome partes até o próximo `AbstractEffect`; se Conjure Water com amp0 troca por MUD; se Crush troca por SAND/tag sand (amp0) ou SANDSTONE/RED_SANDSTONE (amp>0); se Smelt com amp1 vira STONE/tag, com >1 DEEPSLATE. Se não reconhecido regride `currentIndex` uma posição. A busca mexe no cursor do `SpellContext`, mas não cria novo cast.
- **World effects:** delega a criação a `GlyphEffectUtil.placeBlocks(...toPlace.defaultBlockState())`; autorização de claims/placement exige auditoria desse helper e teste instalado. **Perks:** modificar `ampMultiplier` em `EffectResolveEvent.Pre` não equivale a modificar `getBuffCount(Amplify)`; evitar interfaces genéricas incorretas e double placement.
- **Estado:** ✅ fonte/métodos source-located, ID confirmada no JAR; ⚠️ código-fonte→bytes JAR não equivalentes comprovados, config/QA de host não validados; ⛔ hook e adapter de perks RPG/Black Arcana não aprovados, sem duplicar mana ou efeitos.


---
