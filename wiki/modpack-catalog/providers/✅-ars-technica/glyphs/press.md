# Ars Technica 2.7.6 — Press

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_press`. Tipo: **Effect**; Tier source: **II**; mana default: **100**; escola: **Manipulation**.
- **Augments:** AOE, Extract, Sensitive, Superheat. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectPress.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectPress.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Ramos em ordem:** hit em `DepotBlock` cria diretamente `ArcanePressEntity` vinculada ao depot. Em entidades de item: **Sensitive tem prioridade** e cria `ArcanePackEntity` se `canDoAnyPack`; senão **Extract** agrega fluidos via `ArcaneFusionFluids.pickupFluidsAround(...,8)` ao redor do impacto e do caster quando distinto e cria `ArcaneCompactEntity` se receita; default cria `ArcanePressEntity` sobre itens com receitas de pressing.
- **Capacidade:** `maxAmount=Math.round(4*(1+(int)Math.round(AOE)))*(TransmutationFocus?2:1)`. `speed=4.0*(focus?2.5:1)`. Packing grid `clamp((int)ampMultiplier+2,1,3)`. O valor real de itens consumidos deve ser confirmado nos executores de processamento.
- **Heat/gramática:** para Extract, `AugmentSuperheat` seleciona `SUPERHEATED`; senão próximo `EffectSmelt` seleciona `HEATED`; caso contrário `NONE`. `getPressModeFromCluster` e `ISubsequentEffectProvider` tornam dependente da ordem da sequência. Não fazer `Smelt` separado para um mesmo cluster sem contrato.
- **Perks:** manipular custo, heat, throughput ou Source externamente pode duplicar processamento; o provider mantém a liquidação de fluidos/itens e o controle Create.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_press`; classe `com.zeroregard.ars_technica.glyphs.EffectPress`, construtor `(String,String)`; literais `glyph_press`/`Press` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** ramos: hit em `DepotBlock` cria `ArcanePressEntity` vinculada ao depot; em `ItemEntity`, `Sensitive` tem prioridade e cria `ArcanePackEntity` quando `canDoAnyPack`; senão `Extract` agrega fluidos via `pickupFluidsAround(...,8)` (constante `bipush 8` offsets 175/215) e cria `ArcaneCompactEntity` se houver receita; o default cria `ArcanePressEntity` sobre itens com pressing. `getSpellContextAdditionalTooltip` usa `SubsequentContextHelper.getCluster` e `getPressModeFromCluster` (offsets 0–16).
3. **Efeitos primários e secundários:** `getSuppliedHeatForCompact(SpellStats,SpellContext)` (offsets 0–52): `hasBuff(AugmentSuperheat.INSTANCE)` → `HeatCondition.SUPERHEATED` (offset 10), próximo `EffectSmelt` → `HEATED` (45), senão `NONE` (52). `RecipeHelpers.findCompactingMatch(...HeatCondition)` em 243 e `ArcaneCompactEntity.<init>` em 282; `addFreshEntity` em 291 e 447. Tooltips padrão `Press`, `Compact`, `Pack` (offsets 0–21 do `getDefaultAdditionalTooltip`).
4. **Parâmetros e fórmulas exatos:** `defaultTier()` 0–3 = `SpellTier.TWO`; `getDefaultManaCost()` 0–2 = `bipush 100`; `getSchools()` 0–14 = `MANIPULATION`; `getCompatibleAugments()` 0–32 = `AOE`, `Extract`, `Sensitive`, `AugmentSuperheat.INSTANCE`; sem `addDefaultAugmentLimits` nesta classe. `maxAmount=Math.round(4*(1+round(aoe)))*(TransmutationFocus?2:1)` e `speed=4.0f*(focus?2.5f:1)` usam `DEFAULT_SPEED 2.0f`/`2.5f` nos offsets 46–55; raio de fluidos `8` e o heat são declarados, não config medida.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `EffectPress.onResolve*` → (`ArcanePressEntity` | `ArcanePackEntity` | `ArcaneCompactEntity`) → `addFreshEntity`; ramo Extract → `pickupFluidsAround(...,8)` → `getSuppliedHeatForCompact` → `RecipeHelpers.findCompactingMatch`. `SUBSEQUENT_GLYPHS` alimenta o tooltip. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE`, `SUBSEQUENT_GLYPHS` e campos de tooltip. `N/A` para NBT do glyph, com justificativa: estado de processamento/fluido vive nas entidades e no Create.
7. **Interoperabilidade e design de perks:** observáveis são a prioridade Sensitive, o raio `8`, o heat `SUPERHEATED/HEATED/NONE`, `DEFAULT_SPEED` e o foco. A gramática é dependente da ordem do cluster; um perk não deve emitir `Smelt` separado para o mesmo cluster nem duplicar processamento. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectPress` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Corpo das entidades executoras, saldo de fluidos/itens, foco efetivo, claims e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
