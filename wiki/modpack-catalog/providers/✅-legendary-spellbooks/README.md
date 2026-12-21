# Legendary Spellbooks — drift note (installed 0.4.0 vs catalog 0.3.2)

Status: `VERSION DRIFT (installed 0.4.0 vs catalog 0.3.2) / 30-ACTIVE-SPELL ROSTER STRUCTURALLY UNCHANGED / SOURCE-PINNED 0.3.2 CLOSURE PRESERVED AS DOCUMENTARY / CURRENT PHYSICAL IDENTITY NOT RE-VERIFIED / NOT RE-CERTIFIED / FAIL-CLOSED`

## Installed physical authority (local modpack, this pass — 2026-12-19)

- Installed JAR: `legendary_spellbooks-neo-1.21.1-0.4.0.jar`, size `527.104` bytes, physical SHA-1 `b25e711442bd6c7754c6c57dbc153b84fd61910a`;
- `jar tf` structural inventory: `434` entries, `142` top-level classes, `META-INF/neoforge.mods.toml` (NeoForge), one mixin config `legendary_spellbooks.mixins.json`;
- all **30 cataloged active spell implementation classes** are present in the installed 0.4.0 JAR, unchanged at the class-name level, now under the repackaged layout `dev/higurashi/legendary_spellbooks/common/spells/<school>/`:
  - Annihilation 9: `AnnihilationArrowSpell`, `AnnihilationBeamSpell`, `AnnihilationBombSpell`, `AnnihilationGeyserSpell`, `AnnihilationResonanceSpell`, `AnnihilationShockwaveSpell`, `FlamebornDriftSpell`, `ReleaseRiftwalkerPredatorSpell`, `SummonFlamebornKnightsSpell`;
  - Blood 3 active: `HematiteTrishulaSpell`, `PossessedSoulBladeSpell`, `PossessedWingSpell` (plus the documented-inactive `PossessedFallingSoulBladeSpell`, same as in the 0.3.2 source notes);
  - Evocation 1: `CollapsedKingdomsLegionSpell`; Fire 3: `FlameEaterSpell`, `FlameSectorSpell`, `SentinelSaturationSpell`; Ice 2: `GlacierEruptionSpell`, `GlacierRingburstSpell`;
  - Lightning 9: `CloudRailSpell`, `CloudRingSpell`, `CumuloChargeSpell`, `EnergyBeamSpell`, `NimbusArraySpell`, `QuadTornadoSpell`, `ThunderFanburstSpell`, `TornadoSpell`, `TripleNimbusArraySpell`;
  - Nature 3: `AmbushThornsSpell`, `FossilizedFurySpell`, `OvergrownShockwaveSpell`;
- registry class `registries/LSSpellRegistry` is present (relocated from the 0.3.2 layout); the custom Annihilation school registries (`LSSchoolRegistry`, `LSDamageTypeRegistry`, `LSAttributeRegistry`, …) are present.
- No spell added or removed at the class-name level between the cataloged 0.3.2 roster and the installed 0.4.0 roster. In-class behavioral differences (formulas, settlement, school routing) between 0.3.2 and 0.4.0 are **not** assessed in this drift pass.
- Structural evidence kept at `scratch/lss_040.txt` (session scratch, not versioned).

## Drift from prior catalog (0.3.2)

- Prior catalog pin: `legendary_spellbooks-1.21.1+neo-0.3.2.jar` (sibling row #372, physical SHA-1 `bda5b1fbe50ad834a6a76ad36789743c1057ebf5`, 510.127 B), with the **30/30 `COUNTED_EXACT`** exact-binary closure (`EXACT-BINARY-SPELLS-0.3.2.md`, run `38453654179` SUCCESS) and the 17/10 source-pinned causal-engineering matrix (`PERK-CAUSAL-ENGINEERING-MATRIX-0.3.2.md`) — see below.
- Installed identity is now `0.4.0` — version/hash drift, so the 0.3.2 closures are **not** re-certified against the installed 0.4.0 artifact (fail-closed protocol, same as providers 102 / 104 / 105 / 106 / 107 / 108 / 111 / 112).
- The existing 30/30 closure and the source-pinned 0.3.2 matrix remain valid **only for the 0.3.2 artifact/source pin**; the current physical 0.4.0 identity is **NOT re-verified / NÃO revalidada**.

## Prior 0.3.2 catalog (kept below as historical; current physical identity not re-verified)

# Legendary Spellbooks — catálogo canônico

## Engenharia de perks por spell — 17/10/2026

**Identidades compiladas: ✅ 30/30 (100%). Engenharia causal por ficha: ✅ 30/30 (100% de cobertura documental source-pinned).** As **20 páginas restantes** da série anterior foram aprofundadas nesta retomada, sem criar spells ou novos adapters. [Matriz técnica das trinta](PERK-CAUSAL-ENGINEERING-MATRIX-0.3.2.md), [registry físico 30/30](EXACT-BINARY-SPELLS-0.3.2.md). A matriz e as próprias fichas incluem alcance, alvo, Source/damage, condições e limites da seleção, fórmulas de mana/power/timing, quantidades de entidades, posicionamento/area, duração, efeitos derivados e gates de QA quando aplicáveis; `N/A` e `NÃO VERIFICADO` são explícitos.

**Source authority:** `Higurashi34m/Legendary-Spellbooks@62ced2f2b2693aa841251473cbbd726fdd928ed3`, versão declarada 0.3.2. Registro JAR do addon SHA-1 `bda5b1fbe50ad834a6a76ad36789743c1057ebf5` é exato, **mas paridade de corpo de métodos e de handlers externos NÃO foi certificada**. O upstream compila contra Iron's 3.16.1/Legendary Monsters 2.1.14, enquanto o modpack usa 3.16.3/2.2.2. Nenhuma perk de targeting, DamageType, raio, hitbox, fan-out ou temporização por caster foi homologada.

**Divergências importantes:** Resonance tem UI radius 4, AABB scan 3; Shockwave mostra alcance diferente da última onda; Flame Sector e Cloud Ring compartilham `DamageSource` de outra spell em classes derivadas (`FLAME_EATER_SPELL` e `CLOUD_RAIL_SPELL`); Cumulo Charge causa dano `mobAttack`, não automaticamente Lightning; Annihilation Bomb realiza `2×floor(bulletAmount/2)` spawns secundários; Tornado e Quad Tornado apresentam políticas distintas de range/quantidade; Overgrown Shockwave pode abortar cast ao falhar `findGround`; Ambush Thorns observa `LivingDamageEvent.Pre`, não settlement. São **fatos SOURCE_CAUSALITY**, não resultados experimentais de bug/runtime.

**Barra global = —%**, com denominador ainda aberto. A [autoridade semântica global atual](../../meta/CATALOGO-GLOBAL-MAGIAS.md) registra piso **1.857 objetos / 1.855 estritos** desde a adição binária de seis glyphs próprios em Ars Zero. O histórico posterior que cita `1.856/1.854` é inconsistente com a série de provas e foi reconciliado neste checkpoint, sem acrescentar magias nesta rodada.

**Stages:** Stage 06.05 🟡; Stage 09 QA físico pendente; PR #825 draft, sem merge automático por conclusão documental. RPG Skill Tree é somente provider de Mastery/perks/gates; Legendary Spellbooks/Iron's/Legendary Monsters permanecem donos das magias.


## Atualização binária exata — 13/10/2026

✅ [Dossiê 30/30](EXACT-BINARY-SPELLS-0.3.2.md), [Java 21 #38453654179](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38453654179) **SUCCESS**. CurseForge `8255715`, **510127 bytes**, SHA-1 `bda5b1fbe50ad834a6a76ad36789743c1057ebf5` idêntico ao JAR físico #372: **30** instâncias registradas sem branches em `LSSpellRegistry`, IDs/solo classes extraídos dos campos `ResourceLocation`, escolas compiladas inspecionadas. Confiança de identidade estática `COUNTED_EXACT`; **21/39 exatos / 18/39 pendentes**, +0 raízes, mínimo 1857/1855 inalterado. A fonte pinada abaixo permanece autoridade documental para mecânicas; gameplay, configuração, Iron's 3.16.3, Legendary Monsters 2.2.2 e Survival seguem **⚠️**.


## Estado

- Mod ID: `legendary_spellbooks`
- JAR instalado: `legendary_spellbooks-1.21.1+neo-0.3.2.jar`
- Versão instalada: `0.3.2`
- Runtime alvo: NeoForge 1.21.1
- Provider base: Iron's Spells 'n Spellbooks
- Provider de conteúdo associado: Legendary Monsters
- Source pin: `Higurashi34m/Legendary-Spellbooks@62ced2f2b2693aa841251473cbbd726fdd928ed3` (`1.21.1-NeoForge`, `mod_version=0.3.2`)
- Catálogo: **30/30 spells ativos documentados e binariamente verificados (`COUNTED_EXACT` somente registro estático)**
- Estado no Black Arcana: `JÁ EXISTE / SEM ALTERAÇÃO PLANEJADA`

A modlist atual confirma o artefato `0.3.2`. O source pin acima declara a mesma versão e registra exatamente 30 spells ativos. A classe `PossessedFallingSoulBladeSpell` existe no source, porém sua linha de registro está comentada em `LSSpellRegistry`; ela é artefato não ativo e não entra no total.

## Inventário ativo por escola

### Annihilation — 9
1. [Annihilation Arrow](annihilation/annihilation-arrow.md)
2. [Annihilation Beam](annihilation/annihilation-beam.md)
3. [Annihilation Bomb](annihilation/annihilation-bomb.md)
4. [Annihilation Shockwave](annihilation/annihilation-shockwave.md)
5. [Annihilation Resonance](annihilation/annihilation-resonance.md)
6. [Annihilation Geyser](annihilation/annihilation-geyser.md)
7. [Summon Flameborn Knights](annihilation/summon-flameborn-knights.md)
8. [Release Riftwalker Predator](annihilation/release-riftwalker-predator.md)
9. [Flameborn Drift](annihilation/flameborn-drift.md)

### Blood / dual-school — 3
1. [Possessed Soul Blade](blood/possessed-soul-blade.md) — Evocation nos níveis 1–2; Blood nos níveis 3–4
2. [Hematite Trishula](blood/hematite-trishula.md)
3. [Possessed Wings](blood/possessed-wing.md)

### Evocation — 1
1. [Collapsed Kingdom's Legion](evocation/collapsed-kingdoms-legion.md)

### Fire — 3
1. [Flame Eater](fire/flame-eater.md)
2. [Flame Sector](fire/flame-sector.md)
3. [Sentinel Saturation](fire/sentinel-saturation.md)

### Ice — 2
1. [Glacier Eruption](ice/glacier-eruption.md)
2. [Glacier Ringburst](ice/glacier-ringburst.md)

### Lightning — 9
1. [Cloud Rail](lightning/cloud-rail.md)
2. [Cloud Ring](lightning/cloud-ring.md)
3. [Nimbus Array](lightning/nimbus-array.md)
4. [Triple Nimbus Array](lightning/triple-nimbus-array.md)
5. [Thunder Fanburst](lightning/thunder-fanburst.md)
6. [Tornado](lightning/tornado.md)
7. [Quad Tornado](lightning/quad-tornado.md)
8. [Energy Beam](lightning/energy-beam.md)
9. [Cumulo Charge](lightning/cumulo-charge.md)

### Nature — 3
1. [Ambush Thorns](nature/ambush-thorns.md)
2. [Overgrown Shockwave](nature/overgrown-shockwave.md)
3. [Fossilized Fury](nature/fossilized-fury.md)

## Escola Annihilation

`legendary_spellbooks:annihilation` é uma escola real do provider. Ela registra atributo próprio de spell power, resistência própria, foco/tag própria e damage type `ANNIHILATION` do Legendary Monsters. Black Arcana não deve reclassificar seus spells como Ender/Fire nem recriar um segundo pipeline de dano/resistência.

## Aquisição e progressão provider-native

`LSSpellScrollLootProvider` liga pools de scrolls a bosses específicos do Legendary Monsters: Cloud Golem, The Obliterator, Annihilation Pursuer, Frostbitten Golem, Possessed Paladin, Ancient Guardian, Lava Eater, Overgrown Colossus, Skeletosaurus e Dune Sentinel. As páginas individuais preservam os ranges/weights declarados no provider.

Dois spellbooks especiais também fazem parte da progressão:

- **Stormbound Grimoire:** drop do Cloud Golem; possui 12 slots, +200 Max Mana, afinidades Lightning dependentes do clima e força chuva existente a virar tempestade quando equipado em Curios.
- **Annihilator's Protocol:** drop garantido do The Obliterator no data provider; possui 10 slots, +200 Max Mana, +10% Annihilation Spell Power e vem pré-carregado com `Annihilation Geyser I` e `Annihilation Beam III`.

## Deltas e QA obrigatórios

O source `0.3.2` compila contra Iron's `3.16.1` e Legendary Monsters `2.1.14`; o pack atual usa Iron's `3.16.3` e Legendary Monsters `2.2.2`. O inventário/config estático do addon permanece source-pinned, mas integração runtime deve ser validada contra o par atual.

Divergências estáticas registradas:

- `Glacier Ringburst` tem `maxLevel=4`, enquanto o loot provider do Frostbitten Golem declara faixa `1–5`; o comportamento efetivo do nível 5 requer runtime QA.
- `StormboundSpellbookItem` concede +1 nível a `Thunder Fanburst` no mapa SUNNY, mas o tooltip constrói a linha como +2; runtime authority é o `AffinityData`, e a divergência visual precisa ser testada.
- o guia de `Fossilized Fury` diz que maior spell power aumenta o número de raptors, enquanto a implementação cria `spellLevel` raptors; o código é a authority do pin.
- `AnnihilationResonanceHandler` filtra a explosão usando `!attacker.isAlliedTo(target)` em vez de testar cada entidade candidata; friendly-fire/eligibility ao redor do alvo exige runtime QA.

Ver [TECHNICAL-AUDIT.md](TECHNICAL-AUDIT.md).
