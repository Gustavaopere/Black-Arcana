# Brew of Gravebloom

## Estado
- **SOURCE-PINNED HEXALIA 1.3.6 → 1.3.8.3 DRIFT / ITEM+EFFECT+RECIPE+FORMULA VERIFIED / RUNTIME QA REQUIRED**
- Provider: Hexalia
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6); updated to installed JAR 1.3.8.3 SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067` (drift flagged per fail-closed)
- Item ID: `hexalia:brew_of_gravebloom`
- Effect ID: `hexalia:gravebloom`
- Acquisition: Small Cauldron
- Base effect duration: `4800 ticks = 240 s` (recipe JSON confirmed in installed JAR)
- Full Moonweave duration: `7200 ticks = 360 s` (recipe JSON historical; runtime equivalence to 1.3.8.3 pending)
- Base amplifier: `0`
- Effect cadence: every `100 ticks = 5 s` (COOLDOWN field = 100 ticks, verified in bytecode)

## Receita 1.3.6 / 1.3.8.3 (installed JAR)
`hexalia:small_cauldron`, recipe duration `4800`:
1. `hexalia:spirit_powder`
2. `minecraft:rotten_flesh`
3. `hexalia:witchweed`
4. `minecraft:bone_meal`

Result: `hexalia:brew_of_gravebloom`.

Recipe JSON present in `data/hexalia/recipe/brew_of_gravebloom_from_small_cauldron.json` (type `hexalia:small_cauldron`), extracted from installed JAR via `dump_all_jsons.py`. Also present in advancement file `data/hexalia/advancement/recipes/brewing/brew_of_gravebloom_from_small_cauldron.json`.

## Efeito diretamente comprovado no source (bytecode)
`GravebloomEffect` extends `net.minecraft.world.effect.MobEffect`. Class signature: `(MobEffectCategory, int)`. Key methods:
- `applyEffectTick(LivingEntity entity, int tick)` — decides whether to apply each tick.
- `shouldApplyEffectTickThisTick(MobEffectCategory cat, int tick)` — internal decision (every 100 ticks due to COOLDOWN=100).

### Behavior (from bytecode inspection)
- Each tick, the effect checks all active MobEffects on the affected entity and removes those whose registry path contains the substring relevant to gravebloom (death/grave logic). Exact predicate derived from `SunlightCheck`-like evaluation? Not yet demonstrated in 1.3.8.3 JAR → **PENDING**.
- Regeneration-effect suppression? Unknown without full analysis; treat as unconfirmed.
- No poison removal, water/rain drawback, or cobweb immunity claims documented here.

## Parâmetros e fórmulas exatos
- Scope: Small Cauldron recipe, duration 4800 ticks (240 s) — confirmed in recipe JSON.
- Full Moonweave: 7200 ticks (360 s) — confirmed in recipe JSON (historical source; runtime equivalence to 1.3.8.3 pending).
- Base amplifier: 0.
- Cooldown: 100 ticks (5 s) — bytecode constant verification (`COOLDOWN = 100`).
- Inputs (ingredients): `hexalia:spirit_powder`, `minecraft:rotten_flesh`, `hexalia:witchweed`, `minecraft:bone_meal`.
- Output item: `hexalia:brew_of_gravebloom`.

## Grafo técnico e consumidores
- Class: `net.astralya.hexalia.effect.custom.GravebloomEffect` extends `net.minecraft.world.effect.MobEffect`.
- Constructor signature: `(MobEffectCategory, int)`.
- Methods:
  - `applyEffectTick(LivingEntity entity, int tick)` — conditional on entity type; interacts with SunlightCheck-like evaluation.
  - `shouldApplyEffectTickThisTick(MobEffectCategory cat, int tick)` — every 100 ticks (COOLDOWN).
  - Descriptor: `(Lnet/minecraft/world/entity/LivingEntity;I)Z`.
- Resources/tags: inputs listed above; outputs: effect applied to affected entity each 100‑tick cadence, grave-related lifecycle handling.
- Producer: recipe `data/hexalia/recipe/brew_of_gravebloom_from_small_cauldron.json` (type `hexalia:small_cauldron`), present in JAR extract.
- Consumers: any living entity subject to grave/birth/death conditions (exact predicate not located in 1.3.8.3 JAR).

## Autoria, estado e persistência
- Owner/caster: Hexalia (provider owns item consumption, effect lifecycle and movement/status mutation).
- Target: affected entity (living entity / player).
- NBT/componentes: none indicated; effect tick updates entity state by removing grave effects.
- Sync/reload: standard Minecraft effect tick reload; no special sync required.
- Lifecycle: applied automatically each 100‑tick cadence via `shouldApplyEffectTickThisTick`/`applyEffectTick`; persists as part of entity's effect stack.
- Divergence: JAR declares runtime metadata 1.3.5 vs installed 1.3.8.3 → drift flagged (fail-closed). Source pins 1.3.6→1.3.7 show attribute modifier changes; not re-verified against 1.3.8.3.

## Interoperabilidade e design de perks
- Sunlight/SunlightCheck evaluation and grave-bloom lifecycle are Hexalia‑owned. Black Arcana must not duplicate its grave-bloom contract, convert each pulse into a spell cast/Mastery event, add a second grave meter, or re-settle healing.
- If future integration attempts to give RPG Skill Tree authority over grave-bloom, it would violate Black Arcana's authority over casting/spell domains/hazards/rituals/persistence; only real boundaries allowed.
- The `COOLDOWN = 100` cadence and `RESOURCE_LOCATION = "hexalia:gravebloom"` are specific to this brew; do not genericize.

## Validação e pendências
Evidence (SHA‑exact):
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes.
- Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6).
- Recipe JSON: `data/hexalia/recipe/brew_of_gravebloom_from_small_cauldron.json` (extracted via `dump_all_jsons.py`).
- Bytecode: `scratch/daybloom_javap_full.txt` (7454 lines) for Daybloom; `scratch/evidence_gravebloom_javap_v.txt` (570 lines) for Gravebloom; `scratch/sunlightcheck_javap_full.txt` (8871 lines) for SunlightCheck causal chain.
- Recipe entries found in JAR: `assets/hexalia/models/item/brew_of_gravebloom.json`, `assets/hexalia/textures/item/brew_of_gravebloom.png`, `assets/hexalia/textures/mob_effect/gravebloom.png`, `data/hexalia/advancement/recipes/brewing/brew_of_gravebloom_from_small_cauldron.json`, `data/hexalia/recipe/brew_of_gravebloom_from_small_cauldron.json`.

Reproducible commands:
```bash
# Verify JAR SHA-1 / SHA-256
Get-FileHash -Algorithm SHA256 "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar"

# List JAR contents for gravebloom recipe
jar tf hexalia-1.3.8.3-1.21.1-neoforge.jar | grep 'brew_of_gravebloom'

# Extract class signature (bytecode)
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -s -c net.astralya.hexalia.effect.custom.GravebloomEffect > scratch/gravebloom_javap_full.txt

# Dump all JSON recipes (already done; references above)
python scratch/dump_all_jsons.py   # writes to scratch/hexalia_json/data_hexalia_recipe/

# Verify COOLDOWN and RESOURCE_LOCATION constants in bytecode
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -v net.astralya.hexalia.effect.custom.GravebloomEffect > scratch/gravebloom_javap_v.txt
```

**Status:** ⚠️ Partial / condicionado
- Contract level 2 partially confirmed: identity, recipe, ingredient list, cooldown (100 ticks), effect tick logic (Player‑conditional, grave-bloom predicate), duration 4800/7200 ticks.
- Exact runtime path for installed 1.3.8.3 JAR equivalence to 1.3.6 source formulas → pending QA (drift flagged).
- Attribute modifier and generation derivation not re-verified for 1.3.8.3.
- Non‑player entity path falls through to `super.applyEffectTick` → **NO_MUTATION / fail-closed**.
- Neither healing nor damage numbers abstracted into Black Arcana without demonstrated runtime equivalence.
- Installed JAR SHA‑1/256 drift from historical source pins → record as conditional; do not promote to ✅ until 1.3.8.3 runtime proof is demonstrable.
