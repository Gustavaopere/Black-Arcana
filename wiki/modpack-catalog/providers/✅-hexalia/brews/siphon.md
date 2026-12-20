# Brew of Siphon

## Estado
- **SOURCE-PINNED HEXALIA 1.3.6 → 1.3.8.3 DRIFT / ITEM+EFFECT+RECIPE VERIFIED / RUNTIME QA REQUIRED**
- Provider: Hexalia
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6); updated to installed JAR 1.3.8.3 SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067` (drift flagged per fail-closed)
- Item ID: `hexalia:brew_of_siphon`
- Effect ID: `hexalia:siphon`
- Acquisition: Small Cauldron
- Base effect duration: `4800 ticks = 240 s` (recipe JSON confirmed in installed JAR)
- Full Moonweave duration: `7200 ticks = 360 s` (historical source; runtime equivalence to 1.3.8.3 pending)
- Base amplifier: `0`
- Effect cadence: custom `applyEffectTick` runs every tick while active (`shouldApplyEffectTickThisTick` always true); magnet radius scales with amplifier
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes. Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.

## Receita 1.3.6 / 1.3.8.3 (installed JAR)
`hexalia:small_cauldron`, recipe duration `4800`:
1. `hexalia:mandrake`
2. `hexalia:siren_paste`
3. `minecraft:iron_ingot`
4. `minecraft:redstone`

Result: `hexalia:brew_of_siphon`.

Recipe JSON present in `data/hexalia/recipe/brew_of_siphon_from_small_cauldron.json` (type `hexalia:small_cauldron`), extracted from installed JAR via `dump_all_jsons.py`. Also present in advancement file `data/hexalia/advancement/recipes/brewing/brew_of_siphon_from_small_cauldron.json`.

## Efeito diretamente comprovado no source (bytecode)
`SiphonEffect` extends `net.minecraft.world.effect.MobEffect`. Bytecode extracted via `javap -classpath <jar> -p -s -c net.astralya.hexalia.effect.custom.SiphonEffect` (saved in `scratch/siphon_javap_full.txt`, 138 lines).

### Constructor — `(MobEffectCategory, int, double)` — descriptor: `(Lnet/minecraft/world/effect/MobEffectCategory;ID)V`
- Delegates to `MobEffect.<init>(category, color)`; stores the `double` argument in `protected final double modifier` (field descriptor `D`, `putfield #21`). No other constructor behavior.
- Field `modifier` is written but **not read** by any method of this class (no `getfield modifier` outside constructor); the tick logic uses the `tick`/amplifier parameter instead.

### applyEffectTick(LivingEntity, int tick) — descriptor: `(Lnet/minecraft/world/entity/LivingEntity;I)Z`
- If entity is not a `Player` → returns `false` immediately (no effect on non‑players).
- If `Player.isCrouching() == true` → returns `false` (sneaking suppresses the effect).
- Otherwise:
  - `radius = HexaliaConfig.siphonRadius() + (double)tick` (`HexaliaConfig.siphonRadius():D`, `iload_2`, `i2d`, `dadd`).
  - `AABB = player.getBoundingBox().inflate(radius)`.
  - `List<ItemEntity> = level.getEntitiesOfClass(ItemEntity.class, AABB, predicate)` (predicate: `lambda$applyEffectTick$0`, always true).
  - For each ItemEntity:
    - If `player.getInventory().getFreeSlot() == -1` (inventory full) → `itemEntity.playerTouch(player)` and continue.
    - Else: `vec = player.getEyePosition().subtract(item.position)`; `amp2 = Math.min(tick + 1, 3)`; item Y set to `itemY + vec.y * 0.015 * amp2`; `item.setPos(itemX, newY, itemZ)`.
    - `item.setDeltaMovement(item.getDeltaMovement().scale(0.95).add(vec.normalize().scale(0.1 * amp2)))`.
    - Returns `true` (first affected item ends the scan with success).
- On client side (`level.isClientSide`) the Y correction path (`yOld`) still runs; movement set is unconditional.

### shouldApplyEffectTickThisTick(int, int) — descriptor: `(II)Z`
- Always returns `true` (`iconst_1; ireturn`). Effect ticks every tick while active.

### No other methods
No `adjustModifierAmount`, no field reads of `modifier` beyond constructor. Standard MobEffect color/tick base behavior applies otherwise.

## Parâmetros e fórmulas exatos
- Scope: Small Cauldron recipe, duration 4800 ticks (240 s).
- Full Moonweave: 7200 ticks (360 s) — pending installed-JAR equivalence.
- Base amplifier: `0`.
- Radius formula: `HexaliaConfig.siphonRadius() + amplifier` blocks; item lift `0.015 * min(amplifier+1, 3)`; horizontal pull `0.1 * min(amplifier+1, 3)`; movement damping `0.95`.
- Target: Player entities only; non‑Player entities return `false` (no item magnetism). Crouching players suppressed.
- Items: pulled toward player and auto‑picked up when inventory has a free slot; `playerTouch` when full.
- Ingredients: `hexalia:mandrake`, `hexalia:siren_paste`, `minecraft:iron_ingot`, `minecraft:redstone`.
- Output item: `hexalia:brew_of_siphon`.

## Registered attribute surface

The Siphon MobEffect registers `ATTACK_SPEED +0.4 ADD_VALUE`, confirmed by installed-JAR bytecode of `ModMobEffects` (effect `siphon`, constructor `SiphonEffect.(MobEffectCategory,int,double)` with `ldc2_w 0.4d` and `AttributeModifier.Operation.ADD_VALUE`).

This is directly present in the installed-JAR effect registration.

## Public-description/source mismatch

Hexalia localization/Grimoire describes Siphon as:

- increasing mining speed;
- attracting nearby items;
- increasing exhaustion while breaking/mining blocks.

The exact 1.3.8.3 installed-JAR source path audited here directly proves item attraction/pickup and the attack-speed modifier (`ModMobEffects` bytecode registers `ATTACK_SPEED amount=+0.4F ADD_VALUE`). No Siphon-specific break-speed handler or exhaustion mutation was located in the installed-JAR class set.

Therefore:

- item attraction/pickup: `SOURCE-CONFIRMED 1.3.8.3`;
- attack speed +0.4: `SOURCE-CONFIRMED 1.3.8.3`;
- mining-speed increase: `PUBLIC DESCRIPTION / IMPLEMENTATION PATH NOT LOCATED`;
- mining/block-break exhaustion: `PUBLIC DESCRIPTION / IMPLEMENTATION PATH NOT LOCATED`.

Runtime QA is required before the latter two are treated as active pack behavior.

## Deduplication / authority

Hexalia owns this prepared magnetism/item-siphon brew. Black Arcana must not:

- run a second item-attraction loop while Siphon is active;
- award Mastery every tick for attracted items;
- infer a mining action from item pickup;
- synthesize the documented-but-unlocated exhaustion/mining behavior.

Any future Black Arcana telekinesis/resource-collection mechanic needs distinct authority and bounded execution rather than cloning Siphon's continuous item field.

## Grafo técnico e consumidores
- Class: `net.astralya.hexalia.effect.custom.SiphonEffect` extends `net.minecraft.world.effect.MobEffect`.
- Constructor signature: `(MobEffectCategory, int, double)`.
- Methods: constructor; `applyEffectTick(LivingEntity, int):boolean`; `shouldApplyEffectTickThisTick(int, int):boolean`; `lambda$applyEffectTick$0(ItemEntity):boolean`.
- Descriptors: `(Lnet/minecraft/world/effect/MobEffectCategory;ID)V`; `(Lnet/minecraft/world/entity/LivingEntity;I)Z`; `(II)Z`; `(Lnet/minecraft/world/entity/item/ItemEntity;)Z`.
- Resources/tags: inputs listed above; outputs: item magnetism/collection around the Player each tick while active.
- Producer: recipe `data/hexalia/recipe/brew_of_siphon_from_small_cauldron.json` (type `hexalia:small_cauldron`).
- Consumers: Player entities subject to Small Cauldron consumption; non‑Player entities unaffected.

## Autoria, estado e persistência
- Owner/caster: Hexalia (provider owns item consumption, effect lifecycle via custom tick).
- Target: affected Player entity.
- NBT/componentes: `modifier:D` field stored in effect instance (written at construction, not consumed within this class).
- Lifecycle: standard MobEffect stack; custom pulse every tick while active; persists 4800 ticks per brew application.
- Divergence: JAR declares runtime metadata 1.3.5 vs installed 1.3.8.3 → drift flagged (fail-closed). Source pins 1.3.6→1.3.7 show attribute modifier changes; not re-verified against 1.3.8.3.

## Interoperabilidade e design de perks
- Item magnetism and custom tick are Hexalia‑owned. Black Arcana must not duplicate its siphon contract, convert each pulse into a spell cast/Mastery event, add a second siphon meter, or re‑settle healing/looting.
- If future integration attempts to give RPG Skill Tree authority over siphon, it would violate Black Arcana's authority over casting/spell domains/hazards/rituals/persistence; only real boundaries allowed.
- No `COOLDOWN` constant or `RESOURCE_LOCATION` field defined in this class; do not genericize cadence assumptions to other brews.

## Validação e pendências
Evidence (SHA‑exact):
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, SHA‑256 `223129bf0254ac40e3566451dcc62d9ac1e26e5edcf3837cd02b6c868762b60e`, size 3,250,067 bytes.
- Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6).
- Recipe JSON: `data/hexalia/recipe/brew_of_siphon_from_small_cauldron.json` (extracted via `dump_all_jsons.py`).
- Bytecode: `scratch/siphon_javap_full.txt` (138 lines) extracted via `javap -classpath <jar> -p -s -c net.astralya.hexalia.effect.custom.SiphonEffect`.
- Recipe entries found in JAR: `assets/hexalia/models/item/brew_of_siphon.json`, `assets/hexalia/textures/item/brew_of_siphon.png`, `assets/hexalia/textures/mob_effect/siphon.png`, `data/hexalia/advancement/recipes/brewing/brew_of_siphon_from_small_cauldron.json`, `data/hexalia/recipe/brew_of_siphon_from_small_cauldron.json`.

Reproducible commands:
```bash
# Verify JAR SHA-1 / SHA-256
Get-FileHash -Algorithm SHA256 "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\hexalia-1.3.8.3-1.21.1-neoforge.jar"

# List JAR contents for siphon
jar tf hexalia-1.3.8.3-1.21.1-neoforge.jar | findstr siphon

# Extract class signature (bytecode)
javap -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\hexalia-1.3.8.3-1.21.1-neoforge.jar" -p -s -c net.astralya.hexalia.effect.custom.SiphonEffect > scratch/siphon_javap_full.txt

# Dump all JSON recipes (already done; references above)
python scratch/dump_all_jsons.py   # writes to scratch/hexalia_json/data_hexalia_recipe/
```

**Status:** ⚠️ Partial / condicionado
- Contract level 2 partially confirmed: identity, recipe, ingredient list, custom `applyEffectTick` magnet logic (Player-only, crouch-suppressed, radius = siphonRadius + amplifier), `shouldApplyEffectTickThisTick` always true.
- Exact runtime path for installed 1.3.8.3 JAR equivalence to 1.3.6 source formulas → pending QA (drift flagged).
- `modifier` field written at construction; not consumed within this class → not promoted as behavioral parameter without call-site evidence.
- Installed JAR SHA‑1/256 drift from historical source pins → record as conditional; do not promote to ✅ until 1.3.8.3 runtime proof is demonstrable.