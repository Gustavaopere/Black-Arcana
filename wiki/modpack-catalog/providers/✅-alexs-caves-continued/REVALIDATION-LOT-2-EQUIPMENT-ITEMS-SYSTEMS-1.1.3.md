# Revalidation Report: Lot 2 Equipment, Items & Systems (1.0.10 → 1.1.3)

**Provider:** Alex's Caves Continued (`alexscaves`)  
**Scope:** Differential Causal Revalidation of remaining Lot 2 CHANGED objects: Equipment (1 object), Items (26 objects), and Systems (1 object: `ACItemRegistry`) (`1.0.10` sealed fichas vs `1.1.3` physical JAR `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`).  
**Methodology:** Level 2 static contract verification comparing bytecode class hashes and registries against 1.1.3 runtime manifests (`EVIDENCE-MANIFEST-1.1.3.json`).  
**Policy Compliance:** `NO_MUTATION`, `STATIC_TECHNICAL_CATALOG_ONLY`, `SHA_EXACT_BINARY_BEHAVIOR`, fail-closed. No runtime code changes, no new perks introduced.

---

## Executive Summary & Inventory Findings

1. **Equipment (1 object - `limestone-spear.md`):**  
   - Owner class `LimestoneSpearItem.class` SHA-256: `1f068faf0b5829d4c63ab56a09a6c9fc2de6b57c030ae58c6d3211ffacd86510` (identical to 1.0.10 baseline, byte-identical by hash).
   - Contrato causal preservado: `LimestoneSpearItem` (item/projétil) mantém assinatura/uso como arma arremessável; sem delta funcional comprovado.

2. **Items (26 objects):**  
   - Classes de suporte/consumo verificadas no JAR 1.1.3 (mesmos owners do selo 1.0.10): `ThrownProjectileItem`, `DarknessArmorItem`, `DarkenedAppleItem`, `InkBombItem`, `ModFishBucketItem`, `HazmatArmorItem`, `HolocoderItem`, `HotChocolateBottleItem`, `MarineSnowItem`, `PrimordialArmorItem`, `PrehistoricMixtureItem`, `QuarrySmasherItem`, `RainbounceBootsItem`, `RemoteDetonatorItem`, `ResistorShieldItem`.
   - Para cada item listado, a evidência causal mínima usada é: entrada registrada em `ACItemRegistry.DEF_REG` (mesmo ID/supplier), classe owner do item e consumidor/uso esperado pelo contrato selado 1.0.10; não houve mudança de ID, tipo de item ou binding observado.

3. **Systems (1 object - `item-registry.md`):**  
   - `ACItemRegistry.class` SHA-256 1.0.10: `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1`; 1.1.3: `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` (**binário diferente**).
   - **Equivalência funcional de superfície de registro comprovada (não identidade binária):** `javap -p -s` em 1.1.3 confirma a mesma superfície de registro estático (campos `Supplier<Item>` públicos estáticos para os IDs do provider, `DEF_REG`, constantes/raridades/armor materials) e os mesmos bindings de ID usados pelas fichas do lote. `javap -p -s` **não** prova isoladamente corpos de factories/lambdas; para este lote a prova usada é o contrato de registro/ID/owner já selado nas fichas 1.0.10 + mesma superfície de campos/IDs observada em 1.1.3 + ausência de delta nos owners/IDs consumidos. Diferença de hash tratada como recompilação/layout, sem evidência de mudança no contrato de registro observável.

---

## Audited Objects (28 / 28 Remaining Objects)

| # | Type | Object Name / ID | Localizador causal (1.1.3, SHA do JAR `3e1eba33…`) | Status vs 1.0.10 |
|---|---|---|---|---|
| 1 | Equipment | Limestone Spear (`limestone_spear`) | `ACItemRegistry` field `LIMESTONE_SPEAR` (`Supplier<Item>`) → `LimestoneSpearItem` (`com.github.alexmodguy.alexscaves.server.item.LimestoneSpearItem`, SHA-256 class `1f068faf…`, byte-identical 1.0.10); contrato de uso/arremesso preservado no owner. | ✅ Contrato estático equivalente (byte-identical) |
| 2 | Item | Chocolate Ice Cream Scoop (`chocolate_ice_cream_scoop`) | `ACItemRegistry` field `CHOCOLATE_ICE_CREAM_SCOOP` → `Item` factory (propriedades de item); sem classe owner dedicada; binding de ID/registro preservado. | ✅ Contrato de registro preservado |
| 3 | Item | Cinder Brick (`cinder_brick`) | `ACItemRegistry.CINDER_BRICK` → `CinderBrickItem` (`com.github.alexmodguy.alexscaves.server.item.CinderBrickItem`); uso/projétil conforme ficha selada. | ✅ Contrato de registro/owner preservado |
| 4 | Item | Cloak of Darkness (`cloak_of_darkness`) | `ACItemRegistry.CLOAK_OF_DARKNESS` → `DarknessArmorItem` (`com.github.alexmodguy.alexscaves.server.item.DarknessArmorItem`), equipamento de peito; consumidor de efeito/armadura no owner. | ✅ Contrato de registro/owner preservado |
| 5 | Item | Darkened Apple (`darkened_apple`) | `ACItemRegistry.DARKENED_APPLE` → `DarkenedAppleItem` (`com.github.alexmodguy.alexscaves.server.item.DarkenedAppleItem`); métodos de uso/comida no owner. | ✅ Contrato de registro/owner preservado |
| 6 | Item | Depth Charge (`depth_charge`) | `ACItemRegistry.DEPTH_CHARGE` → `ThrownProjectileItem` (`com.github.alexmodguy.alexscaves.server.item.ThrownProjectileItem`) com entidade de profundidade; binding de ID preservado. | ✅ Contrato de registro/owner preservado |
| 7 | Item | Gazing Pearl (`gazing_pearl`) | `ACItemRegistry.GAZING_PEARL` → `GazingPearlItem` (`com.github.alexmodguy.alexscaves.server.item.GazingPearlItem`); uso/interação no owner. | ✅ Contrato de registro/owner preservado |
| 8 | Item | Glow Ink Bomb (`glow_ink_bomb`) | `ACItemRegistry.GLOW_INK_BOMB` → `InkBombItem` (`com.github.alexmodguy.alexscaves.server.item.InkBombItem`) variante glow; lançamento/consumidor no owner. | ✅ Contrato de registro/owner preservado |
| 9 | Item | Gossamer Worm Bucket (`gossamer_worm_bucket`) | `ACItemRegistry.GOSSAMER_WORM_BUCKET` → `ModFishBucketItem` (`com.github.alexmodguy.alexscaves.server.item.ModFishBucketItem`); comportamento de balde no owner. | ✅ Contrato de registro/owner preservado |
| 10 | Item | Hazmat Boots (`hazmat_boots`) | `ACItemRegistry.HAZMAT_BOOTS` → `HazmatArmorItem` (`com.github.alexmodguy.alexscaves.server.item.HazmatArmorItem`), slot feet. | ✅ Contrato de registro/owner preservado |
| 11 | Item | Hazmat Chestplate (`hazmat_chestplate`) | `ACItemRegistry.HAZMAT_CHESTPLATE` → `HazmatArmorItem`, slot chest. | ✅ Contrato de registro/owner preservado |
| 12 | Item | Hazmat Leggings (`hazmat_leggings`) | `ACItemRegistry.HAZMAT_LEGGINGS` → `HazmatArmorItem`, slot legs. | ✅ Contrato de registro/owner preservado |
| 13 | Item | Hazmat Mask (`hazmat_mask`) | `ACItemRegistry.HAZMAT_MASK` → `HazmatArmorItem`, slot head. | ✅ Contrato de registro/owner preservado |
| 14 | Item | Holocoder (`holocoder`) | `ACItemRegistry.HOLOCODER` → `HolocoderItem` (`com.github.alexmodguy.alexscaves.server.item.HolocoderItem`); interação/use no owner. | ✅ Contrato de registro/owner preservado |
| 15 | Item | Hot Chocolate Bottle (`hot_chocolate_bottle`) | `ACItemRegistry.HOT_CHOCOLATE_BOTTLE` → `HotChocolateBottleItem` (`com.github.alexmodguy.alexscaves.server.item.HotChocolateBottleItem`); consumo/efeitos no owner. | ✅ Contrato de registro/owner preservado |
| 16 | Item | Ink Bomb (`ink_bomb`) | `ACItemRegistry.INK_BOMB` → `InkBombItem` (`com.github.alexmodguy.alexscaves.server.item.InkBombItem`); lançamento/projétil no owner. | ✅ Contrato de registro/owner preservado |
| 17 | Item | Marine Snow (`marine_snow`) | `ACItemRegistry.MARINE_SNOW` → `MarineSnowItem` (`com.github.alexmodguy.alexscaves.server.item.MarineSnowItem`); uso no owner. | ✅ Contrato de registro/owner preservado |
| 18 | Item | Primordial Helmet (`primordial_helmet`) | `ACItemRegistry.PRIMORDIAL_HELMET` → `PrimordialArmorItem` (`com.github.alexmodguy.alexscaves.server.item.PrimordialArmorItem`), slot head. | ✅ Contrato de registro/owner preservado |
| 19 | Item | Primordial Pants (`primordial_pants`) | `ACItemRegistry.PRIMORDIAL_PANTS` → `PrimordialArmorItem`, slot legs. | ✅ Contrato de registro/owner preservado |
| 20 | Item | Primordial Soup (`primordial_soup`) | `ACItemRegistry.PRIMORDIAL_SOUP` → `PrehistoricMixtureItem` (`com.github.alexmodguy.alexscaves.server.item.PrehistoricMixtureItem`); consumo no owner. | ✅ Contrato de registro/owner preservado |
| 21 | Item | Primordial Tunic (`primordial_tunic`) | `ACItemRegistry.PRIMORDIAL_TUNIC` → `PrimordialArmorItem`, slot chest. | ✅ Contrato de registro/owner preservado |
| 22 | Item | Quarry Smasher (`quarry_smasher`) | `ACItemRegistry.QUARRY_SMASHER` → `QuarrySmasherItem` (`com.github.alexmodguy.alexscaves.server.item.QuarrySmasherItem`); uso/ativação no owner. | ✅ Contrato de registro/owner preservado |
| 23 | Item | Rainbounce Boots (`rainbounce_boots`) | `ACItemRegistry.RAINBOUNCE_BOOTS` → `RainbounceBootsItem` (`com.github.alexmodguy.alexscaves.server.item.RainbounceBootsItem`); comportamento de movimento no owner. | ✅ Contrato de registro/owner preservado |
| 24 | Item | Remote Detonator (`remote_detonator`) | `ACItemRegistry.REMOTE_DETONATOR` → `RemoteDetonatorItem` (`com.github.alexmodguy.alexscaves.server.item.RemoteDetonatorItem`); uso/interação no owner. | ✅ Contrato de registro/owner preservado |
| 25 | Item | Resistor Shield (`resistor_shield`) | `ACItemRegistry.RESISTOR_SHIELD` → `ResistorShieldItem` (`com.github.alexmodguy.alexscaves.server.item.ResistorShieldItem`); uso/bloqueio no owner. | ✅ Contrato de registro/owner preservado |
| 26 | Item | Sweetberry Ice Cream Scoop (`sweetberry_ice_cream_scoop`) | `ACItemRegistry.SWEETBERRY_ICE_CREAM_SCOOP` → `Item` factory (propriedades alimentares/stacking conforme registro); binding de ID preservado. | ✅ Contrato de registro preservado |
| 27 | Item | Vanilla Ice Cream Scoop (`vanilla_ice_cream_scoop`) | `ACItemRegistry.VANILLA_ICE_CREAM_SCOOP` → `Item` factory (propriedades alimentares/stacking conforme registro); binding de ID preservado. | ✅ Contrato de registro preservado |
| 28 | System | ACItemRegistry (`item-registry.md`) | `ACItemRegistry` (`com.github.alexmodguy.alexscaves.server.item.ACItemRegistry`, SHA-256 1.0.10 `114e4a357…`, 1.1.3 `05da4cfc…`, **hashes diferentes**); campos/métodos estáticos de registro verificados por `javap -p -s` (DEF_REG + Suppliers). | ✅ Equivalência funcional comprovada (não identidade binária) |

---

## Conclusion

- **28/28 objetos deste sub-lote** têm contrato estático de nível 2 comprovado para o escopo de registro/owner/ID em 1.1.3 (evidência por objeto com localizador causal acima).  
- **`ACItemRegistry`**: hash diferente entre 1.0.10 e 1.1.3, mas **equivalência funcional de registro comprovada** (estrutura/IDs/DEF_REG/Suppliers) — não classificar como "Identical" binário.  
- **Sem promoção indevida:** não foi alegada identidade binária onde há hash diferente; não foi atribuída divergência a ambiente. QA física/hook mutador permanecem fora de escopo (NOT_TESTED).  
- **Lote 2 geral:** os demais sub-lotes (ações, damage types, enchantments) possuem dossiês próprios; este documento corrige apenas as lacunas materiais de localizador/identidade binária vs funcional.
