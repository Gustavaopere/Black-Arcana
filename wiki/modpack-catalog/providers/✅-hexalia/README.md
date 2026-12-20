# Hexalia - physical installed 1.3.8.3 (drift note)

Status: ⚠️ PHYSICAL_ID_CONFIRMED (1.3.8.3) / PRIOR CATALOG WAS 1.3.7 / STRUCTURAL RECIPE COUNTS MATCH BY JAR TYPE (NOT FULL SEMANTIC RE-AUDIT) / FAIL-CLOSED

## Installed physical authority (local modpack, this pass)

- Current JAR (installed): hexalia-1.3.8.3-1.21.1-neoforge.jar
- Mod id (mods.toml): hexalia
- Runtime version (mods.toml): 1.3.8.3
- Minecraft / loader: 1.21.1 / NeoForge ([21.1,))
- Physical SHA-1: da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067
- Physical size: 3250067 bytes
- License (mods.toml): MIT
- Deps: architectury, geckolib required; curios/accessories/patchouli/emi/rei optional.

Hash/size computed locally (read-only). mods.toml extracted read-only.

## Drift from prior catalog (1.3.7)

Prior repo catalog documented 1.3.7 (SHA-1 ca90edf1664cf6d44fe7e5318c71069050499c7e, source pin 98c22aa). Installed is **1.3.8.3** (different SHA-1/size/version). The 1.3.7 source-pin claims do **not** transfer automatically.

## Structural observation (read-only JAR, not semantic certification)

From installed 1.3.8.3 JAR data/hexalia/recipe/*.json (155 files): types observed = hexalia:natures_ritual 29, hexalia:small_cauldron 9, hexalia:celestial_infusion type name not used as separate type but 6 ritual recipes carry 
itual_kind: "celestial" (celestial_crystal/galeberries/moonweave_*), matching the 23+6 structure; also mutation 21, mortar_and_pestle 13, crafting shaped/shapeless. This matches counts but is **not** a full semantic re-audit of outputs/inputs/gates; per-object behavior/runtime remains **NÃO VERIFICADO** for 1.3.8.3.

## Prior 1.3.7 catalog (kept below as historical, not re-certified for 1.3.8.3)

# Hexalia — current physical/source 1.3.7

## Status

`✅ CATALOGED / PHYSICAL 1.3.7 / COUNTED_EXACT RECIPE DATA 29/29 / RELEASE-SOURCE-PINNED 1.3.7 / NATURE'S RITUAL 23/23 / CELESTIAL INFUSION 6/6 / BREWS 9/9 / CURRENT SEMANTIC MAGIC SURFACE 29 / 1.3.7 CONTENT DELTA AUDITED / ASSEMBLED RUNTIME QA SEPARATE`

## Current physical identity

The newest physical Project Library modlist is authoritative for installed identity:

- provider: **Hexalia**;
- JAR: `hexalia-neoforge-1.3.7.jar`;
- mod id: `hexalia`;
- runtime: `1.3.7`;
- SHA-1: `ca90edf1664cf6d44fe7e5318c71069050499c7e`;
- Minecraft / loader: 1.21.1 / NeoForge.

This supersedes the older 1.3.6 filename / 1.3.5 metadata drift that remains documented below only as historical provenance.

## Release-correlated source pin

Official repository: `AstralyaStudios/Hexalia`.

Release-correlated source pin: `98c22aaf70e069c616fed5ad2dc56d2b37fcd283` on branch `hexalia-1.21.1`.

The commit is dated 2026-09-13 with message `Hexalia 1.3.7`, matching the physical/publisher release date; `gradle.properties` declares:

- `mod_version=1.3.7`;
- `minecraft_version=1.21.1`;
- NeoForge development baseline `21.1.215`.

The branch later advanced to `1230d32056f155e58ee1139c105a93eeea42fa05` (`Hexalia 1.3.7 fixes and parity cleanup`, 2026-09-21). That later same-version source is useful as maintenance provenance but is **not projected backward** as physical-release behavior unless a fact is separately release-bounded.

The installed artifact SHA-1 is known, but reproducible byte equality between the physical JAR and the release source build has not been established. Current semantic evidence is therefore `COUNTED_SOURCE_PINNED`, not exact-binary.

## 1.3.7 semantic delta

The exact 1.3.7 release source contains **23** generated `hexalia:natures_ritual` recipes and **6** generated `hexalia:celestial_infusion` recipes.

Compared with the previously cataloged 1.3.6 semantic surface:

- Nature's Ritual: **19 → 23** player-facing identities;
- Celestial Infusion: **6 → 6**, unchanged;
- net semantic delta: **+4**;
- current Hexalia semantic magic surface under the Black Arcana metric: **29 discrete provider-owned actions**.

The four new Nature's Ritual identities are:

- `hexalia:cinderhew_from_ritual_table`;
- `hexalia:heartseed_from_ritual_table`;
- `hexalia:summon_cacofey`;
- `hexalia:summon_silk_moth`.

The two summon recipes are not item recipes: they set `requires_soul=true` and produce one provider entity after the provider's soul-manifestation phase.

## Fichas individuais de 29 ações — release source 1.3.7

- **✅ 23/23 Nature's Rituals:** [índice e fichas de receitas](NATURES-RITUAL-CARDS-1.3.7.md) com recipe ID, input central, offerings, resultado, processamento e soul gate, preservando o lifecycle 1.3.7.
- **✅ 6/6 Celestial Infusions:** [índice e fichas de infusão](CELESTIAL-INFUSION-CARDS-1.3.7.md), com input/output e channel/environment costs documentados.
- **+0 identidades novas:** os 29 objetos `COUNTED_SOURCE_PINNED` já estavam contabilizados; os nove brews continuam catálogos separados e não viram ações adicionais do numerador semântico desta fase.
- **⚠️** Não elevar source pin a prova de igualdade binária, config implantada ou QA Survival. Black Arcana não duplica offerings, Source, flores, phase settlement ou resultados.

## Nature's Ritual lifecycle changed in 1.3.7

The 1.3.6 four-cardinal-brazier description is no longer current. Release-correlated 1.3.7 source:

- scans non-empty Ritual Braziers in a **horizontal radius of 8** around the Ritual Table;
- sorts available braziers deterministically by distance and block position;
- matches an arbitrary number of recipe offerings against that pool;
- requires every selected brazier to be salted at admission;
- consumes one selected offering every 40 ticks and clears that brazier's salt;
- keeps the configurable mature-crop requirement (`0..32`, default supplied by provider config) within horizontal radius 8;
- sets transformation duration to `40 ticks × selected offerings`;
- cancels if the center input or a still-required offering disappears.

For `requires_soul` recipes, finishing the offering phase does not immediately settle the ritual. The table enters `AWAITING_SOUL`. A non-player living entity killed by a player using `hexalia:athame` within radius 8 may be captured by the nearest awaiting table; a 50-tick soul-manifestation phase then creates the configured entity result. This is provider-owned admission/settlement and must not be duplicated by Black Arcana.

## Celestial Infusion 1.3.7 verification

`CelestialInfusion.java`, `CelestialInfusionRecipe.java`, and all six generated Celestial Infusion recipe JSON blobs are unchanged between the audited 1.3.6 release pin and the 1.3.7 release commit. The existing 6/6 catalog therefore remains semantically current and is repinned to the 1.3.7 release boundary.

## Atualização de contratos de brew — 27/10/2026

A comparação release-pinned dos registros **Bloodlust / Spikeskin / Siphon** na Hexalia 1.3.7 corrigiu duas leituras antigas: `ATTACK_DAMAGE` de Bloodlust e `ARMOR` de Spikeskin passaram de `0.0F` (fonte 1.3.6) para `3.0F` (fonte 1.3.7). O template `MOVEMENT_SPEED -0.10F` de Spikeskin permanece, mas seu override comum exige comprovação no jogador; Siphon conserva `ATTACK_SPEED +0.4F` e a rotina de coleta conferida. **Novidade de source da 1.3.7:** Mixin NeoForge acrescenta lifesteal de Bloodlust em `hurt HEAD` e retaliação Spikeskin em `getDamageAfterArmorAbsorb TAIL`, com comportamento e event-order físicos ainda não testados. [Proveniência e auditoria](brews/RELEASE-1.3.7-BLOODLUST-SPIKESKIN-SIPHON-ATTRIBUTE-DELTA-20261027.md). Sem nova magia, sem certificação, sem autorização de adapter. Os subcatálogos permanecem 9/9 brews e 29 rituais/infusões observados no corte registrado; perk-ready Hexalia 0/38.

## 1.3.7 non-semantic content delta

The release also adds Gravebloom Brew, Heartseed, Cinderhew, Herb Jar and five Accessories-based magical wearables (`seafoam_talisman`, `moonward_ring`, `witchheart_cluster`, `wyrd_feather`, `green_omen`). These are cataloged as provider items/effects rather than extra semantic spell/ritual identities under the current metric. Gravebloom expands the Small Cauldron brew inventory from 8 to 9; the new accessories are passive/proc equipment; Cinderhew is a weapon/tool action path; Heartseed is a consumable taming interaction.

## Individual accessory effect contracts — five independent perk candidates (27/10/2026)

The five already inventoried 1.3.7 Accessories items have now been individualized as **5/5 source-pinned candidate cards**: [Seafoam Talisman](items/seafoam-talisman.md), [Moonward Ring](items/moonward-ring.md), [Witchheart Cluster](items/witchheart-cluster.md), [Wyrd Feather](items/wyrd-feather.md) and [Green Omen](items/green-omen.md). Each identifies its registry ID, slot tag, exact consumer, quantitative effects, target, acquisition provenance, source pin, bounds, costs or N/A, deduplication and QA gaps.

**Conditional activation:** `Hexalia.initAccessoriesCompat` only attaches a live item-equipped lookup when the separate `accessories` mod is loaded. The five cards are additional **perk-relevant candidates**, not five spell/ritual casts. Semantic magic surface remains **29 ritual/infusion identities**, brew inventory **9**; technical `INDEX.md` denominator now **43** candidate cards, with **0** Hexalia certificates. Physical equivalence, loot behavior, event priority, damage and integration hooks remain unverified; do not grant static ✅ from source-only knowledge without updating the certification evidence ledger.

## Canonical subcatalogs

### Small Cauldron brews — 9/9

- [Brew catalog](brews/README.md)

The 1.3.7 release catalog contains the previous eight brews plus **Gravebloom**, for **9/9** current recipes. Gravebloom is a standard `BrewItem` with **1800 ticks = 90 s** base duration: while its effect is active, player kills of Monsters invoke the provider's moss/plant growth event. Persistent effect ticks/death hooks are not separate semantic casts.

Provider descriptions and located executable paths do not agree perfectly for several brews. Bloodlust, Hollow Silence, Siphon, Slimewalker and Spikeskin retain explicit runtime/behavior QA blockers rather than having missing semantics inferred.

### Nature's Ritual — 23/23 player-facing

- [Nature's Ritual catalog](rituals/NATURES-RITUAL-CATALOG.md)
- [Ritual output capability audit](rituals/RITUAL-OUTPUT-CAPABILITIES.md)

Current 1.3.7 source exposes 23 player-facing Nature's Ritual recipes. The previous `debug_natures_ritual` entry is not present in the current generated recipe set.

The current lifecycle scans salted non-empty Ritual Braziers within horizontal radius 8 and matches as many offerings as the recipe requires. Duration remains `40 ticks × selected offerings`; current recipes therefore extend beyond the old 2/4-brazier shape. Two new summoning rituals additionally require provider-native soul capture with an Athame after the offering phase.

Capability-bearing outputs include Aegiflora, Astrylis, Grimshade, Lourdes, Morphora, Nautilite, Windsong, four elemental nodes, Rootshaper, Kelpweave Blade, Sage Pendant, Rabbage Seeds and the four Bloomwrap armor pieces.

Important source-level examples:

- Aegiflora intercepts Creeper-sourced explosions within radius 8 and has a two-charge wither/destroy lifecycle;
- Grimshade performs skeleton/wither conversions and provides a timed non-player Wither/Weakness field;
- Nautilite provides aquatic Conduit Power/Mining Fatigue cleansing and damages Drowned/Guardians before self-destruction at expiry;
- Windsong destroys nearby projectiles while active, then destroys itself;
- Lourdes periodically removes harmful effects and maintains Regeneration on players/animals;
- Morphora executes provider `hexalia:mutation` recipes across a horizontal radius fixed at 3 in the located path;
- Rootshaper provides provider-owned adaptive pickaxe/shovel behavior plus shift-triggered 3×3 mining;
- Kelpweave Blade has water/rain dash, Slowness-on-hit and probabilistic water repair;
- Sage Pendant modifies XP-orb pickup value while in offhand and consumes durability;
- Bloomwrap pieces provide separate knockback, reflection, regeneration and movement behaviors.

### Celestial Infusion — 6/6 (1.3.7 blob-verified)

- [Celestial Infusion catalog](infusions/CELESTIAL-INFUSION-CATALOG.md)

The six source-pinned transformations are Galeberries, Celestial Crystal and four Silkweave→Moonweave armor upgrades.

The located provider lifecycle requires a valid item in a Ritual Brazier, Hex Focus, open sky/sun visibility and three Celestial/Withered Celestial Blooms in radius 3. Channel duration is 120 ticks; invalid sky/bloom state cancels. On completion the three blooms degrade one stage. Salting is not checked by the audited Celestial Infusion start path.

### Mutation — 21/21

- [Mutation catalog](mutations/MUTATION-CATALOG.md)

The source pin registers 21 `hexalia:mutation` recipes: 11 vanilla→vanilla transmutations plus 10 transformations into Hexalia plants/saplings/content.

Morphora/Mutavis remain provider authority for this transformation graph. A config field `morphoraRadius` defaults to 6, but the located Morphora activation path uses fixed `MUTATION_RADIUS = 3`; this mismatch remains a provider/runtime QA item rather than being silently reconciled.

### Mortar & Pestle — 12/12

- [Mortar & Pestle catalog](processing/MORTAR-AND-PESTLE-CATALOG.md)

The source-pinned recipe type is shapeless with 1–3 ingredients. The block entity has three unit input slots and requires three completed 20-tick spins before output settlement. A player may trigger valid spins manually, and a neighbor redstone signal may also start them.

The 12 cataloged recipes include mundane conversions plus Hexalia Salt, Mutavis, Siren Paste, Dream Paste, Spirit Powder, Ghost Powder, Fragrant Nectar, Brambleguard Salve and Mender's Salve.

Brambleguard and Mender's both use a 60-tick salve application and apply their effect for 1800 ticks. Both clear canonical `hexalia:bleeding` at application. Brambleguard then additionally removes active effects every tick when their registry path contains `bleed` or `bleeding`, regardless of namespace; Mender's applies vanilla Regeneration and does not supply that ongoing generic purge.

### Censer — 10/10 combinations

- [Censer effect catalog](censer/CENSER-EFFECT-CATALOG.md)

The source-pinned Censer is a persistent provider-owned two-herb effect engine. Default effect radius is 16, default burn duration is 7200 ticks and handlers pulse on a 40-tick interval. Player ignition and dispenser ignition are both supported paths.

The 10 registered combinations cover Tidewarden, Ethereal Grazing, Tide's Memory, Miner's Respite, Phantom Drift, Undead Veil, Withering Calm, Hollow Aura, Blighted Bloom and Tidal Pull.

This is a high-impact cross-domain surface: it can buff players, breed animals, spawn items, repair anvils, relocate items, calm undead/mobs, apply Wither, purge all MobEffects, mutate local blocks/Mushroom Cows and pull animals/monsters/items. Black Arcana must not reinterpret the repeating provider pulses as casts or double-settle their effects.

`Hollow Aura` is particularly relevant to interoperability because the source removes every active MobEffect from each LivingEntity in range without namespace/category filtering. `Blighted Bloom` is world-mutating provider behavior and must not be silently routed through Black Arcana's cast pipeline; any pack-wide protection bridge requires an explicit verified contract.

### Idols

- [Idols and capability-bearing items](items/IDOLS-AND-CAPABILITY-ITEMS.md)

Source-pinned derived idols:

- Clarity Idol — server weather set to clear with provider duration 6000;
- Rainfall Idol — rain with provider duration 6000;
- Tempest Idol — rain + thunder with provider duration 6000;
- Purity Idol — removes enchantments tagged as vanilla curses from the item in the opposite hand and is consumed only when removal succeeds.

The four elemental nodes are registered as ordinary items/reagents; their names do not prove an autonomous elemental-resource runtime.

## Core witchcraft loop

Hexalia owns a preparation-first witchcraft loop rather than an instant spellbook loop:

1. acquire magical herbs/materials;
2. refine ingredients through provider processing such as Mortar & Pestle;
3. prepare Small Cauldron, Nature's Ritual, Celestial Infusion or Censer content;
4. satisfy provider environmental/equipment conditions;
5. receive provider-owned brews, ritual outputs, mutations, fields, items or equipment effects.

Black Arcana integrates around that identity rather than reproducing it as an instant cast system.

## Deduplication consequences

### Witchcraft

Black Arcana Witchcraft must integrate, not replace, Hexalia's cauldron brewing, herbs/material preparation, salves, Nature's Ritual, Celestial Infusion, Mortar & Pestle, Censer, mutations and capability-bearing idols/equipment.

### Blood / Binding

`Brew of Bloodlust` is blood-themed but is not evidence of blood-volume storage, an external blood reservoir, blood-link authority or blood-only casting settlement. It does not occupy the planned Hematic Reservoir / typed blood-binding architecture.

### Souls / spirits

`hexalia:spirit_powder` is a concrete Hexalia reagent produced by its Mortar & Pestle graph. It is not Malum's spirit economy, Eidolon soul state or a Black Arcana soul resource.

### Divine / Celestial

Daybloom and Celestial Infusion create genuine solar/celestial overlap. Divine/Celestial Black Arcana identity must remain materially distinct from this preparation/lunar/crafting path.

### Persistent fields / wards / environmental effects

Aegiflora, Windsong, Grimshade, Nautilite, Lourdes and especially the Censer demonstrate that Hexalia already owns multiple persistent local-effect fields. A Black Arcana field/domain must preserve its own identity, bounded execution and `WorldEffectPolicy` requirements instead of cloning these witchcraft utilities.

### Weather / environment

Hexalia already owns consumable clear/rain/thunder weather idols. A generic duplicate weather-control spell is therefore poor deduplication. Any Black Arcana grand-weather mechanic would still need distinct forbidden identity, hazards, budgets and canonical `WorldEffectPolicy` handling.

### Curse / status cleansing

Purity Idol already owns straightforward removal of vanilla curse-tagged enchantments from an opposite-hand item. Censer Hollow Aura additionally owns a broad local MobEffect purge. Neither behavior owns Black Arcana Corruption, Arcane Strain or Arcane Backlash unless those channels are deliberately represented through an overlapping provider surface, which current architecture does not require.

### Order / Chaos

No audited Hexalia source-pinned surface proves Black Arcana's proposed server-authoritative imposed-law or causal/probability mechanics. The current catalog does not reserve those identities for Hexalia.

## Safe integration posture

- No second Hexalia recipe engine.
- No second registry of brew/salve/Censer effects.
- No re-settlement of a provider ritual, mutation, weather action, Censer pulse or item consumption.
- No Mastery from continuous proximity to a node/plant/ritual/Censer or from redstone/dispenser automation.
- Any progression event requires discrete causal evidence and deduplication; automated provider paths must not invent a player owner.
- Do not create duplicate resources for Hexalia reagents.
- Source pin authorizes factual cataloging, not copying upstream code/assets into Black Arcana.
- Source class visibility alone is not a supported integration/API contract.

## Remaining open audit items

1. establish reproducible byte equality, if ever needed, between the physical 1.3.7 JAR and the release-correlated source; do not infer it from matching version labels;
2. retain explicit runtime QA for brew description/source discrepancies, especially Hollow Silence, Bloodlust, Siphon, Slimewalker and Spikeskin, plus live Gravebloom world mutation;
3. identify supported/stable integration API or event surfaces; do not couple to implementation classes merely because they are visible;
4. perform exact pack runtime QA for brews, rituals, Celestial Infusion, mutations, Mortar & Pestle, salves, Censer and idols before promoting source-derived formulas to installed-runtime facts;
5. run cross-mod interaction QA where provider behavior is deliberately broad, especially Brambleguard bleed-path removal, Censer Hollow Aura, Blighted Bloom and weather/world-changing items.

## Phase 3 gate

Hexalia now has current 1.3.7 release-source-pinned semantic coverage across its ritual/infusion action surface and a bounded 1.3.7 content-delta audit. Provider-specific Black Arcana hooks remain fail-closed until stable integration boundaries and assembled-pack runtime behavior are verified. Catalog completion is not installed-runtime validation.


## Exact SHA-matched packaged recipe audit — 2026-10-14

[Independent physical audit #38612851733](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38612851733) **SUCCESS** using official CurseForge **8875587**, JAR **1,880,110 bytes**, SHA-1 `ca90edf1664cf6d44fe7e5318c71069050499c7e` and SHA-256 `08e6a39c0713fe16087842352af23a458ad39ed635faa4e91aa41cc1691e662b`. **✅ 23/23 `hexalia:natures_ritual` IDs + 6/6 `hexalia:celestial_infusion` IDs present and schema-audited within the actual installed-version JAR; 29 unique IDs, 0 deviations.** Summon Cacofey and Silk Moth both have verified soul requirement and matching entity declaration. Full [binary QA note](../../../../docs/qa/hexalia-137-exact-rituals-note.md). This upgrades the **static packaged recipe boundary** to `COUNTED_EXACT`, not source-build byte parity, recipe reload, Survival/claims or provider-native settlement. Earlier sections of this README describing `COUNTED_SOURCE_PINNED` are historical source-only checkpoints. **+0** additional roots; 29 already in semantic ledger. Stage 06.05 and RPG adapter remain gated.
