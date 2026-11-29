# Ars Technica 2.7.6 — Superheat

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_superheat`. Tipo: **Augment**; Tier source: **III**; mana default: **150**; escola: **Fire**.
- **Augments:** nenhum augment adicional. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`AugmentSuperheat.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/AugmentSuperheat.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Natureza:** `AugmentSuperheat extends AbstractAugment`; `getDefaultManaCost=150`, Tier III, escola Fire, `getCompatibleAugments()` vazio. Não invoca efeito/receita por si.
- **Uso source-located:** `EffectFuse` detecta a presença de `AugmentSuperheat` em `spellStats.getAugments()` e escolhe fusion type `super`; `EffectPress` com Extract usa `hasBuff(AugmentSuperheat.INSTANCE)` para `HeatCondition.SUPERHEATED`.
- **Perks:** modificar Superheat não garante heating universal de magias Ars nem novo cast; precisa de compatibilidade na gramática e de validação da entidade de processamento/receita Create.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** augment; ID `ars_technica:glyph_superheat`; classe `com.zeroregard.ars_technica.glyphs.AugmentSuperheat extends AbstractAugment`, construtor `(String,String)`; literais `glyph_superheat`/`Superheat` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** não possui `onResolve` próprio: é um modificador de gramática. `getDefaultManaCost()` 0–3 = `sipush 150`; `defaultTier()` 0–3 = `SpellTier.THREE`; `getSchools()` 0–14 = `ELEMENTAL_FIRE`; `getCompatibleAugments()` 0–8 constrói `Set.of()` vazio (`anewarray` tamanho 0). `getBookDescription` registra "When used in combination with Fuse, super-heats ingredients" (literal verificado no bytecode).
3. **Efeitos primários e secundários:** o augment não invoca efeito/receita por si. Consumidores observados no mesmo JAR: `EffectFuse.getSpellContextAdditionalTooltip` compara `AugmentSuperheat.INSTANCE` (offset 250 do dump de EffectFuse) para escolher `Superheated Mixing`; `EffectPress.getSuppliedHeatForCompact` usa `SpellStats.hasBuff(AugmentSuperheat.INSTANCE)` (offset 85 do dump de EffectPress) para `HeatCondition.SUPERHEATED`.
4. **Parâmetros e fórmulas exatos:** mana `150` (`sipush`), tier `THREE`, escola `ELEMENTAL_FIRE`, nenhum augment compatível e nenhum `addDefaultAugmentLimits` nesta classe. Esses valores são literais de bytecode do JAR SHA-exato; custo debitado efetivo depende da API Ars e da config instalada (`NÃO VERIFICADO`).
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `AugmentSuperheat.INSTANCE` → consumido por `EffectFuse` (modo `super`) e `EffectPress`/`getSuppliedHeatForCompact` (`SUPERHEATED`). Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE` sem campos de estado. `N/A` para NBT/sync, com justificativa: augment é uma presença na lista de spell parts, sem estado próprio persistente.
7. **Interoperabilidade e design de perks:** observáveis são a presença em `SpellStats.getAugments()/hasBuff`, o custo `150`, tier `THREE` e escola `ELEMENTAL_FIRE`. Modificá-lo não garante heating universal nem novo cast; exige compatibilidade de gramática e validação da entidade/receita Create. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.AugmentSuperheat` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Config efetiva, outros consumidores fora do recorte e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
