# Ars Technica 2.7.6 — Insert

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_insert`. Tipo: **Effect**; Tier source: **I (herdado no Ars host compilado)**; mana default: **15**; escola: **Manipulation**.
- **Augments:** AOE, Split. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectInsert.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectInsert.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Scan espacial:** `AbstractItemResolveEffect` lê ItemEntity em AABB `2+aoe`; depois `getContainersInArea(pos,world,(int)(2+aoe))` varre **cada BlockPos** do cubo e seleciona BlockEntity que implementa `Container`. AOE grande cresce cubicamente, exigindo budget.
- **Sem Split:** usa `StorageHelpers.getValidStorePos` e `ItemHandlerHelper.insertItemStacked(handler,stack,false)`; descarta ItemEntity só quando inserted íntegro, senão mantém residual. **Com Split:** divide `totalItems/validPositions.size()` e resto por alvo, insere em cada cap e recalcula stack residual.
- **Risco source-only:** `processItemsSplit` calcula divisão/módulo por `validPositions.size()` sem teste local para lista vazia; a lista vem de helper e pode ter condição não óbvia. Não afirmar crash runtime sem teste. Tier I é herdado de `AbstractSpellPart.defaultTier()` da dependência Ars 5.11.0, não explícito em EffectInsert.
- **Perks:** não conceder ganho por quantidade de recipientes ou recolher stacks duas vezes. Observar capacidade NeoForge de cada container e invariantes de duplicação.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_insert`; classe `com.zeroregard.ars_technica.glyphs.EffectInsert extends AbstractItemResolveEffect`, construtor `(String,String)`; literais `glyph_insert`/`Insert` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** `AbstractItemResolveEffect.onResolve` coleta `ItemEntity` em AABB `2.0d + getAoeMultiplier()` (offsets 13–18) e chama `onResolveEntities` (103). `EffectInsert.onResolveEntities` usa `StorageHelpers.getValidStorePos(Level,List,ItemStack)` (offset 5 do ramo sem Split), `getValidStorePositions(...)` (offset 5 do ramo Split) e `ItemHandlerHelper.insertItemStacked(IItemHandler,ItemStack,false)` (offsets 47 e 137); `ItemStack.setCount` em 203 reconcilia o residual.
3. **Efeitos primários e secundários:** sem Split, insere em um contêiner válido e descarta a `ItemEntity` apenas se o stack foi inserido por inteiro; com Split, reparte `total/validPositions.size()` e o resto por posição, inserindo em cada cap. A divisão/módulo não exibem teste local para lista vazia no bytecode inspecionado: não afirmar crash sem QA.
4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–2 = `bipush 15`; `getSchools()` 0–14 = `MANIPULATION`; `getCompatibleAugments()` 0–20 = `AOE`, `Split`; sem `addDefaultAugmentLimits` nesta classe. **`defaultTier()` está ausente em `EffectInsert`**: o tier é herdado de `AbstractSpellPart.defaultTier()`, que no host instalado Ars Nouveau 5.13.5 retorna `SpellTier.ONE` (`javap -classpath ars_nouveau-1.21.1-5.13.5.jar -p -s -c ...AbstractSpellPart`, offsets 0–3). Valor antigo "Tier I herdado no host compilado" é confirmado no host físico, não literal nesta classe.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `AbstractItemResolveEffect.onResolve` → `EffectInsert.onResolveEntities` → `StorageHelpers.getValidStorePos(itions)` → `ItemHandlerHelper.insertItemStacked` → `setCount`. Nenhum consumidor Black Arcana é criado; capacidades pertencem a NeoForge.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE` e sem NBT próprio. `N/A` para sync/reload do glyph, com justificativa: a operação é transacional sobre capacidades do nível no servidor.
7. **Interoperabilidade e design de perks:** observáveis são a AABB `2+aoe`, a varredura de `BlockPos` do cubo, `insertItemStacked` e o residual via `setCount`. Um perk não deve conceder ganho por quantidade de contêineres nem recolher stacks duas vezes. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectInsert` e `javap -classpath <ars_nouveau-1.21.1-5.13.5.jar> -p -s -c com.hollingsworth.arsnouveau.api.spell.AbstractSpellPart`; dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Corpo de `StorageHelpers`, lista vazia, contagens, claims e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
