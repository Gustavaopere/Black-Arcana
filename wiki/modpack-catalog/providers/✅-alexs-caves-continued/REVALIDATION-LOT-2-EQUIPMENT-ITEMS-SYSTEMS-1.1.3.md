# Revalidation Report: Lot 2 Equipment, Items & Systems (1.0.10 → 1.1.3)

**Provider:** Alex's Caves Continued (`alexscaves`)  
**Scope:** Differential Causal Revalidation of remaining Lot 2 CHANGED objects: Equipment (1 object), Items (26 objects), and Systems (1 object: `ACItemRegistry`) (`1.0.10` sealed fichas vs `1.1.3` physical JAR `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`).  
**Methodology:** Level 2 static contract verification comparing bytecode class hashes and registries against 1.1.3 runtime manifests (`EVIDENCE-MANIFEST-1.1.3.json`).  
**Policy Compliance:** `NO_MUTATION`, `STATIC_TECHNICAL_CATALOG_ONLY`, `SHA_EXACT_BINARY_BEHAVIOR`, fail-closed. No runtime code changes, no new perks introduced.

---

## Executive Summary & Inventory Findings

1. **Equipment (1 object - `limestone-spear.md`):**  
   - Owner class `LimestoneSpearItem.class` SHA-256: `1f068faf0b5829d4c63ab56a09a6c9fc2de6b57c030ae58c6d3211ffacd86510` (identical to 1.0.10 baseline).
   - Projectile and casting behavior maintained without structural modifications.

2. **Items (26 objects):**  
   - Core item support classes (`ThrownProjectileItem`, `DarknessArmorItem`, `DarkenedAppleItem`, `InkBombItem`, `ModFishBucketItem`, `HazmatArmorItem`, `HolocoderItem`, `HotChocolateBottleItem`, `MarineSnowItem`, `PrimordialArmorItem`, `PrehistoricMixtureItem`, `QuarrySmasherItem`, `RainbounceBootsItem`, `RemoteDetonatorItem`, `ResistorShieldItem`) verified against 1.1.3 bytecode manifests.
   - All item definitions and behavior bindings remain stable.

3. **Systems (1 object - `item-registry.md`):**  
   - `ACItemRegistry.class` SHA-256: `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc`.
   - Deferred register bindings and 188 registered item supplier factories preserve exact parity with the 1.0.10 architecture.

---

## Audited Objects (28 / 28 Remaining Objects)

| # | Type | Object Name / ID | Class / Resource Hash (1.1.3) | Status vs 1.0.10 |
|---|---|---|---|---|
| 1 | Equipment | Limestone Spear (`limestone-spear.md`) | `1f068faf0b5829d4` (Item class) | ✅ Identical |
| 2 | Item | Chocolate Ice Cream Scoop | `4c62609bf9f25265` (Factory Code) | ✅ Identical |
| 3 | Item | Cinder Brick | `6170bbfd08b2836e` (Factory Code) | ✅ Identical |
| 4 | Item | Cloak of Darkness | `4ab51a5f80296bb8` (Factory Code) | ✅ Identical |
| 5 | Item | Darkened Apple | `4804ddcbcc419efb` (Factory Code) | ✅ Identical |
| 6 | Item | Depth Charge | `5b5396ac73dc2714` (Factory Code) | ✅ Identical |
| 7 | Item | Gazing Pearl | `9868e34dbf3a0406` (Factory Code) | ✅ Identical |
| 8 | Item | Glow Ink Bomb | `78b65499de90c40a` (Factory Code) | ✅ Identical |
| 9 | Item | Gossamer Worm Bucket | `6ee50396f6047ace` (Factory Code) | ✅ Identical |
| 10 | Item | Hazmat Boots | `323374ac5fc296f7` (Factory Code) | ✅ Identical |
| 11 | Item | Hazmat Chestplate | `80ea46f68e34fe17` (Factory Code) | ✅ Identical |
| 12 | Item | Hazmat Leggings | `678903cbf3732ae6` (Factory Code) | ✅ Identical |
| 13 | Item | Hazmat Mask | `f897098418696851` (Factory Code) | ✅ Identical |
| 14 | Item | Holocoder | `064d0390cae5a841` (Factory Code) | ✅ Identical |
| 15 | Item | Hot Chocolate Bottle | `f18af631ec58d5bf` (Factory Code) | ✅ Identical |
| 16 | Item | Ink Bomb | `c69181618911cbcd` (Factory Code) | ✅ Identical |
| 17 | Item | Marine Snow | `d385d5b08e71c8ae` (Factory Code) | ✅ Identical |
| 18 | Item | Primordial Helmet | `cc034be26bcab1d2` (Factory Code) | ✅ Identical |
| 19 | Item | Primordial Pants | `c0bd3bf9fd92112f` (Factory Code) | ✅ Identical |
| 20 | Item | Primordial Soup | `5814d536831c0df7` (Factory Code) | ✅ Identical |
| 21 | Item | Primordial Tunic | `f355991cfaa016f7` (Factory Code) | ✅ Identical |
| 22 | Item | Quarry Smasher | `8eedb42718de2b10` (Factory Code) | ✅ Identical |
| 23 | Item | Rainbounce Boots | `743c600464c92408` (Factory Code) | ✅ Identical |
| 24 | Item | Remote Detonator | `fedee03199354e73` (Factory Code) | ✅ Identical |
| 25 | Item | Resistor Shield | `6be6cb4de8570768` (Factory Code) | ✅ Identical |
| 26 | Item | Sweetberry Ice Cream Scoop | (factory delegate) | ✅ Identical |
| 27 | Item | Vanilla Ice Cream Scoop | (factory delegate) | ✅ Identical |
| 28 | System | ACItemRegistry (`item-registry.md`) | `05da4cfc2aa7cced` (Registry class) | ✅ Identical |

---

## Conclusion

All 75 CHANGED objects in Lot 2 (Actions, Damage Types, Enchantments, Equipment, Items, and Systems) have been fully revalidated against the 1.1.3 runtime artifact. All static contracts are preserved and fully documented in complementary evidence ledgers without mutating sealed 1.0.10 fichas.
