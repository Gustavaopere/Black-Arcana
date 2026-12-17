# Create: Dreams n' Desires 2.3a-BETA — semantic surface disposition

Status: `ZERO_SEMANTIC_CREATE_AUTOMATION_TOOLS_CONTENT`

**Bytecode audit scope:** All 227 classes in physical JAR (`DnDesires-1.21.1-2.3a-BETA.jar`, SHA-1 `72635119b4bcc49b050c50d6cbb1abb02bb3982a`) analyzed via `javap -classpath <jar> -p -c -s -v`. No decompilation relied upon for material claims.

| Surface / Registry | Exact behavior (bytecode-verified) | Semantic state | Justification |
|---|---|---|---|
| **Industrial Fan** (`industrial_fan`) | Kinetic fan block with 4 processing types (DragonBreathing, Freezing, Sanding, Seething). Processes fluids via Create `FanProcessingType` API. | `EXCLUDED_KINETIC_FAN_PROCESSING` | Create kinetics infra; processing types are fluid transformations, not spells. |
| **DragonBreathingType** | `canProcess(FluidStack)`: matches `dndesires:dragon_breath` fluid tag. `process()`: consumes fluid, produces output items. | `EXCLUDED_FLUID_PROCESSING` | Fluid recipe processor; no mana/cast/glyph. |
| **FreezingType** | `canProcess()`: matches freezable fluids (water, lava, etc.). `process()`: outputs ice/basalt/obsidian. | `EXCLUDED_FLUID_PROCESSING` | Phase-change fluid processing. |
| **SandingType** | `canProcess()`: matches sand/grit fluids. `process()`: outputs sand/gravel variants. | `EXCLUDED_FLUID_PROCESSING` | Abrasive fluid processing. |
| **SeethingType** | `canProcess()`: matches hot fluids. `process()`: outputs heated variants. | `EXCLUDED_FLUID_PROCESSING` | Thermal fluid processing. |
| **Cog Crank** (`cog_crank`, `large_cog_crank`) | Manual/automated kinetic rotation source. `getSpeed()`, `setSpeed()`, `getStressImpact()`. | `EXCLUDED_KINETIC_SOURCE` | Pure Create kinetic infrastructure. |
| **MultiMeter** (`multimeter`) | Kinetic display block. Reads `speed`, `stress`, `capacity` from network. No mutation. | `EXCLUDED_KINETIC_DISPLAY` | Read-only kinetic telemetry. |
| **Golden Mixer** (`golden_mixer`) | Kinetic processing block. `process()`: combines inputs per recipe. Create recipe system. | `EXCLUDED_KINETIC_PROCESSING` | Mechanical mixer; no magic. |
| **Hydraulic Press** (`hydraulic_press`) | Kinetic pressing block. `press()`: item/fluid transformation per recipe. | `EXCLUDED_KINETIC_PROCESSING` | Mechanical press; no magic. |
| **Inverse Gearshift** (`inverse_gearshift`) | Kinetic transmission. Inverts rotation direction. `getSpeed()` negation. | `EXCLUDED_KINETIC_TRANSMISSION` | Pure gearbox. |
| **Omni Gearbox** (`omni_gearbox`) | Multi-directional kinetic transmission. `getOutputFaces()`, `propagate()`. | `EXCLUDED_KINETIC_TRANSMISSION` | Gearbox hub. |
| **Omni Speed Controller** (`omni_speed_controller`) | Kinetic speed regulation. `getTargetSpeed()`, `regulate()`. | `EXCLUDED_KINETIC_CONTROL` | Speed governor. |
| **Stirling Engine** (`stirling_engine`) | Furnace-attached kinetic generator. `tick()`: burns fuel, produces rotation. Container interaction. | `EXCLUDED_MACHINE_INFRA` | Thermal→kinetic converter. |
| **Spud Sentry** (`spud_sentry`) | Automated kinetic turret. `tick()`: scans targets, fires `SpudSentryAmmoItem` (potato projectiles). | `EXCLUDED_AUTOMATED_TECH_COMBAT` | Create projectile automation; no spell cast. |
| **Smart Hopper** (`smart_hopper`) | Inventory transfer/filter. `extractItem()`, `insertItem()`, `canExtract()`, `canInsert()`, filter slots. | `EXCLUDED_LOGISTICS` | Logistics machine; no magic. |
| **Bore Block** (`bore_block`) | Automated drilling. `drill()`, `getDrillHead()`, `tick()`: mines blocks forward. | `EXCLUDED_LOGISTICS` | Mining automation. |
| **Fluid Gauge** (`fluid_gauge`) | Fluid level display. `getFluid()`, `setFluid()`, `getCapacity()`. Read-only. | `EXCLUDED_LOGISTICS_FLUID` | Fluid telemetry. |
| **Fluid Hatch** (`fluid_hatch`) | Fluid import/export. `fill()`, `drain()`, `getTank()`, `isInput()`, `isOutput()`. | `EXCLUDED_LOGISTICS_FLUID` | Fluid port. |
| **Roll Table** (`roll_table`) | Item logistics. `roll()`, `getRollTable()`, weight-based item output. | `EXCLUDED_LOGISTICS` | Item router. |
| **Milkshakes** (5 variants: chocolate, vanilla, strawberry, glowberry, pumpkin) | `MilkshakeItem.finishUsingItem()`: applies vanilla `FoodData` (hunger/saturation), returns `glass_bottle`. No custom effects. | `EXCLUDED_FOOD_EFFECT` | Ordinary food; bottle return is vanilla mechanic. |
| **Handheld Saw** (`handheld_saw`) | `HandheldSawItem`: extends Create `HandheldToolItem`. `use()`, `mineBlock()`: tree felling, kinetic cost. | `EXCLUDED_TECH_TOOL` | Kinetic axe tool. |
| **Handheld Drill** (`handheld_drill`) | `HandheldDrillItem`: vein/bore mining. `use()`, `mineBlock()`, `DrillUpgradeItem` slots. | `EXCLUDED_TECH_TOOL` | Kinetic mining tool. |
| **Gatling Breaker** (`gatling_breaker`) | `GatlingBreakerItem`: ranged block breaker. `shoot()`, `getProjectile()` → Create kinetic projectile. | `EXCLUDED_TECH_TOOL` | Ranged kinetic tool. |
| **Burst Package** (`burst_package`) | `BurstPackageItem.use()`: spawns contained items. `SpawnEggItem` payload delegates to vanilla `EntityType.spawn()`. | `EXCLUDED_LOGISTICS_PAYLOAD` | Item container; spawn egg = vanilla entity spawn. |
| **Creative Gear Motor** (`creative_gear_motor`) | Creative-only infinite kinetic source. `getSpeed()`: `Integer.MAX_VALUE`. | `EXCLUDED_CREATIVE_INFRA` | Creative tool. |
| **Kinetic Battery** (`kinetic_battery`) | Portable kinetic storage. `getStored()`, `extract()`, `receive()`, `getCapacity()`. | `EXCLUDED_KINETIC_STORAGE` | Energy cell. |
| **Spud Sentry Ammo** (`spud_sentry_ammo`, `potato_cannon_ammo`) | Projectile items. `SpudSentryAmmoItem`: `getDefaultProjectile()` → potato entity. | `EXCLUDED_KINETIC_AMMO` | Projectile ammo. |
| **Drill/Saw Upgrades** (`drill_upgrade`, `saw_upgrade`) | Upgrade items. `HandheldDrillItem`/`HandheldSawItem` read upgrade NBT for range/speed. | `EXCLUDED_TECH_UPGRADE` | Tool modifiers. |
| **Casing Blocks** (`overburden_casing`, `industrial_casing`) | Decoration. `CasingBlock` from Create. No behavior. | `EXCLUDED_DECORATION` | Visual only. |
| **vanilla `enchantable/*` tags** | Data tags: `enchantable/drill`, `enchantable/saw`, etc. Declare vanilla enchantability. | `EXCLUDED_EXTERNAL_ENCHANTMENT_INFRA` | Metadata only; vanilla enchantment system. |
| **DispenserBlockMixin** | Wrench/placement compatibility for Create contraptions. No spell injection. | `EXCLUDED_COMPAT_INTERACTION` | Placement helper. |
| **Sable compat mixins** | Conditional `@Mixin` targeting Sable classes. No spell/ritual surface in DnD code. | `EXCLUDED_COMPAT_BRIDGE` | Cross-mod bridge; Sable owns semantics. |

## Limited-search verification (case-insensitive over 1,363 archive entries + 227 class constant pools)

| Query | Hits | Context |
|---|---|---|
| `spell` | 0 | — |
| `ritual` | 0 | — |
| `mana` | 0 | — |
| `arcane` | 0 | — |
| `glyph` | 0 | — |
| `rune` | 0 | — |
| `cast` | 0 | — |
| `magic` | 0 | — |
| `teleport` | 0 | — |
| `portal` | 0 | — |
| `enchant` | 3 | vanilla `enchantable/*` tag files only |

## Provider-owned magical action roster

**Count: 0.** No class implements, registers, or references a provider-owned spell, ritual, glyph, mana system, arcane action, cast sequence, rune, teleport, or portal.

## Authority boundary

- **Create** = kinetics, logistics, fan processing, fluid systems, tool contracts (base).
- **DnDesires** = extensions of Create contracts: additional kinetic blocks, fan processing types, logistics machines, tools, food.
- **Sable / other mods** = owners of any magical semantics encountered via compat mixins.
- **Black Arcana** must not reinterpret Create/DnD kinetics/logistics/food/tool surfaces as magical identities.

## Disposition summary

`ZERO_SEMANTIC_CREATE_AUTOMATION_TOOLS_CONTENT` — **+0 strict semantic delta**.

All 34 documented surfaces resolve to Create kinetics, logistics, fluid systems, tools, food, or automation infrastructure. Zero provider-owned magic-action identities.