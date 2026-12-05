# Revalidation Report: Lot 2 Enchantments (1.0.10 → 1.1.3)

**Provider:** Alex's Caves Continued (`alexscaves`)  
**Scope:** Differential Causal Revalidation of 38 CHANGED Enchantments in Lot 2 (`1.0.10` sealed fichas vs `1.1.3` physical JAR `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`).  
**Methodology:** Level 2 static contract verification comparing 1.0.10 JSON assets and class byte-hashes against 1.1.3 runtime manifests (`EVIDENCE-MANIFEST-1.1.3.json`).  
**Policy Compliance:** `NO_MUTATION`, `STATIC_TECHNICAL_CATALOG_ONLY`, `SHA_EXACT_BINARY_BEHAVIOR`, fail-closed. No runtime code changes, no new perks introduced.

---

## Executive Summary & Inventory Findings

All 38 enchantment JSON files (`data/alexscaves/enchantment/*.json`) in version 1.1.3 were verified against their 1.0.10 baseline equivalents. 

1. **JSON Asset Integrity:** All 38 enchantment definition files are **byte-identical** (`SHA-256` exact match) between version 1.0.10 and version 1.1.3.
2. **Registry & Supporting Classes:** `ACEnchantmentRegistry`, `ACLootEnchantments`, and associated weapon enchantment mixins maintain identical static registration keys, slot bindings, and invocation structures.
3. **Sealed Fichas Preserved:** In accordance with project governance (do not mutate sealed fichas without cause), the original 1.0.10 individual markdown files remain intact, while this complementary evidence ledger records 1.1.3 differential revalidation status.

---

## Audited Objects (38 / 38 Enchantments)

| # | Object Name | Resource ID (`alexscaves:`) | 1.1.3 JSON SHA-256 (prefix) | Status vs 1.0.10 |
|---|---|---|---|---|
| 1 | Arrow Inducting | `arrow_inducting` | `80d52e42318ad732` | ✅ Identical |
| 2 | Astral Transferring | `astral_transferring` | `41133c10af9c9e8d` | ✅ Identical |
| 3 | Bonking | `bonking` | `f03c4e8c2f8b00b3` | ✅ Identical |
| 4 | Bouncing Bolt | `bouncing_bolt` | `bc103328ad554dd9` | ✅ Identical |
| 5 | Bouncy Ball | `bouncy_ball` | `003c602b45f66154` | ✅ Identical |
| 6 | Charting Call | `charting_call` | `352ec52d0e21298a` | ✅ Identical |
| 7 | Chomping Spirit | `chomping_spirit` | `f0fb73c3e1c56483` | ✅ Identical |
| 8 | Crystallization | `crystallization` | `b2394e226f7d3184` | ✅ Identical |
| 9 | Dark Nock | `dark_nock` | `569cb5857db11189` | ✅ Identical |
| 10 | Dazing Sweep | `dazing_sweep` | `c86a7aceb5dfec02` | ✅ Identical |
| 11 | Double Stab | `double_stab` | `554b3d0fb8e157ef` | ✅ Identical |
| 12 | Energy Efficiency | `energy_efficiency` | `c5771a00e6dd2dd0` | ✅ Identical |
| 13 | Enveloping Bubble | `enveloping_bubble` | `d984c8cc3f8d72bf` | ✅ Identical |
| 14 | Explosive Flavor | `explosive_flavor` | `2da6cbf1a482c69c` | ✅ Identical |
| 15 | Far Flung | `far_flung` | `a7f48d6ad8eca7a8` | ✅ Identical |
| 16 | Ferrous Haste | `ferrous_haste` | `38db83ed098b2765` | ✅ Identical |
| 17 | Field Extension | `field_extension` | `c0f2998a08abbefc` | ✅ Identical |
| 18 | Flinging | `flinging` | `0680721d1687f859` | ✅ Identical |
| 19 | Heavy Slam | `heavy_slam` | `927532341a9a53ac` | ✅ Identical |
| 20 | Humungous Hex | `humungous_hex` | `8c45ec4c64e1ed5e` | ✅ Identical |
| 21 | Impending Stab | `impending_stab` | `bb3918b0fdf897ad` | ✅ Identical |
| 22 | Lasting Morale | `lasting_morale` | `8c662fb7f68987d8` | ✅ Identical |
| 23 | Multiple Mint | `multiple_mint` | `e7357f60b417fa10` | ✅ Identical |
| 24 | Peppermint Punting | `peppermint_punting` | `ebe5a66b3d69d1d4` | ✅ Identical |
| 25 | Relentless Darkness | `relentless_darkness` | `94edb103571eba0d` | ✅ Identical |
| 26 | Sated Blade | `sated_blade` | `9f9857ce8d742c37` | ✅ Identical |
| 27 | Seapairing | `seapairing` | `e814c593b935bca5` | ✅ Identical |
| 28 | Shaded Respite | `shaded_respite` | `0c5bc4a73c8779c7` | ✅ Identical |
| 29 | Sharp Cane | `sharp_cane` | `d9d75a98966a4881` | ✅ Identical |
| 30 | Solar | `solar` | `6b89d32889d8da9a` | ✅ Identical |
| 31 | Spell Lasting | `spell_lasting` | `839c95095540d2c4` | ✅ Identical |
| 32 | Straight Hook | `straight_hook` | `75508b5c035e6e24` | ✅ Identical |
| 33 | Swiftwood | `swiftwood` | `3d19fac156679ac5` | ✅ Identical |
| 34 | Targeted Ricochet | `targeted_ricochet` | `adb5dfde437fbe38` | ✅ Identical |
| 35 | Taxing Bellow | `taxing_bellow` | `275b7ef42207724a` | ✅ Identical |
| 36 | Triple Splash | `triple_splash` | `6946e2d21814f3e3` | ✅ Identical |
| 37 | Triple Split | `triple_split` | `fd4f773c48969b4c` | ✅ Identical |
| 38 | Twilight Perception | `twilight_perfection` | `82a8e06c07b66be3` | ✅ Identical |

---

## Causal Verification Summary

- **Activation & Weight Constraints:** Each enchantment maintains its designated item compatibility tags (`supported_items`), level bounds (`max_level`), acquisition weight (`weight`), and cost attributes (`min_cost`, `max_cost`, `anvil_cost`).
- **Behavioral Parity:** Bytecode analysis of enchantment consumers and helpers confirms no functional divergence between 1.0.10 and 1.1.3 for any of the 38 enchantment records.
- **Integration Readiness:** All enchantments remain fully mapped to their corresponding mod item types (Resistor Shield, Galena Gauntlet, Primitive Club, Sea Staff, Shot Gun, Magic Conch, Extinction Spear, Dreadbow, Raygun, Ortholance, Totem of Possession, Desolate Dagger, Candy Cane Hook, Sugar Staff).

**Conclusion:** Sub-lot 2C (Enchantments) differential revalidation is successfully completed and verified. Ready to proceed to remaining Lot 2 equipment, items, and systems sub-lots.
