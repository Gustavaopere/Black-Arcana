# Ars Technica 2.7.6 — Whirl

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_whirl`. Tipo: **Effect**; Tier source: **II**; mana default: **40**; escola: **Manipulation, Air**.
- **Augments:** AOE, Extend Time. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectWhirl.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectWhirl.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Output:** somente servidor em branches Block/Entity; instancia `ArcaneWhirlEntity` com `radius=1.5f+aoeMultiplier*0.33f` e `duration=360+Math.toIntExact(Math.round(durationMultiplier*40))` ticks. RuneCaster posiciona efeito no próprio caster; hit Depot recebe `bindDepot`.
- **Gramática:** examina próximo `AbstractEffect` e seleciona processamento Create: Conjure Water→`SPLASHING`, Flare→`SMOKING`, Smelt→`BLASTING`, Hex→`HAUNTING`; outro efeito deixa `processingType=null`. A lista `ISubsequentEffectProvider` também informa tooltip/cluster.
- **Perks:** AOE e duração podem afetar áreas persistentes e perf; não reutilizar a entidade do provider como origem independente para procs/charged casts. Mudanças de receita precisam preservar contexto e Source/itens.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_whirl`; classe `com.zeroregard.ars_technica.glyphs.EffectWhirl`, construtor `(String,String)`; literais `glyph_whirl`/`Whirl` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** branches Block/Entity apenas no servidor; `ArcaneWhirlEntity.<init>` recebe `radius=1.5f + aoeMultiplier*0.33f` (`ldc 1.5f` offset 136, `ldc 0.33f` 140) e `duration=360 + Math.toIntExact(Math.round(durationMultiplier*40))` (`sipush 360` 144, `ldc2_w 40.0d` 109–110 com `Math.round` 21). RuneCaster posiciona no próprio caster; hit em Depot recebe `bindDepot`. `getSubsequentEffectGlyphs()` retorna `SUBSEQUENT` (offsets 0–3 do getter).
3. **Efeitos primários e secundários:** `addFreshEntity` em 162; constantes de espalhamento `0.5d` (54–67) e `-1.0d` (78–108) compõem a área. `getSpellContextAdditionalTooltip` (692–741) mapeia efeitos seguintes: `EffectConjureWater`→`Washing`, `EffectFlare`→`Smoking`, `EffectSmelt`→`Smelting`, `EffectHex`→`Haunting`, senão `null`; `getDefaultAdditionalTooltip` (677–689) expõe esses quatro rótulos.
4. **Parâmetros e fórmulas exatos:** `defaultTier()` 0–3 = `SpellTier.TWO`; `getDefaultManaCost()` 0–2 = `bipush 40`; `getSchools()` 0–20 = `MANIPULATION` e `ELEMENTAL_AIR`; `getCompatibleAugments()` 0–20 = `AOE`, `ExtendTime`; sem `addDefaultAugmentLimits` nesta classe. Raio `1.5+0.33*aoe`, duração `360+round(40*durationMult)` e constantes `0.5/-1.0` são literais de bytecode, não config medida.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `EffectWhirl.onResolve*` → `ArcaneWhirlEntity.<init>` → `addFreshEntity`; `SUBSEQUENT`/tooltip mapeiam efeitos para `Washing/Smoking/Smelting/Haunting`. Nenhum consumidor Black Arcana é criado; processamento pertence ao Create.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE`, `SUBSEQUENT`, campos de tooltip. `N/A` para NBT do glyph, com justificativa: duração/raio vivem na entidade de área.
7. **Interoperabilidade e design de perks:** observáveis são raio, duração, `ExtendTime`, o mapeamento de quatro efeitos e `bindDepot`. AOE/duração afetam área persistente e performance; um perk não deve reutilizar a entidade provider como origem independente de procs. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectWhirl` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Corpo de `ArcaneWhirlEntity`, custo de performance, recipes, claims e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
