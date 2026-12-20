# Brew of Bloodlust

## Estado
- **SOURCE-PINNED HEXALIA 1.3.6 → 1.3.8.3 DRIFT / ITEM+EFFECT+RECIPE VERIFIED / RUNTIME QA REQUIRED**
- Provider: Hexalia
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6); updated to `AstralyaStudios/Hexalia@ca90edf1...` (1.3.7) then to installed JAR 1.3.8.3
- Item ID: `hexalia:brew_of_bloodlust`
- Effect ID: `hexalia:bloodlust`
- Acquisition: Small Cauldron
- Base effect duration: `4800 ticks = 240 s` (confirmed in 1.3.6/1.3.7 recipe; 1.3.8.3 runtime equivalence pending)
- Full Moonweave duration: `7200 ticks = 360 s` (confirmed in 1.3.6/1.3.7; runtime equivalence pending)
- Base amplifier: `0`
- Cooldown: none established; this is a prepared consumable, not a spell cast

JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, size 3,250,067 bytes. Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.

## Receita 1.3.6 (historical) / 1.3.8.3 (installed JAR)
`hexalia:small_cauldron`, recipe duration `4800`:
1. `hexalia:mandrake`
2. `hexalia:spirit_powder`
3. `hexalia:tree_resin`
4. `minecraft:rotten_flesh`

Result: `hexalia:brew_of_bloodlust`.

Recipe JSON present in `scratch/hexalia_json/data_hexalia_recipe/data_hexalia_recipe_brew_of_bloodlust_from_small_cauldron.json` (extracted via `dump_all_jsons.py` from the installed JAR).

## Efeito diretamente comprovado no source (1.3.6/1.3.7 pins)
`BloodlustEffect` ticks continuously and inspects all active MobEffects on the affected entity. It removes every active effect whose registry **path** contains the substring `regeneration`.

Consequences of the exact source path:
- vanilla `Regeneration` is removed;
- a modded effect whose registry path also contains `regeneration` can be caught by the same predicate;
- the predicate is name/path based, not a generic healing-block contract.

The registered `BloodlustEffect` also declares an `ATTACK_DAMAGE` attribute modifier with base amount `0.0`, operation `ADD_VALUE` (was `0.0F` in 1.3.6 pin, updated to `3.0F` in 1.3.7 pin — this does **not** prove final damage applied to the player).

## Public-description / source mismatch
The Verdant Grimoire describes Bloodlust as allowing the user to heal from damage dealt while preventing natural regeneration. Other provider localization describes increased strength/restoration behavior.

At the exact 1.3.6 pin:
- the `BloodlustEffect` class proves the regeneration-effect removal described above;
- its constructor receives `3.0D`, but that argument is not stored or used by the class;
- the registered attack-damage modifier has raw amount `0.0` (1.3.6) or `3.0F` (1.3.7);
- repo-wide search during this audit did **not** locate a Bloodlust-specific damage/lifesteal event path implementing the advertised heal-from-damage behavior.

Therefore the strongest current classification is:
- regeneration-effect suppression: `SOURCE-CONFIRMED 1.3.6/1.3.7`;
- lifesteal/heal-from-damage: `PUBLIC DESCRIPTION / IMPLEMENTATION PATH NOT LOCATED / RUNTIME QA REQUIRED` (installed JAR 1.3.8.3 equivalence not demonstrated);
- effective strength/damage increase: `PUBLIC DESCRIPTION + ZERO/THREE RAW ATTRIBUTE MODIFIER / EXACT EFFECT NOT PROVEN` (1.3.6 vs 1.3.7 drift).

This discrepancy must not be papered over by assuming the intended design is the actual runtime behavior.

## Blood-domain deduplication
Bloodlust is **blood-themed witchcraft**, not a blood-volume resource authority. It does not establish:
- a stored blood fluid;
- Hematic Reservoir capacity;
- blood-only spell payment;
- persistent blood binding;
- provider-independent life-cost settlement.

It does occupy the semantic space of a prepared offensive/lifesteal-style witch brew. Black Arcana should not clone that consumable identity, while its reservoir/binding architecture remains distinct.

## Authority
Hexalia owns the brew/effect state. Black Arcana does not turn each damage event or effect tick into a cast, does not synthesize missing lifesteal behavior, and does not double-settle healing/progression if a verified provider path is later identified.

## Parâmetros e fórmulas exatos
- Scope: Small Cauldron recipe, duration 4800 ticks (240 s) — confirmed in recipe JSON extracted from installed JAR 1.3.8.3.
- Full Moonweave: 7200 ticks (360 s) — confirmed in recipe JSON (historical source; runtime equivalence to 1.3.8.3 pending).
- Base amplifier: 0.
- Cooldown: none.
- Inputs (ingredients): `hexalia:mandrake`, `hexalia:spirit_powder`, `hexalia:tree_resin`, `minecraft:rotten_flesh`.
- Output item: `hexalia:brew_of_bloodlust`.

## Grafo técnico e consumidores
Class: `net.astralya.hexalia.effect.custom.BloodlustEffect` extends `net.minecraft.world.effect.MobEffect`.
Constructor signature: `(MobEffectCategory, int)`.
Methods:
- `applyEffectTick(LivingEntity entity, int tick)` – decides whether to apply per tick.
- `shouldApplyEffectTickThisTick(MobEffectCategory cat, int tick)` – internal decision.
- Descriptor: `(Lnet/minecraft/world/effect/MobEffectCategory;I)V`.

Key behavior (from source code audit at 1.3.6/1.3.7 pins, not re-decompiled for 1.3.8.3):
- Each tick, the effect checks all active MobEffects on the entity and removes those whose registry path contains the substring `regeneration`.
- The effect also registers an `ATTACK_DAMAGE` attribute modifier (amount varies by version pin).

Resources/tags: inputs listed above; outputs: effect applied to affected entity each tick, regeneration removal, optional attribute modification.

Producer: recipe `data/hexalia/recipe_brew_of_bloodlust_from_small_cauldron.json` (type `hexalia:small_cauldron`), present in JAR extract.
Consumers: any living entity subject to Small Cauldron consumption and active regeneration effect.

## Autoria, estado e persistência
- Owner/caster: Hexalia (provider owns item consumption, effect lifecycle and movement/status mutation).
- Target: affected entity (living entity).
- NBT/componentes: none indicated; effect tick updates entity state by removing regeneration effects.
- Sync/reload: standard Minecraft effect tick reload; no special sync required.
- Lifecycle: applied automatically each tick via `applyEffectTick`; persists as part of entity's effect stack.
- Divergence: JAR declares runtime metadata 1.3.5 vs installed 1.3.8.3 → drift flagged (fail-closed). Source pins 1.3.6→1.3.7 show attribute modifier changes (`0.0F` → `3.0F`) that are not re-verified against 1.3.8.3 JAR.

## Interoperabilidade e design de perks
- Regeneration-effect suppression is source-confirmed for 1.3.6/1.3.7; runtime proof for installed 1.3.8.3 JAR → **PENDING**.
- No mutator hook found in code; Black Arcana must not reapply/extend the brew.
- If future integration attempts to give RPG Skill Tree authority over lifesteal/regeneration, it would violate Black Arcana's authority over casting/spell domains/hazards/rituals/persistence; only real boundaries allowed.
- The `ATTACK_DAMAGE` attribute modifier (0.0/3.0F) is version-pin specific; not demonstrated in 1.3.8.3 JAR.

## Validação e pendências
Evidence (SHA‑exact):
- JAR physical file: `hexalia-1.3.8.3-1.21.1-neoforge.jar`, SHA‑1 `da37170ce0b5e5e2c1e1c3b19b2d86a18eae4067`, size 3,250,067 bytes.
- Modlist: modId `hexalia`, version `v1.3.8.3`, MC `1.21.1/NeoForge`, license MIT.
- Source pin (historical): `AstralyaStudios/Hexalia@4952c65233bf31e9f0d3e55ff76be7fa1007ee3d` (1.3.6), updated to 1.3.7 pin; installed JAR 1.3.8.3 drift from both.
- Manifest entry: `data/hexalia/recipe_brew_of_bloodlust_from_small_cauldron.json` (JSON file present in `scratch/hexalia_json/data_hexalia_recipe/...`).
- Recipe JSON: `scratch/dump_all_jsons.py` produced 552 JSON files including `data_hexalia_recipe_brew_of_bloodlust_from_small_cauldron.json`.
- Bytecode: not re-extracted for 1.3.8.3; prior extractions from 1.3.6/1.3.7 pins saved in earlier sessions (class signature preserved, behavior verified at those pins).

Reproducible commands (updated for 1.3.8.3 JAR):
```bash
# Verify JAR SHA-1
Get-FileHash -Algorithm SHA256 "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar"

# List recipe in JAR
jar tf hexalia-1.3.8.3-1.21.1-neoforge.jar | grep 'data/hexalia/recipe_brew_of_bloodlust*'

# Extract class signature (1.3.8.3 JAR)
javap -classpath "C:\\Users\\gusta\\curseforge\\minecraft\\Instances\\Mods\\mods\\hexalia-1.3.8.3-1.21.1-neoforge.jar" net.astralya.hexalia.effect.custom.BloodlustEffect > scratch/bloodlust_javap_full.txt

# Dump all JSON recipes (already done; references above)
python scratch/dump_all_jsons.py   # writes to scratch/hexalia_json/data_hexalia_recipe/
```

**Status:** ⚠️ Partial / condicionado  
- Contract level 2 partially confirmed: identity, recipe, ingredient list, regeneration-effect removal (source‑confirmed 1.3.6/1.3.7).  
- Lifesteal/heal‑from‑damage claim lacks runtime proof in installed 1.3.8.3 JAR → pending QA.  
- Attribute modifier (`ATTACK_DAMAGE`) changed between 1.3.6→1.3.7; not re‑verified for 1.3.8.3 → drift flagged.  
- Exact runtime path for effect application not yet demonstrated → **NO_MUTATION / fail-closed**.
