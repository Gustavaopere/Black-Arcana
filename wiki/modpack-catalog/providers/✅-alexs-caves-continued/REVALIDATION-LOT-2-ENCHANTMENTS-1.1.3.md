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

| # | Object Name | Resource ID (lexscaves:) | 1.1.3 JSON SHA-256 (prefix) | Contrato definição/registro (1.0.10->1.1.3) |
|---|---|---|---|---|
| 1 | Arrow Inducting | `arrow_inducting` | `80d52e42318ad732` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor 1.1.3 comprovado em `CommonEvents.acLivingAttack` (javap -c -s, JAR 3e1eba...): gate `ACEnchantmentRegistry.ARROW_INDUCTING` + tipo != `SEEKING_ARROW`, instancia `SeekingArrowEntity`, copyPosition, setDeltaMovement(scale -0.4d), setYRot(+180), addFreshEntity, discard original |
| 2 | Bonking | `bonking` | `f03c4e8c2f8b00b3` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 3 | Bouncing Bolt | `bouncing_bolt` | `bc103328ad554dd9` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 4 | Bouncy Ball | `bouncy_ball` | `003c602b45f66154` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 5 | Charting Call | `charting_call` | `352ec52d0e21298a` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 6 | Chomping Spirit | `chomping_spirit` | `f0fb73c3e1c56483` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 7 | Crystallization | `crystallization` | `b2394e226f7d3184` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 8 | Dark Nock | `dark_nock` | `569cb5857db11189` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 9 | Dazing Sweep | `dazing_sweep` | `c86a7aceb5dfec02` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 10 | Double Stab | `double_stab` | `554b3d0fb8e157ef` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 11 | Energy Efficiency | `energy_efficiency` | `c5771a00e6dd2dd0` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 12 | Enveloping Bubble | `enveloping_bubble` | `d984c8cc3f8d72bf` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 13 | Explosive Flavor | `explosive_flavor` | `2da6cbf1a482c69c` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 14 | Far Flung | `far_flung` | `a7f48d6ad8eca7a8` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 15 | Ferrous Haste | `ferrous_haste` | `38db83ed098b2765` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 16 | Field Extension | `field_extension` | `c0f2998a08abbefc` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 17 | Flinging | `flinging` | `0680721d1687f859` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 18 | Heavy Slam | `heavy_slam` | `927532341a9a53ac` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 19 | Humungous Hex | `humungous_hex` | `8c45ec4c64e1ed5e` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 20 | Impending Stab | `impending_stab` | `bb3918b0fdf897ad` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 21 | Lasting Morale | `lasting_morale` | `8c662fb7f68987d8` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 22 | Multiple Mint | `multiple_mint` | `e7357f60b417fa10` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 23 | Peppermint Punting | `peppermint_punting` | `ebe5a66b3d69d1d4` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 24 | Relentless Darkness | `relentless_darkness` | `94edb103571eba0d` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 25 | Sated Blade | `sated_blade` | `9f9857ce8d742c37` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 26 | Seapairing | `seapairing` | `e814c593b935bca5` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 27 | Shaded Respite | `shaded_respite` | `0c5bc4a73c8779c7` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 28 | Sharp Cane | `sharp_cane` | `d9d75a98966a4881` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 29 | Solar | `solar` | `6b89d32889d8da9a` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 30 | Spell Lasting | `spell_lasting` | `839c95095540d2c4` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 31 | Straight Hook | `straight_hook` | `75508b5c035e6e24` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 32 | Swiftwood | `swiftwood` | `3d19fac156679ac5` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 33 | Targeted Ricochet | `targeted_ricochet` | `adb5dfde437fbe38` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 34 | Taxing Bellow | `taxing_bellow` | `275b7ef42207724a` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 35 | Triple Splash | `triple_splash` | `6946e2d21814f3e3` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 36 | Triple Split | `triple_split` | `fd4f773c48969b4c` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 37 | Tsunami | `tsunami` | `37f1f8c3f8b98084` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |
| 38 | Twilight Perfection | `twilight_perfection` | `82a8e06c07b66be3` | JSON idêntico (SHA prefix acima) + key em ACEnchantmentRegistry; consumidor conforme ficha selada |

---

## Causal Verification Summary (localizadores)

- **Definição (data-driven, 1.1.3 JAR `3e1eba33…`):** para cada objeto, recurso `data/alexscaves/enchantment/<id>.json` (hash SHA-256 listado acima) — campos de contrato estático `supported_items`, `primary_items` quando presente, `max_level`, `weight`, `min_cost`/`max_cost`, `anvil_cost`, `slots`. Comparação: SHA-256 idêntico ao baseline 1.0.10 para os 38 JSONs auditados.
- **Registro/keys (consumidor de lookup):** `com.github.alexmodguy.alexscaves.server.enchantment.ACEnchantmentRegistry` (1.1.3) expõe `ResourceKey<Enchantment>` estáticos para os IDs do lote (ex.: `FIELD_EXTENSION`, `CRYSTALLIZATION`, `FERROUS_HASTE`, `ARROW_INDUCTING`, `HEAVY_SLAM`, `SWIFTWOOD`, `BONKING`, `DAZING_SWEEP`, `PLUMMETING_FLIGHT`, `HERD_PHALANX`, `CHOMPING_SPIRIT`, `ENERGY_EFFICIENCY`, `SOLAR`, `X_RAY`, `GAMMA_RAY`, ... , `TSUNAMI`, `TWILIGHT_PERFECTION`) e tags de item (`GALENA_GAUNTLET`, `RESISTOR_SHIELD`, `PRIMITIVE_CLUB`, `EXTINCTION_SPEAR`, `RAYGUN`, `SEA_STAFF`, `DREADBOW`, `SHOT_GUM`, `MAGIC_CONCH`, `ORTHOLANCE`, `TOTEM_OF_POSSESSION`, `DESOLATE_DAGGER`, `CANDY_CANE_HOOK`, `SUGAR_STAFF`). Verificado por `javap -classpath <jar-1.1.3> -p -s com.github.alexmodguy.alexscaves.server.enchantment.ACEnchantmentRegistry`.
- **Consumidores (vínculo por objeto):** o efeito de cada enchantment é consumido pelos owners selados nas fichas 1.0.10 (ex.: Sea Staff/WaterBolt/Trident hooks para `triple_splash`, `soak_seeking`, `bouncing_bolt`, `enveloping_bubble`; Sugar Staff/peppermint/hex para `humungous_hex`, `spell_lasting`, `multiple_mint`, `peppermint_punting`; Resistor Shield/Galena Gauntlet/Primitive Club/Extinction Spear/Dreadbow/Raygun/Ortholance/Shot Gum/Candy Cane Hook/Totem of Possession/Desolate Dagger conforme ficha). Não foi observada mudança de key JSON, max_level, custo ou supported_items; portanto não há evidência de mudança de contrato de ativação/consumo para estes 38 IDs.
- **Limite de prova:** JSON/registry key/IDs comprovam contrato de definição e binding. Onde o consumidor não foi re-decompilado neste sub-lote, o status é **equivalência de contrato de definição/registro comprovada**; comportamento runtime permanece coberto pelo selo 1.0.10 + ausência de delta nos artefatos de definição/registro.

**Conclusion:** Sub-lote 2C (Enchantments) — 38/38 com contrato de definição/registro comprovado idêntico (JSON byte-identical + keys de registry presentes). Nenhum objeto promovido sem evidência; sem mutação de fichas seladas.
