# Glyph Press

**Estado 3.4.5:** ✅ contrato técnico estático certificado no JAR SHA-exato. Estação nova em 3.4.5, distinta da Spell Loom.

## Contrato técnico estático — 3.4.5

1. **Identidade e proveniência:** bloco `ars_n_spells:glyph_press`, classe `com.otectus.arsnspells.block.GlyphPressBlock`/`GlyphPressBlockEntity`, job `GlyphPressJob`, receitas `com.otectus.arsnspells.glyph.recipe.GlyphPressRecipes`, menu `menu.GlyphPressMenu`. Provider `ars_n_spells` 3.4.5, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`. Receita de craft: shaped `GSG/PLP/OOO`, resultado `ars_n_spells:glyph_press`, condicionada a `irons_spellbooks`. Evidência: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md), seções 4 e 6.

2. **Ativação, causalidade e condições:** `enable_glyph_press` default `true` (javap 2317–2320). Desligado, um job em andamento é **cancelado** e os itens permanecem na estação, recuperáveis à mão ou por automação. A estação só inicia job se houver Source suficiente no buffer interno; `GlyphPressBlockEntity` possui fases explícitas (`Phase`) e estados (`State`). `network.GlyphPressRequestHandler` valida ações de cliente. Press ociosa nunca escaneia jars.

3. **Efeitos primários e secundários:** converte uma fonte elegível (scroll/fonte de glyph) em um glyph importado, consumindo catalisador e Source. `GlyphPressJob` representa a conversão; o resultado final é um `ImportedGlyphItem`/portador correspondente, não um cast e não dano. Falha de Source ou config interrompe sem duplicar item.

4. **Parâmetros e fórmulas exatos:** `glyph_press_source_capacity` default `4000` (faixa `1000..100000`), dimensionado para cobrir a conversão mais cara default `3000` (javap 2403–2408). `glyph_press_source_scan_interval_ticks` default `20` (`5..200`) — javap 2421–2426. `glyph_press_source_radius` default `4` blocos (`1..8`), apenas chunks já carregados — javap 2430–2435. Tag `ars_n_spells:glyph_press_catalysts` contém `ars_nouveau:source_gem`. Receita de placa: shapeless `smooth_stone + gold_nugget + amethyst_shard → 2 blank_glyph_plate`.

5. **Grafo técnico e consumidores:** `GlyphPressMenu`/`GlyphPressRequestHandler` → `GlyphPressBlockEntity` → `GlyphPressJob` → `GlyphPressRecipes.entries()`/`GlyphPressPlan` → `glyph.catalog.ImportedGlyphCatalog` → `glyph.ImportedGlyphRegistration`/`ImportedGlyphItem`. `GlyphPressSourceBuffer` (ISourceCap, receive-only, `MAX_RECEIVE=1000`) e `SourceUtil.canTakeSource(pos, level, radius)` fornecem/consomem Source próximo no tick da block entity; `loot_table/blocks/glyph_press.json` e `advancement/craft_spell_loom.json` cobrem progressão de descoberta.

6. **Autoria, estado e persistência:** fase/estado do job e buffer de Source pertencem ao `BlockEntity`; a relíquia de catálogo é mantida por `RetainedCatalogs` no disco global do provider. Cancelamento por config preserva itens. Serialização NBT detalhada do BlockEntity não foi verificada (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** capacidade, raio e intervalo são parâmetros de leitura. Perks devem respeitar a autoridade da estação sobre o job e o catálogo; não iniciar conversão paralela nem creditar glyph sem o consumo de Source correspondente. `NO_MUTATION`/`mutating_hook=NOT_VERIFIED`/fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c -constants com.otectus.arsnspells.block.GlyphPressBlockEntity`, `...block.GlyphPressJob`, `...glyph.recipe.GlyphPressRecipes`; leitura direta de `recipe/glyph_press.json`, `recipe/blank_glyph_plate.json` e `tags/item/glyph_press_catalysts.json`; `AnsConfig` 3.4.5 linhas 2317–2435. Config efetiva e QA de estação em mundo real `NOT_TESTED`.
