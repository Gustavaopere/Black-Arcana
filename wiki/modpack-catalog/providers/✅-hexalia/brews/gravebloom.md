# Brew of Gravebloom

## Estado
- **SOURCE-PINNED HEXALIA 1.3.6 → 1.3.8.3 DRIFT / ITEM+RECIPE VERIFIED / RUNTIME QA REQUIRED**
- Provider: Hexalia
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6); updated to installed JAR 1.3.8.3 SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067` (drift flagged per fail-closed)
- Item ID: `hexalia:brew_of_gravebloom`
- Effect ID: `hexalia:gravebloom`
- Acquisition: Small Cauldron
- Base effect duration: `4800 ticks = 240 s` (recipe JSON confirmed in installed JAR)
- Full Moonweave duration: `7200 ticks = 360 s` (recipe JSON historical; runtime equivalence to 1.3.8.3 pending)
- Base amplifier: `0`
- Effect cadence: none custom (no `applyEffectTick`/`shouldApplyEffectTickThisTick` overrides; standard MobEffect behavior)
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes. Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.

## Receita 1.3.6 / 1.3.8.3 (installed JAR)
`hexalia:small_cauldron`, recipe duration `4800`:
1. `hexalia:spirit_powder`
2. `minecraft:rotten_flesh`
3. `hexalia:witchweed`
4. `minecraft:bone_meal`

Result: `hexalia:brew_of_gravebloom`.

Recipe JSON present in `data/hexalia/recipe/brew_of_gravebloom_from_small_cauldron.json` (type `hexalia:small_cauldron`), extracted from installed JAR via `dump_all_jsons.py`. Also present in advancement file `data/hexalia/advancement/recipes/brewing/brew_of_gravebloom_from_small_cauldron.json`.

## Efeito diretamente comprovado no source (bytecode)
`GravebloomEffect` extends `net.minecraft.world.effect.MobEffect`. Class signature: `(MobEffectCategory, int)`. Only method in bytecode: constructor. Therefore GravebloomEffect has no custom tick logic (no `applyEffectTick`/`shouldApplyEffectTickThisTick` overrides).

### Constructor — `(MobEffectCategory, int)` — delegates to `MobEffect.<init>(category, color)`; no additional fields initialized (fields: 0).

## Parâmetros e fórmulas exatos
- Scope: Small Cauldron recipe, duration 4800 ticks (240 s) — confirmed in recipe JSON.
- Full Moonweave: 7200 ticks (360 s) — confirmed in recipe JSON (historical source; runtime equivalence to 1.3.8.3 pending).
- Base amplifier: 0.
- Effect cadence: none custom (standard MobEffect behavior).
- Inputs (ingredients): `hexalia:spirit_powder`, `minecraft:rotten_flesh`, `hexalia:witchweed`, `minecraft:bone_meal`.
- Output item: `hexalia:brew_of_gravebloom`.

## Grafo técnico e consumidores
- Class: `net.astralya.hexalia.effect.custom.GravebloomEffect` extends `net.minecraft.world.effect.MobEffect`.
- Constructor signature: `(MobEffectCategory, int)`.
- Methods: constructor only.
- Descriptor: `(Lnet/minecraft/world/effect/MobEffectCategory;I)V`.
- Resources/tags: inputs listed above; outputs: effect applied to affected entity (standard MobEffect behavior).
- Producer: recipe `data/hexalia/recipe/brew_of_gravebloom_from_small_cauldron.json` (type `hexalia:small_cauldron`), present in JAR extract.
- Consumers: any living entity subject to Small Cauldron consumption.

## Autoria, estado e persistência
- Owner/caster: Hexalia (provider owns item consumption, effect lifecycle).
- Target: affected entity (living entity).
- NBT/componentes: none indicated; effect tick updates entity state via standard MobEffect behavior.
- Sync/reload: standard Minecraft effect tick reload; no special sync required.
- Lifecycle: applied via standard MobEffect lifecycle (effect instance duration 4800 ticks from recipe).
- Divergence: JAR declares runtime metadata 1.3.5 vs installed 1.3.8.3 → drift flagged (fail-closed).

## Interoperabilidade e design de perks
- Standard MobEffect behavior and cadence are Hexalia‑owned. Black Arcana must not duplicate the effect contract, convert the effect into a spell cast/Mastery event, or add a second effect.
- If future integration attempts to give RPG Skill Tree authority over the effect, it would violate Black Arcana's authority over casting/spell domains/hazards/rituals/persistence; only real boundaries allowed.

## Validação e pendências
Evidence (SHA‑exact):
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes.
- Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6).
- Recipe JSON: `data/hexalia/recipe/brew_of_gravebloom_from_small_cauldron.json` (extracted via `dump_all_jsons.py`).
- Bytecode: `scratch/gravebloom_javap_full.txt` (570 lines) extracted via `javap -classpath <jar> -p -s -c net.astralya.hexalia.effect.custom.GravebloomEffect`.
- Recipe entries found in JAR: `assets/hexalia/models/item/brew_of_gravebloom.json`, `assets/hexalia/textures/item/brew_of_gravebloom.png`, `assets/hexalia/textures/mob_effect/gravebloom.png`, `data/hexalia/advancement/recipes/brewing/brew_of_gravebloom_from_small_cauldron.json`, `data/hexalia/recipe/brew_of_gravebloom_from_small_cauldron.json`.

Reproducible commands:
```bash
# Verify JAR SHA-1 / SHA-256
Get-FileHash -Algorithm SHA256 "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar"

# List JAR contents for gravebloom recipe
jar tf hexalia-1.3.8.3-1.21.1-neoforge.jar | grep 'gravebloom'

# Extract class signature (bytecode)
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -s -c net.astralya.hexalia.effect.custom.GravebloomEffect > scratch/gravebloom_javap_full.txt
```

**Status:** ⚠️ Partial / condicionado
- Contract level 2 partially confirmed: identity, recipe, ingredient list, standard MobEffect behavior (no custom tick logic in 1.3.8.3 bytecode).
- Exact runtime path for installed 1.3.8.3 JAR equivalence to 1.3.6 source formulas → pending QA (drift flagged).
- Effect has no custom tick logic; standard MobEffect behavior applies.
- Installed JAR SHA‑1/256 drift from historical source pins → record as conditional; do not promote to ✅ until 1.3.8.3 runtime proof is demonstrable.