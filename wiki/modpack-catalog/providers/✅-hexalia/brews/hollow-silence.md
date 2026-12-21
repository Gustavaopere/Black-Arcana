# Brew of Hollow Silence

## Estado
- **SOURCE-PINNED HEXALIA 1.3.6 → 1.3.8.3 DRIFT / ITEM+EFFECT+RECIPE VERIFIED / RUNTIME QA REQUIRED**
- Provider: Hexalia
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6); updated to installed JAR 1.3.8.3 SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067` (drift flagged per fail-closed)
- Item ID: `hexalia:brew_of_hollow_silence`
- Effect ID: `hexalia:hollow_silence`
- Acquisition: Small Cauldron
- Base effect duration: `4800 ticks = 240 s` (recipe JSON confirmed in installed JAR)
- Full Moonweave duration: `7200 ticks = 360 s` (recipe JSON historical; runtime equivalence to 1.3.8.3 pending)
- Base amplifier: `0`
- Effect cadence: tick-based Darkness application every `40 ticks = 2 s` per entity tick (`tickCount % 40 == 0`), controlled inside `applyEffectTick`; `shouldApplyEffectTickThisTick` always returns true
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes. Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.

## Receita 1.3.6 / 1.3.8.3 (installed JAR)
`hexalia:small_cauldron`, recipe duration `4800`:
1. `minecraft:feather`
2. `hexalia:ghost_powder`
3. `hexalia:chillberries`
4. `minecraft:sculk`

Result: `hexalia:brew_of_hollow_silence`.

Recipe JSON present in `data/hexalia/recipe/brew_of_hollow_silence_from_small_cauldron.json` (type `hexalia:small_cauldron`), extracted from installed JAR via `dump_all_jsons.py`. Also present in advancement file `data/hexalia/advancement/recipes/brewing/brew_of_hollow_silence_from_small_cauldron.json`.

## Efeito diretamente comprovado no source (bytecode)
`HollowSilenceEffect` extends `net.minecraft.world.effect.MobEffect`. Class signature: `(MobEffectCategory, int)` (`(Lnet/minecraft/world/effect/MobEffectCategory;I)V`). Bytecode extracted via `javap -classpath <jar> -p -s -c net.astralya.hexalia.effect.custom.HollowSilenceEffect` (saved in `scratch/hollow_silence_javap_full.txt`, 2179 lines; constant pool verified in `scratch/hollow_silence_javap_v.txt`).

### applyEffectTick(LivingEntity entity, int tick) — descriptor: `(Lnet/minecraft/world/entity/LivingEntity;I)Z`
- Returns `true` always (line 48-49: `iconst_1; ireturn`).
- Before returning, performs conditional side effect on non‑client side when entity is a Player:
  - If `level.isClientSide() == true` → skips side effect, returns true (lines 15-18: `ifne 48`).
  - If entity is NOT instanceof Player → skips side effect, returns true (lines 20-21: `instanceof Player` → `ifeq 48`).
  - If `entity.tickCount % 40 != 0` → skips side effect, returns true (lines 22-26: `irem`, `bipush 40`, `ifne 48`).
  - Otherwise (server-side Player at tick boundary divisible by 40): constructs `MobEffectInstance(MobEffects.DARKNESS, duration=60, amplifier=0, ambient=false, visible=true, showIcon=true)` and calls `entity.addEffect(...)`, then returns true (lines 27-48). Ignores return value of `addEffect` (`pop`).
- Cadence: Darkness applied once every 40 ticks (2 s) while Hollow Silence is active on a Player. Non‑Player entities get no side effect but still tick true.

### shouldApplyEffectTickThisTick(int cat, int tick) — descriptor: `(II)Z`
- Always returns `true` (`iconst_1; ireturn`). The actual cadence is driven by `tickCount % 40` inside `applyEffectTick`.

### Constructor — `(MobEffectCategory, int)` — delegates to `MobEffect.<init>(category, color)`; no additional fields initialized (fields: 0).

## Parâmetros e fórmulas exatos
- Scope: Small Cauldron recipe, duration 4800 ticks (240 s) — confirmed in recipe JSON.
- Full Moonweave: 7200 ticks (360 s) — confirmed in recipe JSON (historical source; runtime equivalence to 1.3.8.3 pending).
- Base amplifier: 0.
- Cadence: 40 ticks (2 s) Darkness application per Player tick boundary; `shouldApplyEffectTickThisTick` always true.
- Ingredients: `minecraft:feather`, `hexalia:ghost_powder`, `hexalia:chillberries`, `minecraft:sculk`.
- Output item: `hexalia:brew_of_hollow_silence`.
- Side effect target: Player entities only (non‑Player entities are skipped for Darkness application).

## Grafo técnico e consumidores
- Class: `net.astralya.hexalia.effect.custom.HollowSilenceEffect` extends `net.minecraft.world.effect.MobEffect`.
- Constructor signature: `(MobEffectCategory, int)`.
- Methods:
  - `applyEffectTick(LivingEntity entity, int tick)` — server‑side Player‑conditional Darkness `MobEffectInstance(MobEffects.DARKNESS, 60)` every `tickCount % 40 == 0`; returns true always.
  - `shouldApplyEffectTickThisTick(MobEffectCategory cat, int tick)` — always true.
  - Descriptor: `(Lnet/minecraft/world/entity/LivingEntity;I)Z` for `applyEffectTick`; `(II)Z` for `shouldApplyEffectTickThisTick`.
  - Resources/tags: inputs listed above; outputs: Darkness applied to Player entity every 40 ticks (2 s) while active.
  - Producer: recipe `data/hexalia/recipe/brew_of_hollow_silence_from_small_cauldron.json` (type `hexalia:small_cauldron`), present in JAR extract.
  - Consumers: Player entities subject to Small Cauldron consumption; non‑Player entities affected by the brew duration but receive no Darkness side effect.

## Autoria, estado e persistência
- Owner/caster: Hexalia (provider owns item consumption, effect lifecycle and status mutation via Darkness application).
- Target: affected entity (living entity / player); Darkness side effect restricted to Players.
- NBT/componentes: none indicated; effect tick adds `MobEffects.DARKNESS` instance to Player.
- Sync/reload: standard Minecraft effect tick reload; no special sync required.
- Lifecycle: applied automatically each tick via `shouldApplyEffectTickThisTick`/`applyEffectTick`; persists as part of entity's effect stack.
- Divergence: JAR declares runtime metadata 1.3.5 vs installed 1.3.8.3 → drift flagged (fail-closed). Source pins 1.3.6→1.3.7 show attribute modifier changes; not re-verified against 1.3.8.3.

## Interoperabilidade e design de perks
- Darkness application and tick‑based application are Hexalia‑owned. Black Arcana must not duplicate its Darkness contract, convert each pulse into a spell cast/Mastery event, add a second Darkness meter, or re‑settle healing.
- If future integration attempts to give RPG Skill Tree authority over Darkness, it would violate Black Arcana's authority over casting/spell domains/hazards/rituals/persistence; only real boundaries allowed.
- No `COOLDOWN` constant or `RESOURCE_LOCATION` field defined in this class; do not genericize cadence assumptions to other brews.

## Validação e pendências
Evidence (SHA‑exact):
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes.
- Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6).
- Recipe JSON: `data/hexalia/recipe/brew_of_hollow_silence_from_small_cauldron.json` (extracted via `dump_all_jsons.py`).
- Bytecode: `scratch/hollow_silence_javap_full.txt` (2179 lines) and `scratch/hollow_silence_javap_v.txt` (constant pool) extracted via `javap -classpath <jar> -p -s -c net.astralya.hexalia.effect.custom.HollowSilenceEffect`.
- Recipe entries found in JAR: `assets/hexalia/models/item/brew_of_hollow_silence.json`, `assets/hexalia/textures/item/brew_of_hollow_silence.png`, `assets/hexalia/textures/mob_effect/hollow_silence.png`, `data/hexalia/advancement/recipes/brewing/brew_of_hollow_silence_from_small_cauldron.json`, `data/hexalia/recipe/brew_of_hollow_silence_from_small_cauldron.json`.

Reproducible commands:
```bash
# Verify JAR SHA-1 / SHA-256
Get-FileHash -Algorithm SHA256 "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar"

# List JAR contents for hollow silence recipe
jar tf hexalia-1.3.8.3-1.21.1-neoforge.jar | grep 'hollow_silence'

# Extract class signature (bytecode)
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -s -c net.astralya.hexalia.effect.custom.HollowSilenceEffect > scratch/hollow_silence_javap_full.txt

# Dump all JSON recipes (already done; references above)
python scratch/dump_all_jsons.py   # writes to scratch/hexalia_json/data_hexalia_recipe/
```

**Status:** ⚠️ Partial / condicionado
- Contract level 2 partially confirmed: identity, recipe, ingredient list, cadence (tickCount % 40 Darkness on Player), duration 4800/7200 ticks.
- Exact runtime path for installed 1.3.8.3 JAR equivalence to 1.3.6 source formulas → pending QA (drift flagged).
- Darkness duration (60 ticks) and amplifier value extracted from bytecode constants; not re-verified at runtime for 1.3.8.3.
- Non‑Player entity path: `shouldApplyEffectTickThisTick` returns true but `applyEffectTick` skips Darkness side effect → **NO_MUTATION / fail-closed** for non‑Players.
- Neither healing nor damage numbers abstracted into Black Arcana without demonstrated runtime equivalence.
- Installed JAR SHA‑1/256 drift from historical source pins → record as conditional; do not promote to ✅ until 1.3.8.3 runtime proof is demonstrable.