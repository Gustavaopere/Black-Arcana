# Ars Technica 2.7.6 — Pack

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_pack`. Tipo: **Effect**; Tier source: **I**; mana default: **10**; escola: **Manipulation**.
- **Augments:** Amplify, Dampen, AOE. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectPack.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectPack.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Geometria:** pesquisa ItemEntity pelo helper de AABB (expansão `2+AOE`) e agrupa por item. `getPackGridSize(amplifier)` calcula `clamp((int)amplifier+2,1,3)`: Dampen=-1→1×1, baseline0→2×2, Amplify=1→3×3. Limites padrão Amplify e Dampen de 1 cada.
- **Admissão/settlement:** exige receita `RecipeType.CRAFTING` para grade cheia de `gridSize²` unidades. Para cada grupo calcula `totalPacks = floor(sum(itemCounts)/gridSize²)`, cria cada output por `CraftingHelpers.getItem` e remove `totalPacks*gridSize²` via `ItemHelpers.subtractItemsFromItemEntities`.
- **Perks:** cada recipe pode entregar múltiplas unidades, mas cast continua único; não duplicar output/débito, nem sobrescrever max grid clamp através de atributo RPG. Acesso/validade de receitas e output efetivo pedem QA.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_pack`; classe `com.zeroregard.ars_technica.glyphs.EffectPack extends AbstractItemResolveEffect`, construtor `(String,String)`; literais `glyph_pack`/`Pack` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** herda `AbstractItemResolveEffect.onResolve` (AABB `2.0d + getAoeMultiplier()`, offsets 13–18; `onResolveEntities` em 103). `EffectPack.onResolveEntities` agrupa `ItemEntity` por item e exige receita `RecipeType.CRAFTING` para a grade cheia: `Level.getRecipeManager` (62) e `getRecipeFor` (71).
3. **Efeitos primários e secundários:** `getPackGridSize(amplifier)` aplica `clamp((int)amplifier+2,1,3)` (`Math.max` offset 7 e `Math.min` offset 13 no cálculo do grid): Dampen −1 → 1×1, base 0 → 2×2, Amplify +1 → 3×3. Para cada grupo, `totalPacks=floor(sum(itemCounts)/gridSize²)`; cada output é criado via `CraftingHelpers.getItem` e `totalPacks*gridSize²` unidades são removidas por `ItemHelpers.subtractItemsFromItemEntities`. Cast continua único.
4. **Parâmetros e fórmulas exatos:** `defaultTier()` 0–3 = `SpellTier.ONE`; `getDefaultManaCost()` 0–2 = `bipush 10`; `getSchools()` 0–14 = `MANIPULATION`; `getCompatibleAugments()` 0–26 = `Amplify`, `AOE`, `Dampen`; `addDefaultAugmentLimits` fixa `Amplify=1` (7–11) e `Dampen=1` (24–28). O clamp 1–3 é declarado no bytecode, não config medida.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `AbstractItemResolveEffect.onResolve` → `EffectPack.onResolveEntities` → `RecipeManager.getRecipeFor(CRAFTING,...)` → `CraftingHelpers.getItem`/`ItemHelpers.subtractItemsFromItemEntities`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE` sem NBT próprio. `N/A` para sync/reload, com justificativa: empacotamento é resolvido no servidor sobre entidades de item e recipes.
7. **Interoperabilidade e design de perks:** observáveis são o grid `clamp(amp+2,1,3)`, `totalPacks`, os limites 1/1 e a AABB `2+aoe`. Um perk não deve duplicar output/débito nem sobrescrever o clamp por atributo RPG. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectPack` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Validade de receitas, output efetivo, claims e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
