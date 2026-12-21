# Brew of Arachnid Grace

## Estado
- **SOURCE-PINNED HEXALIA 1.3.6 / ITEM+EFFECT+RECIPE VERIFIED / INSTALLED-RUNTIME EQUIVALENCE PENDING**
- Provider: Hexalia
- Source pin: `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d`
- Item ID: `hexalia:brew_of_arachnid_grace`
- Effect ID: `hexalia:arachnid_grace`
- Acquisition: Small Cauldron
- Base effect duration: `4800 ticks = 240 s`
- Full Moonweave duration: `7200 ticks = 360 s`
- Base amplifier: `0`
- Cooldown: none established; this is a prepared consumable, not a spell cast

## Receita 1.3.6
- `hexalia:small_cauldron`, recipe duration `4800`:
  1. `minecraft:spider_eye`
  2. `hexalia:ghost_powder`
  3. `minecraft:black_dye`
  4. `minecraft:string`

Result: `hexalia:brew_of_arachnid_grace`.

## Efeito diretamente comprovado no source
- `ArachnidGraceEffect` executes every effect tick.

### Wall climbing
When the affected entity has a horizontal collision and is **not crouching**:
- the current horizontal velocity is preserved as the basis;
- vertical velocity is set to `0.2`;
- the resulting vector is scaled by `0.96`.

This is the direct wall-climb mechanic of the effect.

### Poison removal
If vanilla `Poison` is active, the effect removes it.
This source path proves active poison cleansing while Arachnid Grace is ticking; it should not be generalized into immunity to arbitrary poison-like mod effects.

### Water/rain/bubble drawback
When the entity is in water, rain or a bubble column, Arachnid Grace applies vanilla `Weakness`:
- duration: `40 ticks`;
- amplifier: `0`.
The effect re-evaluates this every tick.

## Public-description delta
Hexalia's player-facing description attributes **cobweb immunity** to Arachnid Grace. A repo-wide audit at the exact 1.3.6 pin did not locate an additional Arachnid Grace implementation path that proves that behavior; the effect class itself does not implement cobweb handling.
Therefore:
- `COBWEB IMMUNITY = PUBLIC DESCRIPTION / SOURCE PATH NOT LOCATED / RUNTIME QA REQUIRED`.
Do not promote it to an integration contract until the exact runtime path is demonstrated.

## Black Arcana deduplication
Hexalia already owns the preparation-based witchcraft capability for:
- wall climbing;
- active Poison cleansing;
- environmental water/rain drawback;
- publicly claimed cobweb traversal/protection, pending runtime proof.

Black Arcana must not add a generic witch brew or spell whose identity is merely this package under another name. Any future traversal magic must have a distinct causal/resource/gameplay contract.

## Authority
Hexalia owns item consumption, effect lifecycle and movement/status mutation. Black Arcana must not reapply, settle or extend the brew through its cast pipeline. RPG/Black Arcana progress should only observe a discrete provider action when a safe causal boundary exists; effect ticks are not repeated casts or mastery events.

## Parâmetros e fórmulas exatos
- Scope: Small Cauldron recipe, duration 4800 ticks (240 s).
- Full Moonweave: 7200 ticks (360 s).
- Base amplifier: 0.
- Cooldown: none.
- Inputs (ingredients): `minecraft:spider_eye`, `hexalia:ghost_powder`, `minecraft:black_dye`, `minecraft:string`.
- Output item: `hexalia:brew_of_arachnid_grace`.

## Grafo técnico e consumidores
Class: `net.astralya.hexalia.effect.custom.ArachnidGraceEffect` extends `net.minecraft.world.effect.MobEffect`.
Constructor signature: `(MobEffectCategory, int)`.
Methods:
- `applyEffectTick(LivingEntity entity, int tick)` – decides whether to apply.
- `shouldApplyEffectTickThisTick(MobEffectCategory cat, int tick)` – internal decision.
- Descriptor: `(Lnet/minecraft/world/effect/MobEffectCategory;I)V`.

Key bytecode (from `javap -classpath <jar> net.astralya.hexalia.effect.custom.ArachnidGraceEffect -p -s -c`):
  - Lines ~15–20: reads `entity.horizontalCollision.Z`, `entity.isCrouching()`, computes new vertical velocity `0.2 * 0.96`.
  - Lines ~12–13: calls super init with category and tick count.
Resources/tags: inputs listed above; outputs: effect applied to affected entity each tick.

Producer: recipe `data/hexalia/recipe_brew_of_arachnid_grace_from_small_cauldron.json` (type `hexalia:small_cauldron`).
Consumers: any living entity subject to horizontal collision & non‑crouch condition (wall climb), poison removal, water/rain/bubble weakness.

## Autoria, estado e persistência
- Owner/caster: Hexalia (provider owns item consumption, effect lifecycle and movement/status mutation).
- Target: affected entity (living entity).
- NBT/componentes: none indicated; effect tick updates entity state.
- Sync/reload: standard Minecraft effect tick reload; no special sync required.
- Lifecycle: applied automatically each tick via `applyEffectTick`; persists as part of entity's effect stack.
- Divergence: JAR declares runtime metadata 1.3.5 vs installed 1.3.8.3 → drift flagged (fail-closed).

## Interoperabilidade e design de perks
- Potential cobweb traversal/protection is publicly claimed but runtime proof missing → **PENDING**.
- No mutator hook found in code; Black Arcana must not reapply/extend the brew.
- Distinguish this effect from Hexalia's own witchcraft preparations; maintain distinct causal boundary.
- If future integration attempts to give RPG Skill Tree authority, it would violate Black Arcana's authority over casting/spell domains/hazards/rituals/persistence; only real boundaries allowed.

## Validação e pendências
Evidence (SHA‑exact):
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, size 3,250,067 bytes.
- Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.
- Source pin: `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d`.
- Manifest entry: `data/hexalia/recipe_brew_of_arachnid_grace_from_small_cauldron.json` (JSON file present in `scratch/hexalia_json/data_hexalia_recipe/...`).
- Bytecode: `scratch/arachnid_javap_full.txt` (78 lines) extracted via `javap -classpath <jar> -p -s -c net.astralya.hexalia.effect.custom.ArachnidGraceEffect`.
- Recipe JSON: `scratch/dump_all_jsons.py` produced 552 JSON files including `data_hexalia_recipe_brew_of_arachnid_grace_from_small_cauldron.json`.

Reproducible commands:
```bash
# List JAR contents
jar tf hexalia-1.3.8.3-1.21.1-neoforge.jar | grep 'data/hexalia/recipe_brew_of_arachnid_grace*'

# Extract class signature
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" net.astralya.hexalia.effect.custom.ArachnidGraceEffect > scratch/arachnid_javap_full.txt

# Dump all JSON recipes
python scratch/dump_all_jsons.py   # writes to scratch/hexalia_json/data_hexalia_recipe/

# Verify SHA-1 hash
Get-FileHash -Algorithm SHA256 "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar"
```

**Status:** ⚠️ Partial / condicionado  
- Contract level 2 partially confirmed: identity, effect tick logic, recipe, input/output, producer.  
- Cobweb immunity claim lacks runtime proof → pending QA.  
- Exact runtime path for effect application not yet demonstrated → **NO_MUTATION / fail-closed**.
