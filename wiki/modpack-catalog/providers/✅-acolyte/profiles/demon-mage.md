# `profiles/demon-mage` — archetype Demon Mage — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `DemonMageEntity`, `ArchetypeLoader`, `ArchetypeProfile`, `ArchetypeUtils`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`); nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

This is an Acolyte loadout/configuration surface and adds **0 Acolyte-owned spells**.

`data/acolyte/archetype/demon/mage.json` supplies the `demon/mage` key returned by `DemonMageEntity`#getArchetypeName()Ljava/lang/String;` (PCs 0–2). It contains 11 entries, in the order below, with total weight **76**. Entries omit explicit IDs, so the loader assigns `demon/mage:0` through `demon/mage:10`. These are profile IDs, not entity registry IDs.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `DemonMageEntity`#getArchetypeName() | PCs 0–2: devolve a chave `demon/mage`. |
| S2 | `ArchetypeProfile#fromJson(JsonObject)` | PCs 0–917: defaults, slots, stats e listas. |
| S3 | `ArchetypeLoader#rollProfile(String,Random,ServerLevelAccessor,BlockPos)` | PCs 0–94: filtro biome e sorteio. |
| S4 | `ArchetypeLoader#rollWeighted(List,Random)` | PCs 0–106: `nextInt(sum)` e acumulado. |
| S5 | `DemonMageEntity`#registerArchetypeGoals()V | metas e parâmetros da role. |


Resource authority: `data/acolyte/archetype/demon/mage.json`, `profiles[0..10]`; these tables are a factual transcription of identifiers and numeric settings, not redistributed JSON.

## 2. Ativação, causalidade e condições

All entries omit `biomes`, `name` and `skin`; every shipped entry is eligible in every biome. Each entry has probability `weight/76` in this unchanged publisher pool. The tier totals are 40/76 for tier 1, 24/76 for tier 2 and 12/76 for tier 3. Reloaded datapacks can change that denominator and eligibility. The [loadout pipeline](../systems/archetype-loadout-pipeline.md) documents parsing, filtering, ordinal IDs, persistence and equipment application.

All seven biome folders use this same loadout pool: **desert, jungle, plains, savanna, snowy, swamp and taiga**. Skin variant is chosen independently as 0, 1 or 2; the packaged paths are `acolyte:textures/entity/generic_skin/<folder>/demon<variant>.png`. Folder resolution checks biome path text in order: `taiga`, `desert`, `jungle`, `savanna`, `snowy` or `frozen`, `swamp`, then `badlands`→`desert`; everything else resolves to `plains`. Thus these 21 skin combinations do not establish 21 different spell pools.

## 3. Efeitos primários e secundários

The main `WizardAttackGoal` receives each row's interval as its lower interval and that value +20 as its upper interval. It receives spell-quality bounds `[quality, quality+0.1]`, so tier 1/2/3 main-cast quality ranges are `[0.2,0.3]`, `[0.3,0.4]`, `[0.4,0.5]`. Conversion from quality to the selected spell's concrete level is delegated to Iron's `WizardAttackGoal`; this Acolyte binary does not provide a fixed numeric level for those main casts. Barrage and single-use calls supply level bounds **1–1**. Barrage interval defaults to **80–100 ticks**, count **1**; first single-use delay defaults to **30–50 ticks**. Host casting time, cooldown, range, projectile behavior, mana and spell damage remain host-defined; the interval bounds are goal inputs, not guaranteed cast-completion cadence.

## 4. Parâmetros e fórmulas exatas

HP uses Minecraft health points (2 HP = 1 heart); armor and attack are base attribute values before equipment and host combat resolution. Intervals use game ticks, with 20 ticks = 1 second at the nominal tick rate. `quality` is a host goal parameter, not a spell level. All entries default to XP reward 15, barrage count 1 and first-single-use delay 30 ticks; none overrides movement speed 0.25 or follow range 24 blocks.

| Profile suffix | Tier | Weight | HP | Base attack | Base armor | `attack_interval` | `quality` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `:0` | 1 | 10/76 | 20.0 | 0.0 | 0.0 | 30 | 0.2 |
| `:1` | 1 | 10/76 | 20.0 | 0.0 | 0.0 | 30 | 0.2 |
| `:2` | 1 | 10/76 | 20.0 | 0.0 | 0.0 | 30 | 0.2 |
| `:3` | 1 | 10/76 | 20.0 | 0.0 | 0.0 | 30 | 0.2 |
| `:4` | 2 | 6/76 | 30.0 | 0.0 | 2.0 | 30 | 0.3 |
| `:5` | 2 | 6/76 | 30.0 | 0.0 | 2.0 | 30 | 0.3 |
| `:6` | 2 | 6/76 | 30.0 | 0.0 | 2.0 | 30 | 0.3 |
| `:7` | 2 | 6/76 | 30.0 | 0.0 | 2.0 | 50 | 0.3 |
| `:8` | 3 | 4/76 | 40.0 | 0.0 | 4.0 | 30 | 0.4 |
| `:9` | 3 | 4/76 | 40.0 | 0.0 | 4.0 | 30 | 0.4 |
| `:10` | 3 | 4/76 | 40.0 | 0.0 | 4.0 | 30 | 0.4 |

Namespace key: `I:` = `irons_spellbooks:`, `M:` = `minecraft:`, `A:` = `acolyte:`. Every listed spell belongs to Iron's. `—` means an empty slot/list. All defense and utility lists are empty; all attack/mobility lists not explicitly shown are empty. Equipment names identify items, not copied item definitions.

| Suffix | Attack list | Barrage | Single-use | Mobility list | Equipment by slot |
|---|---|---|---|---|---|
| `:0` | `I:magic_missile` | — | — | — | mainhand `I:copper_spell_book` |
| `:1` | `I:icicle` | — | — | — | mainhand `I:copper_spell_book` |
| `:2` | `I:firebolt` | — | — | — | mainhand `I:copper_spell_book` |
| `:3` | `I:firecracker` | — | — | — | mainhand `I:copper_spell_book` |
| `:4` | `I:blood_needles` | `I:ray_of_siphoning` | — | — | mainhand `I:iron_spell_book`; chest `A:wizard_tier2_chestplate` |
| `:5` | `I:ball_lightning` | `I:chain_lightning` | — | — | mainhand `I:iron_spell_book`; chest `A:wizard_tier2_chestplate` |
| `:6` | `I:guiding_bolt` | `I:wisp` | — | — | mainhand `I:iron_spell_book`; chest `A:wizard_tier2_chestplate` |
| `:7` | `I:poison_breath` | `I:root` | — | — | mainhand `I:iron_spell_book`; chest `A:wizard_tier2_chestplate` |
| `:8` | `I:wither_skull` | — | `I:summon_swords` | `I:teleport` | mainhand `I:gold_spell_book`; chest `A:wizard_tier3_chestplate` |
| `:9` | `I:guiding_bolt` | `I:arrow_volley` | `I:summon_vex` | — | mainhand `I:gold_spell_book`; chest `A:wizard_tier3_chestplate` |
| `:10` | `I:acupuncture` | `I:blood_slash` | `I:raise_dead` | — | mainhand `I:gold_spell_book`; chest `A:wizard_tier3_chestplate` |

Every shipped entry omits `head`; `DemonEntity` consequently equips one random cosmetic horn item from `acolyte:demon_horns_0` through `acolyte:demon_horns_3`. Chest, legs and feet follow the profile (omitted slots clear); mainhand is applied only when currently empty. Offhand is parsed by the schema but is not applied by the shared equipment population method. Non-null items applied by `ArchetypeUtils` receive drop chance 0.

## 5. Grafo técnico e consumidores

`ModUtils.resolveBiomeFolder` → `ArchetypeLoader` → `ArchetypeProfile.fromJson/matchesBiome` → `DemonEntity.finalizeSpawn` → `ArchetypeUtils` → `DemonMageEntity.registerArchetypeGoals` → `WizardAttackGoal`/barrage/single-use/mobility goals. Consumidores: [demon-mage](../entities/demon-mage.md) e [casting](../goals/casting.md); as 31 referências de spells permanecem sob Iron's.

## 6. Autoria, estado e persistência

Acolyte detém o resource, o parser, o sorteio e os goal inputs; `DemonEntity` detém atributos, equipamento, skins e NBT; Iron's detém spell registry, quality→level e resolução de cast; Minecraft detém atributos e dano final. Nenhum level fixo de main cast é declarado aqui.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Contrato de configuração/seleção do provider; não cria identidade de spell, perk, Stage ou registro duplicado. |
| Targeting / proteção | Sem alvo de ataque, raio próprio ou verificação de proteção nesta superfície; limites de IA pertencem às fichas de entidade/goal. |
| Dano / cura / atributos | Atributos são valores-base de entrada; dano final, cura e resistência pertencem ao host e a outros contratos. |
| Custos / casting / mana | Sem mana, XP ou custo de spell nesta superfície, salvo quando o contrato de recrutamento declara emerald. |
| Delay / cooldown / recast | Intervalos são entradas de goal ou de relógio de contrato; não são cooldown de spell nem garantia de cadência em jogo. |
| Movimento / animação | N/A nesta superfície; movimento, animação e target policy pertencem às fichas de entidade/goal. |
| Persistência / multiplayer | Persistência documentada quando há NBT; reload/restart, cliente e multiplayer permanecem `NOT_TESTED`. |
| Eventos / Mastery / exatamente uma liquidação | Nenhum evento local ou liquidação de perk homologado; não premiar Mastery por seleção, spawn ou leitura de gamerule. |

## 8. Validação e pendências

Resolvido no dump SHA-exato e no JSON pinado: 11 perfis, pesos 10×4/6×4/4×3, stats e slots conferidos. A segunda leitura crítica confirmou `registerArchetypeGoals` PC 196, `fromJson` PC 917, `finalizeSpawn` PC 203 e `resolveBiomeFolder` PC 135. Nenhum hook mutador homologado.

`NOT_TESTED`: reload, spawn em bioma, cast real/quality→level, mana/cooldown de Iron's, equipamento/drop, restart, servidor dedicado, multiplayer e balanceamento.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Resource key `demon/mage`, 11 entradas, ordinal IDs e pesos no dump SHA-exato. | §1; dossiê §2–4 |
| Comportamento | Loader, matching de biome, roll ponderado e aplicação de stats/goals lidos em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | Pesos 10/10/10/10/6/6/6/6/4/4/4 (76), HP 20/30/40, armor 0/2/4, intervalos 30/50, quality 0.2/0.3/0.4 e quality bounds +0.1. | Esta ficha, §4; dossiê §4 |
| Alvo, área, duração | Sem alvo na seleção; range/cast são do host Iron's. | Esta ficha, §§2–4 |
| Custos e aprendizagem | N/A nesta superfície. | Esta ficha, §7; sistemas/recruitment-contract.md quando aplicável |
| Integração e autoridade | Acolyte (loader/profile/utils) → metas da role → Iron's/vanilla; sem adapter ou hook homologado. | Esta ficha, §§5–7 |
| Grau de validação | Bytecode SHA-exato e 6 JSONs resource lidos do JAR; QA físico e hook pendentes. | Dossiê §3–4 |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`, `perk_certification=NOT_CERTIFIED`, `installed_artifact_identity=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
