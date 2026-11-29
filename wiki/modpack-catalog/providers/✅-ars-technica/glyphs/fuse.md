# Ars Technica 2.7.6 — Fuse

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_fuse`. Tipo: **Effect**; Tier source: **I**; mana default: **75**; escola: **Manipulation**.
- **Augments:** AOE, Superheat. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectFuse.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectFuse.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Causalidade:** `onResolveEntity` e `onResolveBlock` convertem alvo/posição em `ArcaneFusionEntity`, criam `spellContext.makeChildContext()`, cancelam contexto pai (`setCanceled(true)`) e usam `resolver.getNewResolver(newContext)`; entidade executora possui seu próprio lifecycle.
- **Modos:** `getFusionType`: começa `regular`; se `stats.getAugments()` inclui Superheat, escolhe `super` e retorna; senão lê o próximo AbstractEffect na sequência e, se for `EffectSmelt.INSTANCE`, define `heated`; qualquer outro effect mantém `regular`. O scan avança cursor do contexto.
- **Perks:** não recompensar nova Mastery por cada contexto filho ou saída de mixing; mana, chance de receita e saldo de itens continuam sob autoridade de Ars Technica/Create.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_fuse`; classe `com.zeroregard.ars_technica.glyphs.EffectFuse`, construtor `(String,String)`; literais `glyph_fuse`/`Fuse` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** `onResolveEntity` e `onResolveBlock` convertem alvo/posição em `ArcaneFusionEntity`, criam `SpellContext.makeChildContext()`, chamam `SpellContext.setCanceled(true)` (offset 40 em `onResolve*`) e `resolver.getNewResolver(newContext)`; a entidade executora tem lifecycle próprio. `getSubsequentEffectGlyphs()` retorna o array `SUBSEQUENT` (offsets 0–3 do getter).
3. **Efeitos primários e secundários:** criação da entidade via `Level.addFreshEntity` (offset 73). `getSpellContextAdditionalTooltip` varre efeitos seguintes (offsets 0–97): `AugmentSuperheat.INSTANCE` → tooltip `Superheated Mixing`; `EffectSmelt.INSTANCE` → `Heated Mixing`; qualquer outro → `Mixing`. `getDefaultAdditionalTooltip` expõe `Mixing`, `Heated Mixing`, `Superheated Mixing` (offsets 0–18).
4. **Parâmetros e fórmulas exatos:** `defaultTier()` 0–3 = `SpellTier.ONE`; `getDefaultManaCost()` 0–2 = `bipush 75`; `getSchools()` 0–14 = `MANIPULATION`; `getCompatibleAugments()` 0–20 = `AOE` e `AugmentSuperheat.INSTANCE`; sem `addDefaultAugmentLimits` nesta classe. O modo de fusão depende da presença de Superheat e do próximo efeito, não de um número configurável aqui.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `EffectFuse.onResolve*` → `ArcaneFusionEntity.<init>` → `addFreshEntity`; em paralelo `SpellContext.makeChildContext`/`setCanceled`/`getNewResolver` e o scan de `SUBSEQUENT`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE`, `SUBSEQUENT` e campos de config. `N/A` para NBT próprio do glyph, com justificativa: o progresso da fusão vive na entidade filha e nas recipes Create.
7. **Interoperabilidade e design de perks:** observáveis são o contexto filho, o `setCanceled(true)`, o gate Superheat e os três tooltips. Um perk não deve gerar nova Mastery por contexto filho nem repetir o mixing. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectFuse` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Corpo de `ArcaneFusionEntity`, chance de receita, saldo de itens, config efetiva e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
