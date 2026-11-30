# Ars Technica 2.7.6 — Polish

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_polish`. Tipo: **Effect**; Tier source: **II**; mana default: **120**; escola: **Manipulation**.
- **Augments:** AOE. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectPolish.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectPolish.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Bifurcação:** se hit Block é `DepotBlock`, instancia `ArcanePolishEntity` vinculada ao Depot e retorna; caso contrário herda busca AABB de ItemEntity e filtra com `SandPaperPolishingRecipe.getMatchingRecipes`, criando uma entidade de processamento na posição do item válido mais próximo.
- **Capacidade/velocidade:** `aoeBuff=(int)Math.round(aoeMultiplier)`, `maxAmount=Math.round(4*(1+aoeBuff))*(focus?2:1)`, `speed=2.0*(focus?2.5:1)` via `SpellResolverHelpers.hasTransmutationFocus(resolver)`; não garantir igualdade de número de outputs sem ler o worker `ArcanePolishEntity`.
- **Perks:** foco Transmutation e AOE possuem papéis independentes em throughput; uma perk que recrie polimento lado RPG violaria a autoridade Create/Ars Technica. Exigir budget por entidades de processamento e persistência.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_polish`; classe `com.zeroregard.ars_technica.glyphs.EffectPolish extends AbstractItemResolveEffect`, construtor `(String,String)`; literais `glyph_polish`/`Polish` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** bifurcação: hit em `DepotBlock` instancia `ArcanePolishEntity` vinculada ao Depot e retorna; caso contrário herda a busca AABB de `ItemEntity` e filtra por `SandPaperPolishingRecipe.getMatchingRecipes`, criando a entidade na posição do item válido. Em `onResolve`/`onResolveEntities`, `aoeBuff=Math.round(getAoeMultiplier())` (offsets 48–51 e 87–90) e o campo `DEFAULT_SPEED` é lido em 85/124.
3. **Efeitos primários e secundários:** `maxAmount=Math.round(4*(1+aoeBuff))` com multiplicador `2.5f` quando há foco (`DEFAULT_SPEED` 2.0f × 2.5f nos offsets 85–94 e 124–133); `speed=2.0f*(focus?2.5f:1)`. Constante `0.5d` em 125/213 para centragem e `Level.addFreshEntity` em 165/239 cria a entidade de processamento. A equivalência de outputs depende do worker `ArcanePolishEntity`, não auditado.
4. **Parâmetros e fórmulas exatos:** `defaultTier()` 0–3 = `SpellTier.TWO`; `getDefaultManaCost()` 0–2 = `bipush 120`; `getSchools()` 0–14 = `MANIPULATION`; `getCompatibleAugments()` 0–14 = apenas `AOE`; sem `addDefaultAugmentLimits` nesta classe. `DEFAULT_SPEED=2.0f` e o fator `2.5f` são literais de bytecode, não valores de config medida.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `EffectPolish.onResolve` → (Depot → `ArcanePolishEntity` | `AbstractItemResolveEffect.onResolve` → AABB → `SandPaperPolishingRecipe.getMatchingRecipes`) → `addFreshEntity`. `SpellResolverHelpers.hasTransmutationFocus` decide o multiplicador. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE` e `DEFAULT_SPEED`. `N/A` para NBT do glyph, com justificativa: throughput e persistência pertencem à entidade de processamento e ao Create.
7. **Interoperabilidade e design de perks:** observáveis são `round(aoe)`, `DEFAULT_SPEED 2.0f`, o fator `2.5f` de foco e `addFreshEntity`. AOE e foco têm papéis independentes; um perk não deve recriar polimento lado RPG. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectPolish` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Corpo de `ArcanePolishEntity`, foco efetivo, recipes, claims e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
