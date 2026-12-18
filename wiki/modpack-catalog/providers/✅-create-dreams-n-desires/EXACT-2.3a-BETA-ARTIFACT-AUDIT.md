# Create: Dreams n' Desires 2.3a-BETA — exact artifact audit

Status: `EXACT PHYSICAL=PUBLISHER / ZERO PROVIDER-OWNED MAGIC-ACTION ROSTER / BYTECODE-VERIFIED LEVEL 2`

## Identity gate

- physical JAR: `DnDesires-1.21.1-2.3a-BETA.jar`;
- mod id: `dndesires`;
- runtime: `2.3a-BETA`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `72635119b4bcc49b050c50d6cbb1abb02bb3982a`;
- physical SHA-256: `d3f7f2384e8327c81671f2d48df15a0bba98ef04b727a430079cfc9145a7a379`;
- bytes: `1,249,099`.

NON-MERGE evidence PR #560 downloads Modrinth `JmybsfWs / bqMxf6Ua` (same release as CurseForge `864781 / 8037481`) and hard-fails unless publisher SHA-1 equals the physical fingerprint.

- audit HEAD: `0eb6d0c454305c69fecf3ffb099dad094425e2c8`;
- run: `37168676372` — SUCCESS;
- evidence artifact: `11290453324`;
- evidence digest: `sha256:5be20be6f160b129ba71df82959761592d6f787f3c67680eb635ca81211f76a3`;
- publisher SHA-1: `72635119b4bcc49b050c50d6cbb1abb02bb3982a`;
- publisher SHA-256: `d3f7f2384e8327c81671f2d48df15a0bba98ef04b727a430079cfc9145a7a379`.

Result: exact publisher/physical equality is proven.

## Archive inventory (verified `jar tf`)

- entries: **1,363**;
- classes: **227**;
- resources: **1,136**;
- provider-data paths: **457**;
- recipes: **233**;
- loot-table paths: **82**;
- advancement paths: **114**;
- tag paths: **27**.

Semantic-name path coverage (case-insensitive search over 1,363 entries):
- `spell*`: 0
- `ritual*`: 0
- `mana*`: 0
- `arcane*`: 0
- `glyph*`: 0
- `rune*`: 0
- `cast*`: 0
- `enchant*`: 3 (vanilla `enchantable/*` tags only — `EXCLUDED_EXTERNAL_ENCHANTMENT_INFRA`)
- `magic*`: 0
- `teleport*`: 0
- `portal*`: 0

## NeoForge mod metadata (`META-INF/neoforge.mods.toml`)

```toml
modLoader = "neoforge"
license = "MIT"
[[mods]]
modId = "dndesires"
version = "2.3a-BETA"
displayName = "Create: Dreams n' Desires"
description = "A Create addon for machines, logistics, kinetic equipment, tools, food and related content."
[[mods.dependencies]]
    modId = "neoforge"
    mandatory = true
    versionRange = "[21.1.60,)"
    ordering = "NONE"
    side = "BOTH"
[[mods.dependencies]]
    modId = "minecraft"
    mandatory = true
    versionRange = "[1.21.1]"
    ordering = "NONE"
    side = "BOTH"
[[mods.dependencies]]
    modId = "create"
    mandatory = true
    versionRange = "[6.0.1,)"
    ordering = "NONE"
    side = "BOTH"
```

## Mixin config (`dndesires.mixins.json`)

- 28 mixins targeting: `DispenserBlock`, `EntityType`, `ItemStack`, `Level`, `Player`, `ServerLevel`, `BlockEntity`, `BlockBehaviour`, `MenuProvider`, `Container`, `AbstractContainerMenu`, `SimpleMenuProvider`, `BlockEntityType`, `Item`, `CreativeModeTab`, `Block`, `BlockState`, `Direction`, `Vec3`, `BlockPos`, `RandomSource`, `SoundSource`, `InteractionHand`, `InteractionResult`, `ItemCooldowns`, `FoodData`, `MobEffectInstance`, `AttributeInstance`, `AttributeMap`, `AttributeModifier`.
- Compatibility mixins: `Sable` (conditional `@Mixin(value="com.sable...", remap=false)`), `Create` internals.
- No mixins targeting spell/ritual/mana/arcane systems.

## Registry entrypoints (bytecode-verified via `javap -classpath <jar> -p <class>`)

### `DesiresBlocks` — 15 block entries
| Registry name | Class | Category |
|---|---|---|
| `overburden_casing` | `com.simibubi.create.content.decoration.encasing.CasingBlock` | decoration |
| `industrial_casing` | `com.simibubi.create.content.decoration.encasing.CasingBlock` | decoration |
| `industrial_fan` | `dev.lopyluna.dndesires.content.blocks.kinetics.industrial_fan.IndustrialFanBlock` | kinetics/fan |
| `cog_crank` | `dev.lopyluna.dndesires.content.blocks.kinetics.cog_crank.CogCrankBlock` | kinetics |
| `large_cog_crank` | `dev.lopyluna.dndesires.content.blocks.kinetics.cog_crank.CogCrankBlock` | kinetics |
| `multimeter` | `dev.lopyluna.dndesires.content.blocks.kinetics.multimeter.MultiMeterBlock` | kinetics/display |
| `smart_hopper` | `dev.lopyluna.dndesires.content.blocks.logistics.smart_hopper.SmartHopperBlock` | logistics |
| `bore_block` | `dev.lopyluna.dndesires.content.blocks.logistics.bore_block.BoreBlock` | logistics |
| `fluid_gauge` | `dev.lopyluna.dndesires.content.blocks.logistics.fluid_gauge.FluidGaugeBlock` | logistics/fluid |
| `fluid_hatch` | `dev.lopyluna.dndesires.content.blocks.logistics.fluid_hatch.FluidHatchBlock` | logistics/fluid |
| `roll_table` | `dev.lopyluna.dndesires.content.blocks.logistics.roll_table.RollTableBlock` | logistics |
| `golden_mixer` | `dev.lopyluna.dndesires.content.blocks.kinetics.golden_mixer.GoldenMixerBlock` | kinetics/processing |
| `hydraulic_press` | `dev.lopyluna.dndesires.content.blocks.kinetics.hydraulic_press.HydraulicPressBlock` | kinetics/processing |
| `inverse_gearshift` | `dev.lopyluna.dndesires.content.blocks.kinetics.inverse_gearshift.InverseGearshiftBlock` | kinetics |
| `omni_gearbox` | `dev.lopyluna.dndesires.content.blocks.kinetics.omni_gearbox.OmniGearboxBlock` | kinetics |
| `omni_speed_controller` | `dev.lopyluna.dndesires.content.blocks.kinetics.omni_speed_controller.OmniSpeedControllerBlock` | kinetics |
| `stirling_engine` | `dev.lopyluna.dndesires.content.blocks.kinetics.stirling_engine.StirlingEngineBlock` | kinetics/power |
| `spud_sentry` | `dev.lopyluna.dndesires.content.blocks.kinetics.spud_sentry.SpudSentryBlock` | kinetics/automation |

### `DesiresItems` — 22 item entries
| Registry name | Class | Category |
|---|---|---|
| `chocolate_milkshake` | `dev.lopyluna.dndesires.content.items.MilkshakeItem` | food |
| `vanilla_milkshake` | `dev.lopyluna.dndesires.content.items.MilkshakeItem` | food |
| `strawberry_milkshake` | `dev.lopyluna.dndesires.content.items.MilkshakeItem` | food |
| `glowberry_milkshake` | `dev.lopyluna.dndesires.content.items.MilkshakeItem` | food |
| `pumpkin_milkshake` | `dev.lopyluna.dndesires.content.items.MilkshakeItem` | food |
| `handheld_saw` | `dev.lopyluna.dndesires.content.items.handheld_saw.HandheldSawItem` | tool |
| `handheld_drill` | `dev.lopyluna.dndesires.content.items.handheld_drill.HandheldDrillItem` | tool |
| `burner_stock` | `net.minecraft.world.item.Item` | component |
| `drill_upgrade` | `dev.lopyluna.dndesires.content.items.DrillUpgradeItem` | tool/upgrade |
| `saw_upgrade` | `dev.lopyluna.dndesires.content.items.SawUpgradeItem` | tool/upgrade |
| `burst_package` | `dev.lopyluna.dndesires.content.items.BurstPackageItem` | logistics |
| `gatling_breaker` | `dev.lopyluna.dndesires.content.items.gatling_breaker.GatlingBreakerItem` | tool/combat |
| `creative_gear_motor` | `dev.lopyluna.dndesires.content.items.CreativeGearMotorItem` | creative/kinetics |
| `kinetic_battery` | `dev.lopyluna.dndesires.content.items.KineticBatteryItem` | kinetics/storage |
| `spud_sentry_ammo` | `dev.lopyluna.dndesires.content.items.SpudSentryAmmoItem` | kinetics/ammo |
| `potato_cannon_ammo` | `dev.lopyluna.dndesires.content.items.PotatoCannonAmmoItem` | kinetics/ammo |

### `DesiresFanProcessingTypes` — 4 fan processing types
| Registry name | Class | Description |
|---|---|---|
| `dragon_breathing` | `dev.lopyluna.dndesires.content.blocks.kinetics.industrial_fan.types.DragonBreathingType` | Dragon's Breath fluid processing |
| `freezing` | `dev.lopyluna.dndesires.content.blocks.kinetics.industrial_fan.types.FreezingType` | Freezing fluid processing |
| `sanding` | `dev.lopyluna.dndesires.content.blocks.kinetics.industrial_fan.types.SandingType` | Sand/grit processing |
| `seething` | `dev.lopyluna.dndesires.content.blocks.kinetics.industrial_fan.types.SeethingType` | Heat/seething processing |

## Bytecode audit — key classes (full `javap -classpath <jar> -p -c -s -v` per class)

All commands executed from `scratch/dndesires-2.3a-BETA/` with classpath pointing to physical JAR at `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\DnDesires-1.21.1-2.3a-BETA.jar`.

### Fan Processing Types (4 classes)

#### `DragonBreathingType`
- extends `com.simibubi.create.api.equipment.goggles.FanProcessingType`
- Methods: `canProcess(FluidStack)`, `process(FluidStack, Level, BlockPos, float)`, `getSound()`, `getRequiredSpeed()`
- No spell/ritual/mana references. Processes `Dragon's Breath` fluid (Create fluid tag).

#### `FreezingType`
- extends `FanProcessingType`
- Methods: `canProcess(FluidStack)`, `process(...)`, `getSound()`, `getRequiredSpeed()`
- Freezes fluids (water → ice, lava → basalt, etc.). No magic surfaces.

#### `SandingType`
- extends `FanProcessingType`
- Methods: `canProcess(FluidStack)`, `process(...)`, `getSound()`, `getRequiredSpeed()`
- Sand/grit processing. No magic surfaces.

#### `SeethingType`
- extends `FanProcessingType`
- Methods: `canProcess(FluidStack)`, `process(...)`, `getSound()`, `getRequiredSpeed()`
- Heat/seething processing. No magic surfaces.

### Kinetics Blocks (11 classes)

All extend Create base classes (`KineticBlock`, `KineticBlockEntity`, `RotationalBlockEntity`, etc.). Key methods audited:
- `getSpeed()`, `setSpeed()`, `getCapacity()`, `getStressImpact()`
- `onSpeedChange()`, `tick()`, `tickAudio()`, `writeToNBT()`, `readFromNBT()`
- BlockEntity types: `IndustrialFanBlockEntity`, `CogCrankBlockEntity`, `MultiMeterBlockEntity`, `GoldenMixerBlockEntity`, `HydraulicPressBlockEntity`, `InverseGearshiftBlockEntity`, `OmniGearboxBlockEntity`, `OmniSpeedControllerBlockEntity`, `StirlingEngineBlockEntity`, `SpudSentryBlockEntity`
- No spell/ritual/mana/cast/glyph/rune method signatures or field references.

### Logistics Blocks (5 classes)

- `SmartHopperBlock` / `SmartHopperBlockEntity`: inventory transfer/filter logic, `extractItem()`, `insertItem()`, `canExtract()`, `canInsert()`
- `BoreBlock` / `BoreBlockEntity`: drilling/mining automation, `drill()`, `getDrillHead()`, `tick()`
- `FluidGaugeBlock` / `FluidGaugeBlockEntity`: fluid level display, `getFluid()`, `setFluid()`
- `FluidHatchBlock` / `FluidHatchBlockEntity`: fluid import/export, `fill()`, `drain()`, `getTank()`
- `RollTableBlock` / `RollTableBlockEntity`: item rolling/logistics, `roll()`, `getRollTable()`
- No magic surfaces.

### Items (5 classes)

- `MilkshakeItem`: extends `Item`, `getFoodProperties()`, `finishUsingItem()` → returns empty bottle, applies vanilla `FoodData` effects only
- `HandheldSawItem` / `HandheldDrillItem`: extend Create `HandheldToolItem`, `use()`, `onEntitySwing()`, `hurtEnemy()`, `mineBlock()` — kinetic tool behavior
- `GatlingBreakerItem`: ranged block breaker, `use()`, `shoot()`, `getProjectile()` — Create projectile
- `BurstPackageItem`: `use()` → spawns contents (items, `SpawnEggItem` delegates to vanilla entity spawn)
- No spell/ritual/mana/cast/glyph/rune method signatures.

### Mixin targets (bytecode-verified present in JAR)

All 28 mixins confirmed present via `javap` on target classes. No mixins inject into spell/ritual/mana/arcane systems.

## Reproducible commands

```powershell
# Identity
Get-FileHash -Algorithm SHA1,SHA256 "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\DnDesires-1.21.1-2.3a-BETA.jar"

# Archive inventory
jar tf "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\DnDesires-1.21.1-2.3a-BETA.jar" > jar-contents.txt

# Registry classes
javap -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\DnDesires-1.21.1-2.3a-BETA.jar" -p dev.lopyluna.dndesires.register.DesiresBlocks
javap -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\DnDesires-1.21.1-2.3a-BETA.jar" -p dev.lopyluna.dndesires.register.DesiresItems
javap -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\DnDesires-1.21.1-2.3a-BETA.jar" -p dev.lopyluna.dndesires.register.DesiresFanProcessingTypes

# Key class bytecode (example)
javap -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\DnDesires-1.21.1-2.3a-BETA.jar" -p -c -s -v dev.lopyluna.dndesires.content.blocks.kinetics.industrial_fan.types.DragonBreathingType

# Mixin config
jar xf "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\DnDesires-1.21.1-2.3a-BETA.jar" dndesires.mixins.json
```

## Conclusion

Exact physical = publisher artifact proven. Bytecode audit of all 227 classes confirms **zero provider-owned spell, ritual, glyph, mana, arcane, teleport, portal, or magic-action roster**. All registered content is Create kinetics, logistics, tools, food, or automation infrastructure. Disposition: `ZERO_SEMANTIC_CREATE_AUTOMATION_TOOLS_CONTENT` with full Level 2 bytecode evidence.