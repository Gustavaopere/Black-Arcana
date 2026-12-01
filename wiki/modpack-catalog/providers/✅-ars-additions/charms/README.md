# Ars Additions 21.3.0 — Charms

Status: `12/12 CONTRATO TÉCNICO ESTÁTICO SHA-EXATO CONCLUÍDO / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

Artefato exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`. Fonte histórica de referência: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`; os valores abaixo vêm do bytecode e dos JSONs do JAR, não dessa fonte. Contratos completos, offsets e comandos reproduzíveis: [dossiê SHA-exato](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md).

`CharmRegistry.CharmType` defines exactly 12 charms. Each item is created with its full configured charge count in `CHARM_DATA`.

## Lookup / activation contract

For a `Player`, provider `PlayerInvUtil` searches in this order:

1. main hand;
2. off-hand;
3. Curios inventory;
4. the player's normal inventory.

Therefore a charm does not need to be treated as a Curios-only equipped effect. Bridges must not apply a second effect merely because the same provider item is found in another inventory surface.

## Acquisition

Every charm is generated as an Ars Enchanting Apparatus recipe with `minecraft:glass_bottle` as reagent and the charm-specific pedestal ingredients listed on its page. All 12 serialized recipes explicitly set `sourceCost: 0` and `keepNbtOfReagent: false`; no creation Source cost is invented.

## Recharging

`CharmChargingProvider` generates one Imbuement Chamber recharge recipe per charm. It accepts that same partially discharged charm, rejects a charm with zero damage/full charges, and restores all charges.

Recharge Source cost is:

`stack.getDamageValue() × costPerCharge`

The serialized codec key is `costPerDamage` with default `10`; it is the same internal field as `costPerCharge` (the two names must not be treated as different quantities). `ender_mask_charm` and `night_vision_charm` omit the key and therefore use the default `10`, matching their enum values. The 12 apparatus recipes explicitly serialize `sourceCost: 0`.

The table below lists the charge capacity and full-recharge cost from the exact enum bytecode. These are static defaults, not a measured player balance.

| Registry item | Display name | Charges | Source / missing charge | Full recharge from empty |
|---|---|---:|---:|---:|
| `ars_additions:fire_resistance_charm` | Emberward | 1000 | 5 | 5000 |
| `ars_additions:undying_charm` | Second Wind | 1 | 2000 | 2000 |
| `ars_additions:dispel_protection_charm` | Unyielding Magic | 3 | 1000 | 3000 |
| `ars_additions:fall_prevention_charm` | Featherlight | 20 | 20 | 400 |
| `ars_additions:water_breathing_charm` | Ocean's Breath | 1000 | 5 | 5000 |
| `ars_additions:ender_mask_charm` | Ender Serenity | 100 | 10 | 1000 |
| `ars_additions:void_protection_charm` | Void's Salvation | 1 | 2000 | 2000 |
| `ars_additions:sonic_boom_protection_charm` | Resonant Shield | 3 | 1000 | 3000 |
| `ars_additions:wither_protection_charm` | Decay's End | 10 | 100 | 1000 |
| `ars_additions:golden_charm` | Gilded Friendship | 1000 | 5 | 5000 |
| `ars_additions:night_vision_charm` | Darkvision | 20 | 10 | 200 |
| `ars_additions:powdered_snow_walk_charm` | Snowstride | 1000 | 5 | 5000 |

## Authority / deduplication

Charge state, event interception, effect cancellation, teleport fallback and recharge Source cost are Ars Additions/Ars-owned. Black Arcana must not maintain a mirror charge ledger, replay prevented damage/effects or charge a second resource for provider charm activation.
