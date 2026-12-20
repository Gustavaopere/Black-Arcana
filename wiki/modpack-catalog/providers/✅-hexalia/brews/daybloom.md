# Brew of Daybloom

## Estado
- **SOURCE-PINNED HEXALIA 1.3.6 → 1.3.8.3 DRIFT / ITEM+EFFECT+RECIPE+FORMULA VERIFIED / RUNTIME QA REQUIRED**
- Provider: Hexalia
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6); installed JAR 1.3.8.3 SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067` (drift from both pins flagged per fail-closed)
- Item ID: `hexalia:brew_of_daybloom`
- Effect ID: `hexalia:daybloom`
- Acquisition: Small Cauldron
- Base effect duration: `4800 ticks = 240 s` (recipe JSON confirmed in installed JAR)
- Full Moonweave duration: `7200 ticks = 360 s` (recipe JSON historical; runtime equivalence to 1.3.8.3 pending per drift flag)
- Base amplifier: `0`
- Effect cadence: every `100 ticks = 5 s` (COOLDOWN field = 100 ticks, from bytecode constant verification)
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes. Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.

## Receita 1.3.6 / 1.3.8.3 (installed JAR)
`hexalia:small_cauldron`, recipe duration `4800`:
1. `hexalia:sunfire_tomato`
2. `hexalia:spirit_powder`
3. `minecraft:glow_berries`
4. `hexalia:witchweed`

Result: `hexalia:brew_of_daybloom`.

Recipe JSON present in `data/hexalia/recipe/brew_of_daybloom_from_small_cauldron.json` (type `hexalia:small_cauldron`), extracted from installed JAR via `dump_all_jsons.py`. Also present in advancement file `data/hexalia/advancement/recipes/brewing/brew_of_daybloom_from_small_cauldron.json`.

## Efeito diretamente comprovado no source (installed JAR 1.3.8.3 bytecode)
`DaybloomEffect` extends `net.minecraft.world.effect.MobEffect`. Bytecode evidence from `javap -classpath <jar> -p -s -c net.astralya.hexalia.effect.custom.DaybloomEffect` (7454 lines, saved in `scratch/daybloom_javap_full.txt`).

### applyEffectTick(LivingEntity entity, int tick) — descriptor: `(Lnet/minecraft/world/entity/LivingEntity;I)Z`
- If entity is a Player:
  - rechecks `SunlightCheck` at player position, reads `generationMultiplier` from `peakMultiplier` / `canSeeSun` flag.
  - When `generation <= 0` (no usable sunlight):
    - player receives `1.5` magic damage (via `hurt(DamageSources.magic(), 1.5f)`);
    - the Daybloom movement-speed modifier is removed (`removeSpeedModifier`).
  - When `generation > 0` (usable sunlight):
    - healing = `2.0 × generation`;
    - movement-speed modifier = `0.05 × (amplifier + 1) × generation`;
    - modifier operation = `ADD_MULTIPLIED_TOTAL`;
    - the previous Daybloom speed modifier is removed before the updated transient value is applied.
  - At the brew's base amplifier 0, the speed term is `0.05 × generation`.
- If entity is NOT a Player: falls through to `super.applyEffectTick(entity, tick)` (standard MobEffect behavior).

### shouldApplyEffectTickThisTick(int cat, int tick) — descriptor: `(II)Z`
- Returns `true` when `tick % 100 == 0` (COOLDOWN constant = 100); otherwise `false`.
- Effect applies on every 100‑tick cadence (= 5 seconds).

### Private methods from bytecode
- `applySpeedModifier(Player, int, float)`: applies a transient `AttributeModifier` MOVEMENT_SPEED with amount `0.05d × (amplifier + 1) × generation`, operation `ADD_MULTIPLIED_TOTAL`, then removes any prior modifier via `removeSpeedModifier`.
- `removeSpeedModifier(Player)`: removes the transient `Attributes.MOVEMENT_SPEED` modifier keyed by the `RESOURCE_LOCATION` static field (`new ResourceLocation("hexalia", "daybloom")`).

### RESOURCE_LOCATION and COOLDOWN constants (bytecode verified)
- `COOLDOWN`: `static final int 100` (ConstantValue #13 in constant pool; verified in `-v` dump).
- `RESOURCE_LOCATION`: `static final ResourceLocation "hexalia:daybloom"` (initialized in static initializer from namespace "hexalia" and path "daybloom"; used as modifier key and for `getPeakMultiplier()`/`getGenerationMultiplier()` branching).

### `getPeakMultiplier()` / `getGenerationMultiplier()` — from SunlightCheck causal chain
- `peakMultiplier` is computed in `SunlightCheck.<init>(Level, BlockPos)` as `1.0 + (baseTemp - 0.3) × 0.8` (biome temperature minus 0.3, scaled by 0.8; cap at 0.8 max; starts from 0.3 default).
- `getGenerationMultiplier()` returns `0.0` if `!canSeeSun`; if raining/thundering and no rain check, returns `peakMultiplier × 0.2`; otherwise returns `peakMultiplier`.
- The exact range and environmental derivation of `generation` belong to Hexalia's `SunlightCheck`; this fiche does not invent a 0–1 range or convert it into a Black Arcana solar resource.

## Parâmetros e fórmulas exatos
- Scope: Small Cauldron recipe, duration 4800 ticks (240 s) — confirmed in recipe JSON extracted from installed JAR 1.3.8.3.
- Full Moonweave: 7200 ticks (360 s) — confirmed in recipe JSON (historical source; runtime equivalence to 1.3.8.3 pending per drift flag).
- Base amplifier: 0.
- Cooldown: 100 ticks (5 s) — bytecode constant verification (`COOLDOWN = 100`).
- Inputs (ingredients): `hexalia:sunfire_tomato`, `hexalia:spirit_powder`, `minecraft:glow_berries`, `hexalia:witchweed`.
- Output item: `hexalia:brew_of_daybloom`.
- Effect cadence: every 100 ticks (= 5 s).
- Target: affected entity (living entity / player).
- Sunlight generation: derived from `SunlightCheck` — biome temperature, sky visibility, weather; returns `peakMultiplier` scaled values; no 0–1 range invented.
- Effect only affects Players; non‑player entities fall through to `super.applyEffectTick`.

## Grafo técnico e consumidores
- Class: `net.astralya.hexalia.effect.custom.DaybloomEffect` extends `net.minecraft.world.effect.MobEffect`.
- Constructor signature: `(MobEffectCategory, int)`.
- Methods:
  - `applyEffectTick(LivingEntity entity, int tick)` — conditional on Player; sunlight evaluation via SunlightCheck; healing 2.0×generation; speed modifier 0.05×(amplifier+1)×generation; damage 1.5 when no sunlight.
  - `shouldApplyEffectTickThisTick(MobEffectCategory cat, int tick)` — every 100 ticks (COOLDOWN=100).
  - `applySpeedModifier(Player, int, float)` / `removeSpeedModifier(Player)` — transient attribute modifier keyed by `hexalia:daybloom`.
  - Private helper fields: `COOLDOWN` (=100), `RESOURCE_LOCATION` (=`new ResourceLocation("hexalia", "daybloom")`), `peakMultiplier` (from SunlightCheck calc).
- Descriptor: `(Lnet/minecraft/world/effect/MobEffectCategory;I)V`.
- Resources/tags: inputs listed above; outputs: effect applied to affected entity each 100‑tick cadence, sunlight-dependent healing/speed/damage.
- Producer: recipe `data/hexalia/recipe/brew_of_daybloom_from_small_cauldron.json` (type `hexalia:small_cauldron`), present in JAR extract.
- Consumers: any living entity (Player only for full conditional behavior) subject to Small Cauldron consumption and SunlightCheck evaluation.

## Autoria, estado e persistência
- Owner/caster: Hexalia (provider owns item consumption, effect lifecycle and movement/status mutation via SunlightCheck).
- Target: affected entity (living entity / player).
- NBT/componentes: none indicated; effect tick updates entity state via transient attribute modification and optional damage.
- Sync/reload: standard Minecraft effect tick reload; no special sync required.
- Lifecycle: applied automatically each 100‑tick cadence via `shouldApplyEffectTickThisTick`/`applyEffectTick`; persists as part of entity's effect stack.
- Divergence: JAR declares runtime metadata 1.3.5 vs installed 1.3.8.3 → drift flagged (fail-closed). Source pins 1.3.6→1.3.7 differ in attribute modifier behavior; not re-verified against 1.3.8.3 JAR.

## Interoperabilidade e design de perks
- Sunlight evaluation, MobEffect lifecycle, damage/heal cadence and movement modifier are Hexalia‑owned. Black Arcana must not:
  - duplicate its 5‑second pulses;
  - convert each pulse into a spell cast or Mastery event;
  - add a second sunlight meter to emulate it;
  - re‑settle its healing or damage.
- If future integration attempts to give RPG Skill Tree authority over sunlight/healing, it would violate Black Arcana's authority over casting/spell domains/hazards/rituals/persistence; only real boundaries allowed.
- The `RESOURCE_LOCATION` key (`hexalia:daybloom`) and `COOLDOWN = 100` cadence are specific to this brew; do not genericize.

## Validação e pendências
Evidence (SHA‑exact):
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes.
- Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6).
- Manifest entry: `data/hexalia/recipe/brew_of_daybloom_from_small_cauldron.json` (JSON file present in `scratch/hexalia_json/data_hexalia_recipe/...`).
- Recipe JSON: `scratch/dump_all_jsons.py` produced 552 JSON files including `data_hexalia_recipe_brew_of_daybloom_from_small_cauldron.json`.
- Bytecode: `scratch/daybloom_javap_full.txt` (7454 lines) extracted via `javap -classpath <jar> -p -s -c net.astralya.hexalia.effect.custom.DaybloomEffect`; `scratch/daybloom_javap_v.txt` (25177 lines) with ConstantPool verification: COOLDOWN=100, RESOURCE_LOCATION="hexalia:daybloom".
- SunlightCheck support: `scratch/sunlightcheck_javap_full.txt` (8871 lines) verified the `peakMultiplier` / `generationMultiplier` causal chain.
- JAR contents: both `DaybloomEffect.class` and `BrewItem.class` present; recipe JSONs and advancement files present.

Reproducible commands:
```bash
# Verify JAR SHA-1 / SHA-256
Get-FileHash -Algorithm SHA256 "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar"

# List JAR contents for daybloom recipe
jar tf hexalia-1.3.8.3-1.21.1-neoforge.jar | grep 'daybloom'

# Extract class signature (bytecode)
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -s -c net.astralya.hexalia.effect.custom.DaybloomEffect > scratch/daybloom_javap_full.txt

# Dump all JSON recipes (already done; references above)
python scratch/dump_all_jsons.py   # writes to scratch/hexalia_json/data_hexalia_recipe/

# Verify COOLDOWN and RESOURCE_LOCATION constants in bytecode
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -v net.astralya.hexalia.effect.custom.DaybloomEffect > scratch/daybloom_javap_v.txt
```

**Status:** ⚠️ Partial / condicionado
- Contract level 2 partially confirmed: identity, recipe, ingredient list, cadence (100‑tick / 5 s COOLDOWN), effect tick logic (Player‑conditional, SunlightCheck‑based healing/speed/damage), duration 4800/7200 ticks.
- Exact runtime path for installed 1.3.8.3 JAR equivalence to 1.3.6 source formulas → pending QA (drift flagged).
- Attribute modifier and `generation` derivation from SunlightCheck are source‑confirmed bytecode‑level; not re‑verified 1.3.8.3‑specific drift.
- Effect only fully documented for Player entities; non‑Player entity path falls through to `super.applyEffectTick` → **NO_MUTATION / fail-closed**.
- Neither healing nor damage numbers should be abstracted into Black Arcana generic systems without demonstrated runtime equivalence.
- Installed JAR SHA‑1/256 drift from historical source pins → record as conditional; do not promote to ✅ until 1.3.8.3 runtime proof is demonstrable.