# Codex Entries — `codex_entry`, `lost_codex_entry`, `ancient_codex_entry`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Registry IDs: `ars_additions:codex_entry` (tier I), `ars_additions:lost_codex_entry` (tier II), `ars_additions:ancient_codex_entry` (tier III)
- Classes: `CodexEntry`, `CodexEntryLost`, `CodexEntryAncient`; capability de aprendizagem: Ars Nouveau `IPlayerCap`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`; a certificação atual usa somente o JAR SHA-exato e os JSONs do ZIP
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Três IDs de registro com comportamento de classe próprio: `CodexEntry` retorna `SpellTier.ONE` e XP `55`; `CodexEntryLost` retorna `TWO` e XP `160`; `CodexEntryAncient` retorna `THREE` e XP `480` (`CodexEntry` offsets 147-183; `CodexEntryLost` 10-20; `CodexEntryAncient` 10-20). São três identidades independentes porque cada uma altera tier e fallback; `CodexEntry` é a raiz comum do algoritmo de uso.

`CodexEntry` tem `Rarity.UNCOMMON`, `stacksTo(1)` e `isFoil() == true` (offsets 3-21). Evidência: [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3, dumps `javap-...CodexEntry{,Lost,Ancient}.txt`, `javap-...AddonSetup.txt`, JSONs `loot_table/chests/*.json`.

## 2. Ativação, causalidade e condições

`use` só executa a lógica própria fora do cliente e em `ServerLevel`; caso contrário delega a `Item.use` (offsets 23-41). Obtém `CapabilityRegistry.getPlayerDataCap(player)`; sem capability retorna ao comportamento padrão. `getPossibleGlyphs` (offsets 130-145) parte de `GlyphRegistry.getSpellpartMap().values().stream()` e aplica filtros:

1. glifo habilitado pela config do Ars Nouveau;
2. não pertencente a `ItemTagDatagen.FORGOTTEN_KNOWLEDGE_GLYPHS`;
3. não contido em `GlyphRegistry.getDefaultStartingSpells()`;
4. não conhecido (`IPlayerCap.knowsGlyph`);
5. `getConfigTier() == getTier()` do código (`isValidGlyph`).

Em seguida, `use` reaplica `this.isValidGlyph` ao stream (offsets 56-62), repetindo o filtro de tier antes da escolha. `'FORGOTTEN_KNOWLEDGE_GLYPHS'` é a tag de exclusão declarada no provider; a lista de config efetiva do pack não foi verificada.

## 3. Efeitos primários e secundários

Com candidatos: escolha aleatória via `RandomSource.nextInt(list.size())`, `IPlayerCap.unlockGlyph(glyph)`, `CapabilityRegistry$EventHandler.syncPlayerCap(player)` e mensagem de parabéns (offsets 126-166). Duplicatas não são forjadas porque o filtro `knowsGlyph` precede a escolha. O `ItemStack.consume(1, player)` é comum aos dois ramos e fica no fim (offsets 169-179).

Sem candidatos: `ExperienceOrb.award(ServerLevel, player.position(), getExpAmount(random))` e mensagem `chat.ars_additions.codex_entry.no_glyphs`, sem unlock (offsets 84-123). `ItemStack.consume(1, player)` é executado uma única vez no fim (offsets 169-179), tanto no caminho com glifo quanto no fallback. Os XP são vanilla, não Ars recipe XP, RPG Skill Tree XP, Mastery ou progressão Black Arcana.

## 4. Parâmetros e fórmulas exatas

- Tiers: `ONE`/`TWO`/`THREE`; XP de fallback `55`/`160`/`480`.
- Filtro de tier usa `AbstractSpellPart.getConfigTier()` comparado ao `getTier()` do item; o da classe base é `ONE`.
- `stacksTo(1)`, `Rarity.UNCOMMON`, `isFoil=true`.
- N/A para dano, AOE e duração: uso é instantâneo e pontual.
- `AddonSetup` insere `CODEX_ENTRY` em `DungeonLootTables.BASIC_LOOT` (offsets 61/83); os JSONs `arcane_library`, `nexus_tower` e `ruined_portal` têm `ars_additions:codex_entry` com `set_count` uniform `1.0–4.0`.

## 5. Grafo técnico e consumidores

`Item.use` → `CodexEntry.use` → `CapabilityRegistry.getPlayerDataCap` → `getPossibleGlyphs` → filtros → `RandomSource.nextInt` → `IPlayerCap.unlockGlyph` → `syncPlayerCap` → `ItemStack.consume`. Caminho alternativo: sem lista → `ExperienceOrb.award`. Consumidor é a capability do Ars Nouveau; Black Arcana não deve manter ledger paralelo de glifos aprendidos nem reatribuir XP vanilla como Mastery.

## 6. Autoria, estado e persistência

Owner é o jogador via capability; não há dano atribuído. Estado persistido pelo provider é o conhecimento de glifos no `IPlayerCap` do Ars Nouveau; o item não carrega estado de aprendizado próprio. Projeto/mudança de mundo: N/A. Aquisição de Lost/Ancient fora de datapacks não foi demonstrada neste JAR; a afirmação histórica de que são "unobtainable by default" permanece como fonte histórica, não como novo certificado de universo fechado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: três tiers, três XP de fallback, filtros de exclusão e `BASIC_LOOT`/chests. Um perk não deve desbloquear glifos fora da capability, duplicar XP ou usar a tag de esquecimento como autoridade de aprendizado. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou `bipush 55` em `CodexEntry`, `sipush 160` em `CodexEntryLost`, `sipush 480` em `CodexEntryAncient`, as cinco etapas de `getPossibleGlyphs`, a reaplicação de `isValidGlyph` em `use`, o `consume(1, ...)` único nos dois ramos e os valores `1.0–4.0` nos JSONs. Config efetiva de glifos, tabelas de loot de datapack e aquisição de Lost/Ancient em runtime: `NÃO VERIFICADOS`. `provider_universe_closed=false`; esta ficha cobre um recorte de 3 IDs e não encerra o provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md), `javap -p -s -c` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only dos JSONs do ZIP. Sem QA física, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Três IDs/tiers com classes e XP próprios no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3 |
| Comportamento | Uso server-only, filtros, unlock via `IPlayerCap`, sync e consumo. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3 |
| Parâmetros e escala | `55/160/480` XP; tiers `ONE/TWO/THREE`; `1.0–4.0` em chests; `stacksTo(1)`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Jogador; uso instantâneo; N/A para AOE/duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | XP vanilla de fallback; nenhum custo Source/Mastery; capability é autoridade. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3 |
| Integração e autoridade | Provider-owned; sem ledger paralelo; nenhum hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; config/QA pendentes. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §1, §3 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
