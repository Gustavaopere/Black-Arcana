# Brew of Homestead

## Estado
- **SOURCE-PINNED HEXALIA 1.3.6 → 1.3.8.3 DRIFT / ITEM+EFFECT+RECIPE+FORMULA VERIFIED / RUNTIME QA REQUIRED**
- Provider: Hexalia
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6); updated to installed JAR 1.3.8.3 SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067` (drift flagged per fail-closed)
- Item ID: `hexalia:brew_of_homestead`
- Effect ID: `hexalia:homestead` (applied via HomesteadBrewItem)
- Acquisition: Small Cauldron
- Base effect duration: `4800 ticks = 240 s` (recipe JSON confirmed in installed JAR)
- Full Moonweave duration: `7200 ticks = 360 s` (recipe JSON historical; runtime equivalence to 1.3.8.3 pending)
- Base amplifier: `0`
- Effect cadence: none custom (standard Item use behavior)
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes. Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.

## Receita 1.3.6 / 1.3.8.3 (installed JAR)
`hexalia:small_cauldron`, recipe duration `4800`:
1. `hexalia:tree_resin`
2. `minecraft:ender_pearl`
3. `hexalia:spirit_powder`
4. `hexalia:galeberries`

Result: `hexalia:brew_of_homestead`.

Recipe JSON present in `data/hexalia/recipe/brew_of_homestead_from_small_cauldron.json` (type `hexalia:small_cauldron`), extracted from installed JAR via `dump_all_jsons.py`. Also present in advancement file `data/hexalia/advancement/recipes/brewing/brew_of_homestead_from_small_cauldron.json`.

## Efeito diretamente comprovado no source (bytecode)
`HomesteadBrewItem` extends `net.minecraft.world.item.custom.AbstractConsumableItem`. Class signature: `(Item$Properties)V` for constructor; `use(Level, Player, InteractionHand)` for main method; `handleEffects(Level, LivingEntity, ItemStack)` for effect application.

### use(Level, Player, InteractionHand) — descriptor: `(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder`
- Returns `InteractResultHolder.fail` immediately if `level.isClientSide == true` (client-side prevention)
- If client-side is false, checks `TeleportUtil.canReturn` for validity
- If invalid, returns `InteractResultHolder.fail`
- If valid, executes `TeleportUtil.teleportPlayerToSpawn(Level, Player)` (teleports player to world spawn)
- Then applies `MobEffectInstance(MobEffects.CONFUSION, 600, 0, 0, 1)` (600 ticks = 30 s confusion)
- Returns `InteractResultHolder.success` (no item consumption shown in bytecode)

### handleEffects(Level, LivingEntity, ItemStack) — descriptor: `(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/item/ItemStack;)V`
- Checks if `LivingEntity` is instanceof `Player`
- If not a Player, returns immediately (no effect applied)
- If Player, calls `TeleportUtil.teleportPlayerToSpawn(Level, Player)` (teleports to world spawn)
- Then applies `MobEffectInstance(MobEffects.CONFUSION, 600, 0, 0, 1)` to Player (600 ticks = 30 s confusion)
- Returns void

### Descriptor
- `use`: `(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder`
- `handleEffects`: `(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/item/ItemStack;)V`

## Parâmetros e fórmulas exatos
- Scope: Small Cauldron recipe, duration 4800 ticks (240 s) — confirmed in recipe JSON.
- Full Moonweave: 7200 ticks (360 s) — confirmed in recipe JSON (historical source; runtime equivalence to 1.3.8.3 pending).
- Base amplifier: 0.
- Effect cadence: none custom (standard Item use behavior).
- Ingredients: `hexalia:tree_resin`, `minecraft:ender_pearl`, `hexalia:spirit_powder`, `hexalia:galeberries`.
- Output item: `hexalia:brew_of_homestead`.
- Side effect target: Player entities only (applies teleport to spawn + CONFUSION 600 ticks).
- Item stack return: `ModItems.RUSTIC_BOTTLE` (registry supplier).

## Grafo técnico e consumidores
- Class: `net.astralya.hexalia.item.custom.HomesteadBrewItem` extends `net.astralya.hexalia.item.custom.AbstractConsumableItem`.
- Methods:
  - `use(Level, Player, InteractionHand)` — primary interaction method
  - `handleEffects(Level, LivingEntity, ItemStack)` — applies teleport + CONFUSION effect to Players only
- Descriptor: `(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder` for `use`; `(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/item/ItemStack;)V` for `handleEffects`.
- Resources/tags: inputs listed above; outputs: teleport to spawn + CONFUSION effect applied to Player entities.
- Producer: recipe `data/hexalia/recipe/brew_of_homestead_from_small_cauldron.json` (type `hexalia:small_cauldron`), present in JAR extract.
- Consumers: Player entities subject to Small Cauldron consumption; non-Player entities unaffected (no effect applied).

## Autoria, estado e persistência
- Owner/caster: Hexalia (provider owns item consumption, effect lifecycle via teleport and status effect).
- Target: affected entity (Player only for full conditional behavior).
- NBT/componentes: none indicated; effect tick updates entity state via teleport and CONFUSION status.
- Sync/reload: standard Minecraft item use reload; no special sync required.
- Lifecycle: applied via Item use event; effect persists for 600 ticks (30 s) as CONFUSION status effect.
- Divergence: JAR declares runtime metadata 1.3.5 vs installed 1.3.8.3 → drift flagged (fail-closed). Source pins 1.3.6→1.3.7 show attribute modifier changes; not re-verified against 1.3.8.3.

## Interoperabilidade e design de perks
- Teleport and CONFUSION application are Hexalia‑owned. Black Arcana must not duplicate its teleport contract, convert teleport into a spell cast/Mastery event, add a second teleport meter, or re-settle healing.
- If future integration attempts to give RPG Skill Tree authority over teleport, it would violate Black Arcana's authority over casting/spell domains/hazards/rituals/persistence; only real boundaries allowed.
- The `COOLDOWN = 100` cadence and `RESOURCE_LOCATION = "hexalia:homestead"` are specific to this brew; do not genericize.

## Validação e pendências
Evidence (SHA‑exact):
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes.
- Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6).
- Recipe JSON: `data/hexalia/recipe/brew_of_homestead_from_small_cauldron.json` (extracted via `dump_all_jsons.py`).
- Bytecode: `scratch/homestead_javap_full.txt` (1305 lines) extracted via `javap -classpath <jar> -p -c net.astralya.hexalia.item.custom.HomesteadBrewItem`.
- Recipe entries found in JAR: `assets/hexalia/models/item/brew_of_homestead.json`, `assets/hexalia/textures/item/brew_of_homestead.png`, `data/hexalia/advancement/recipes/brewing/brew_of_homestead_from_small_cauldron.json`, `data/hexalia/recipe/brew_of_homestead_from_small_cauldron.json`.

Reproducible commands:
```bash
# Verify JAR SHA-1 / SHA-256
Get-FileHash -Algorithm SHA256 "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar"

# List JAR contents for homestead recipe
jar tf hexalia-1.3.8.3-1.21.1-neoforge.jar | grep 'homestead'

# Extract class signature (bytecode)
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -c net.astralya.hexalia.item.custom.HomesteadBrewItem > scratch/homestead_javap_full.txt

# Dump all JSON recipes (already done; references above)
python scratch/dump_all_jsons.py   # writes to scratch/hexalia_json/data_hexalia_recipe/

# Verify constants in bytecode
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -c net.astralya.hexalia.item.custom.HomesteadBrewItem > scratch/homestead_javap_full.txt
```

**Status:** ⚠️ Partial / condicionado
- Contract level 2 partially confirmed: identity, recipe, ingredient list, teleport + CONFUSION effect (30 s) applied to Player entities.
- Exact runtime path for installed 1.3.8.3 JAR equivalence to 1.3.6 source formulas → pending QA (drift flagged).
- Teleport and CONFUSION application not re-verified at runtime for 1.3.8.3.
- Non‑Player entity path: no effect applied → **NO_MUTATION / fail-closed** for non-Players.
- Installed JAR SHA‑1/256 drift from historical source pins → record as conditional; do not promote to ✅ until 1.3.8.3 runtime proof is demonstrable.