# Ars Technica 2.7.6 — Obliterate

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_obliterate`. Tipo: **Effect**; Tier source: **III**; mana default: **100**; escola: **Manipulation**.
- **Augments:** Sensitive, Amplify, Fortune. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectObliterate.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectObliterate.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Execução:** onResolveEntity ou onResolveBlock converte impacto em `ArcaneHammerEntity` via `resolve(...)`, faz `newContext=spellContext.makeChildContext()`, `spellContext.setCanceled(true)` e chama `resolver.getNewResolver(newContext)` na criação da entidade; block em Depot ainda chama `hammer.bindDepot(blockPos)`.
- **Augments:** Sensitive determina processamento de itens em vez de destruição no executor downstream, Amplify tamanho/dano, Fortune extração adicional com diminuição de retorno. **Fortune é limitada a 4** pela classe; não há fórmula de dano/loot dentro do método do glyph, portanto não preencher números sem `ArcaneHammerEntity`/config real.
- **Causalidade:** contexto filho e efeitos posteriores do hammer não representam casts novos. WorldEffectPolicy rege efeitos Black Arcana; quem altera blocos no hammer é o provider e requer QA de claims próprio.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_obliterate`; classe `com.zeroregard.ars_technica.glyphs.EffectObliterate`, construtor `(String,String)`; literais `glyph_obliterate`/`Obliterate` no init estático (offsets 233/235) e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** `onResolveEntity`/`onResolveBlock` chamam o helper privado `resolve(Entity,Vec3,Level,LivingEntity,SpellStats,SpellContext,SpellResolver)` (offsets 27 e 41), que faz `SpellContext.makeChildContext()` (22), `setCanceled(true)` (30), constrói `ArcaneHammerEntity` (33/53), aplica `setYaw` (64) e cria o contexto filho; `addFreshEntity` em 70 no chamador. Hit em Depot chama `ArcaneHammerEntity.bindDepot(BlockPos)` (offset 66). Há constantes `0.5d` (20) e `1.5707963267948966d` (27) na montagem da entidade.
3. **Efeitos primários e secundários:** a entidade executora realiza o impacto; `getBookDescription` expõe "Obliterates foes by sheer force with an arcane hammer. Use Sensitive to crush items instead of destroying them" (offset 207). `addAugmentDescriptions` documenta Sensitive (processar itens), Amplify (tamanho/dano) e Fortune (itens extras com retorno decrescente) nos offsets 149/154/159. O dano/loot numérico não está nesta classe: não preencher sem `ArcaneHammerEntity`/config.
4. **Parâmetros e fórmulas exatos:** `defaultTier()` 0–3 = `SpellTier.THREE`; `getDefaultManaCost()` 0–2 = `bipush 100`; `getSchools()` 0–14 = `MANIPULATION`; `getCompatibleAugments()` 0–26 = `Sensitive`, `Amplify`, `Fortune`; `addDefaultAugmentLimits` define `Fortune=4` (offsets 7–11). Nenhuma referência a `DamageTypes` foi encontrada nesta classe no JAR examinado — não atribuir dano de lava a Obliterate.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `EffectObliterate.onResolve*` → `ArcaneHammerEntity.<init>` → `addFreshEntity`; em paralelo `makeChildContext`/`setCanceled`/`getNewResolver` e `bindDepot`. Nenhum consumidor Black Arcana é criado; WorldEffectPolicy rege efeitos próprios.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE`, `SUBSEQUENT`/campos de tooltip. `N/A` para NBT do glyph, com justificativa: o estado do martelo e do contexto filho pertence à entidade e à API Ars.
7. **Interoperabilidade e design de perks:** observáveis são o contexto filho, `setCanceled`, o limite `Fortune=4` e as descrições de augment. Um perk não deve recompensar Mastery por contexto filho nem alterar blocos fora da autoridade do provider sem QA de claims. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectObliterate` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Corpo de `ArcaneHammerEntity`, fórmula de dano/loot, claims, config e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
