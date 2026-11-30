# Ars Technica 2.7.6 — Carve

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_carve`. Tipo: **Effect**; Tier source: **I**; mana default: **10**; escola: **Manipulation**.
- **Augments:** Amplify, Dampen, AOE. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectCarve.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectCarve.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Admissão/seleção:** herda `AbstractItemResolveEffect.onResolve`, que reúne `ItemEntity` em AABB de raio por eixo `2 + spellStats.getAoeMultiplier()` e agrupa as entidades por `Item`. Busca primeiro receita vanilla `STONECUTTING` válida para o item; se ausente, tenta Create `CUTTING`/`CuttingRecipe`.
- **Escolha por AMP:** `amplifier<0` pede resultado cujo identificador descritivo contenha `slab`; `>0` procura `wall` em Stonecutting e `stairs` no branch Create saw; zero procura `stairs`. Critério de matching é substring da `getDescriptionId` do item resultante, não contrato semântico universal de bloco; pode depender de datapacks e traduções de objetos.
- **Liquidação:** para cada entity com recipe, computa `inputCount * outputCount`, divide em stacks pelo maxStackSize, gera ItemEntity e então descarta a entity original. Métodos alternativos de crafting de slab/stair/wall estão presentes na classe mas **não são invocados por onResolveEntities nesta revisão**; não somar suas saídas.
- **Perks/risco:** limite padrão Amplify/Dampen 1. Não executar nova conversão de itens pelo RPG, nem emitir Mastery por unidade transformada; recipes de Create, overflow de contagem e deduplicação demandam QA.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_carve`; classe `com.zeroregard.ars_technica.glyphs.EffectCarve extends AbstractItemResolveEffect`, construtor `(String,String)`; literais `glyph_carve`/`Carve` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** herda `AbstractItemResolveEffect.onResolve`: AABB por eixo `2.0d + getAoeMultiplier()` (offsets 13–18) e chamada a `onResolveEntities` (offset 103). `EffectCarve.onResolveEntities(List<ItemEntity>,...)` consulta `Level.getRecipeManager` e `getAllRecipesFor` (offsets 37–53), primeiro para `STONECUTTING` e depois para o tipo de serra do Create; seleção por `amplifier`: negativo procura `slab` (literal offset 16), positivo procura `wall` em stonecutting (27) e `stairs` no ramo Create, zero procura `stairs` (32/39), sempre via `Item.getDescriptionId().contains(String)` (503/539).
3. **Efeitos primários e secundários:** para cada item com receita, combina `inputCount*outputCount`, reparte em stacks pelo `maxStackSize` (constantes `bipush 6` offset 10 e `bipush 9` offset 38 no cálculo auxiliar), cria `ItemEntity`, `ItemStack.setCount` (90) e descarta a entidade original. `Math.min` (75) limita a contagem. Métodos auxiliares de slab/stair/wall presentes na classe **não são chamados** por `onResolveEntities` nesta revisão: não somar suas saídas.
4. **Parâmetros e fórmulas exatos:** `defaultTier()` 0–3 = `SpellTier.ONE`; `getDefaultManaCost()` 0–2 = `bipush 10`; `getSchools()` 0–14 = `MANIPULATION`; `getCompatibleAugments()` 0–26 = `Amplify`, `AOE`, `Dampen`; `addDefaultAugmentLimits(Map<ResourceLocation,Integer>)` define `Amplify=1` (offsets 7–11) e `Dampen=1` (24–28). O matching por substring de `getDescriptionId` é declarado no bytecode, não um contrato semântico universal; depende de datapack/idioma.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `AbstractItemResolveEffect.onResolve` → AABB → `EffectCarve.onResolveEntities` → `RecipeManager.getAllRecipesFor` → `ItemEntity`/`setCount`. Nenhum consumidor Black Arcana é criado; recipes e limites pertencem a Create/Ars.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE` e sem NBT próprio. `N/A` para sync/reload dedicados, com justificativa: a transformação é resolvida no servidor sobre entidades de item do nível, sem estado persistente do glyph.
7. **Interoperabilidade e design de perks:** observáveis são a AABB `2+aoe`, o critério `contains("slab"/"wall"/"stairs")`, os limites 1/1 e a contagem por stack. Um perk não deve emitir Mastery por unidade transformada nem repetir a conversão. `NO_MUTATION`/fail-closed sem hook homologado.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectCarve` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Receitas efetivas, traduções, claims, config e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
