# More Relics — drift note (installed 1.8.0-forRelics-0.12.13 vs catalog 1.7.7-forRelics-0.12.8)

Status: `VERSION DRIFT (installed 1.8.0-forRelics-0.12.13 vs catalog 1.7.7-forRelics-0.12.8) / 56/56 CATALOG ABILITY-ROOT STRINGS STRUCTURALLY PRESENT IN 1.8.0 BYTECODE / CATALOG CLOSURE PRESERVED AS DOCUMENTARY FOR 1.7.7 / CURRENT PHYSICAL IDENTITY NOT RE-VERIFIED / NOT RE-CERTIFIED / FAIL-CLOSED`

## Installed physical authority (local modpack, this pass — 2026-12-19)

- Installed JAR: `morerelics-1.8.0-forRelics-0.12.13-1.0-1.21.1.jar`, size `983.056` bytes, physical SHA-1 `59488d85803ac3516f4d21a7f9db7eda62bc3f77`;
- Installed base Relics: `relics-1.21.1-0.12.13.jar`, physical SHA-1 `04a167c548332404bacf9355f197cb84a8107804`, `5.377.570` bytes;
- `jar tf` structural inventory: `501` entries, `108` top-level `.class` files (413 files total in extraction incl. inner classes);
- a byte-literal scan of all 56 unique ability-root strings from the 1.7.7 catalog pin (`mend_moisturize`, `cyberpsychosis`, `suspension`, `seeker`, `convergence`, `never_die`, `pig_king`, `restoration`, `nope`, `persistent`, `ripen`, `all_in`, `bonk`, `elevated_steps`, `leap`, `guts`, `epitaph`, `talk_to_the_wind`, `the_court`, `as_one`, `condemn`, `divine_judgement`, `zenith`, `heavy_hitter`, `moody`, `tranquillity`, `bubble_shield`, `blood_bond`, `head_start`, `peaceland`, `corrosive`, `dynamic_thread`, `impact_shield`, `awakening_potential`, `odd_aura`, `modal_soul`, `pyromania`, `thermal_discharge`, `blindside`, `two_fold`, `futility`, `monotony`, `regrets`, `revenge`, `acquired_immunity`, `fortification`, `inoculation`, `bind`, `soar`, `unravel`, `weaver`, `just_one_more`, `ascend_heaven`, `entropy`, `event_horizon`, `flow_of_calamity`) against the extracted 1.8.0 bytecode found **56/56 present** — the ability root identifiers of the 1.7.7 pin survive structurally in 1.8.0;
- this is observation-only evidence: no formulas, parameters, producer/consumer contracts or counts of 1.8.0 have been re-verified or re-certified;
- structural evidence kept at `scratch/morerelics_180.txt` (jar inventory), `scratch/morerelics_180/` (bytecode extraction) and `scratch/scan_morerelics.py` + scan output (session scratch, not versioned).

## Drift from prior catalog (1.7.7-forRelics-0.12.8)

- Prior catalog pin: `morerelics-1.7.7-forRelics-0.12.8-1.0-1.21.1.jar` (SHA-1 `bc220ed291187c97bd1896f1fdd29b2377879ae1`, exact publisher artifact closure — see below);
- Installed identity is now `1.8.0-forRelics-0.12.13` (and base Relics `0.12.13` vs catalog `0.12.8`) — version/hash drift, so the 1.7.7 closure is **not** re-certified against the installed 1.8.0 artifact (fail-closed protocol, same as providers 102 / 104 / 105 / 106 / 107 / 108 / 112 / 113 / 114 / 116);
- the structural 1.8.0 scan is observation-only: all 56 ability-root identifiers remain present as byte literals, but no new certification is recorded for 1.8.0;
- the existing 1.7.7 closure remains valid **only for the 1.7.7 artifact**; the current physical 1.8.0 identity is **NOT re-verified / NÃO revalidada**.

## Prior 1.7.7 catalog (kept below as historical; current physical identity not re-verified)

# More Relics — 1.7.7-forRelics-0.12.8-1.0

Status: `✅ CATALOGED / EXACT PHYSICAL=PUBLISHER ARTIFACT / 29 RELIC OWNERS / 61 OWNER-SCOPED ABILITY ROOTS / COUNTED_EXACT / +61 STRICT / RUNTIME QA SEPARATE`

## Current physical authority

- JAR: `morerelics-1.7.7-forRelics-0.12.8-1.0-1.21.1.jar`;
- mod id: `morerelics`;
- runtime: `1.7.7-forRelics-0.12.8-1.0`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `bc220ed291187c97bd1896f1fdd29b2377879ae1`;
- current base Relics: `0.12.8`.

Exact NON-MERGE audit #409 materialized CurseForge File `8859015` and hard-verified the same SHA-1. Physical↔publisher artifact identity is therefore **closed**.

## Provider role

More Relics owns the added relic identities, owner-scoped Relics abilities, evolution rules and provider-specific behavior. Relics owns the generic ability/progression framework. Black Arcana must not duplicate Relics/More Relics ability state, XP, evolution, cooldown or effect settlement.

## Exact semantic inventory

The hash-matched current artifact closes:

- **29** provider relic owners;
- **61** exact `AbilityTemplate.builder(...)` calls;
- **61/61** resolved ability roots;
- **61** independent owner→ability localization pairs;
- **56** unique root strings.

Owner-scoped counting is canonical for Relics. Reused strings under distinct relic owners are not collapsed. Consequently More Relics contributes **61**, not 56, semantic magic objects.

See:

- [`EXACT-1.7.7-REL0128-ARTIFACT-AUDIT.md`](EXACT-1.7.7-REL0128-ARTIFACT-AUDIT.md);
- [`ABILITY-INVENTORY-EXACT.md`](ABILITY-INVENTORY-EXACT.md).

## Reachability

The exact artifact exposes direct Relics `LootTemplate` routes for 20/29 ability-bearing relics. The current publisher inventory closes the remaining direct/evolution routes for the same content-locked 1.7.7 compatibility line, including the four documented evolution chains.

Catalog-level acquisition is therefore bounded for all 29 owners. Live loot/evolution behavior remains runtime QA rather than a semantic-inventory blocker.

## Semantic disposition

More Relics' owner-scoped Relics abilities are discrete provider-owned supernatural powers under the same metric already applied to Relics and the Reliquified addons.

**+61 `COUNTED_EXACT` semantic magic objects.**

Relic containers, rank/stat modifiers, UI indicators, loot entries, evolution container stages and downstream effects are not extra identities.

## Fichas individuais de habilidades — 61/61

**✅ 61/61 owner-scoped abilities** possuem [fichas individuais](ABILITY-CARDS-1.7.7-REL0128.md) reconciliadas 1:1 com o [inventário binário exato](ABILITY-INVENTORY-EXACT.md). São **29** owners e **56** strings de root; nomes repetidos entre owners preservam identidades independentes.

**+0 novas identidades**, pois as 61 já constavam da contribuição `COUNTED_EXACT`. As fichas documentam owner, root e proveniência de loot/evolução; comportamento individual, parametros, configuração do pack e testes Survival continuam **⚠️ NÃO VERIFICADOS**.

## Runtime QA remains separate

Still fail-closed:

- effective common/client config;
- loot injection in the final datapack stack;
- equip/unequip, death/respawn, relog/restart persistence;
- evolution state transfer exactly once;
- Twin Fangs reentrancy regression;
- Eject Button/Bionic Eye effective config;
- multiplayer/network prediction;
- Relics 0.12.8 compatibility under the assembled pack.

## Result

**✅ Cataloged — `COUNTED_EXACT`.**

Current strict semantic contribution: **61 owner-scoped More Relics abilities**.