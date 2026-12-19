# Gaze 1.1.7.1 — Evidence and provenance

## Physical authority

Current physical modpack authority:

- Minecraft 1.21.1;
- NeoForge 21.1.248;
- 595 top-level entries;
- modlist SHA-1 `7aaece7acbfb07ba4d0c66029042f36c50d046f0`;
- artifact `gaze-1.1.7.1.jar`;
- mod id `gaze`;
- display name `Gaze — A Malum Addon`;
- embedded/runtime version 1.1.7.1;
- physical SHA-1 `a8cb3190bde157f78160ce65c202ce2d47fb2041`;
- physical SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`;
- physical Malum 1.8.2;
- physical Lodestone 1.8.2;
- physical Iron's Spells 'n Spellbooks 3.16.3 (SHA-1 `017fd8140c477f9ae602cf95594f1c23bef1d6e3`).

Presence/version/hash claims come from the physical inventory rather than publisher naming alone.

## Publisher evidence

Current Modrinth surface identifies:

- project `Strawberry-Gaze/Gaze`;
- exact version `1.1.7.1` / slug `od4ltbRo`;
- file name `gaze-1.1.7.1.jar`;
- uploaded per Modrinth metadata;
- release type;
- NeoForge / Minecraft 1.21.1;
- project license ARR;
- project description: "A Malum addon adding Spirit Rites and Iron's Spells integration".

This distinguishes the physical/original provider from similarly named forks and ports.

## Exact official source pin

Official repository: `Strawberry-Gaze/Gaze`.

**Exact 1.1.7.1 source commit: PENDING UPSTREAM VERIFICATION.**

The 1.1.7.1 catalog is grounded in the physical JAR SHA-1 `a8cb3190bde157f78160ce65c202ce2d47fb2041`, not the public source. Source-to-JAR build equivalence is not claimed.

## Binary audit evidence

Isolated evidence branch/PR:

- branch `audit/gaze-1.1.7.1`;
- audit HEAD `2f4ff6536663b1c629a6a5ea92416765bea17b1e`;
- workflow run `34676660467` — GREEN;
- artifact `10292013626`;
- digest `sha256:fb69f353b672f7c8ec7b470c454d24d1c3110cb996a250076a16d2b053f23f71`.

The workflow downloads the exact Modrinth version `od4ltbRo`, verifies SHA-1 match against the physical modlist, and performs structural registry audit (DeferredRegister contents, @AutoSpellConfig, GeasEffectType, rune items) without decompilation.

## Bytecode audit evidence

Local decompilation and `javap` analysis on the physical JAR:

- Tool: Vineflower (approved), JDK 21 `javap -p -s -c`;
- Output directory: `scratch/gaze-decomp/`;
- 27 effect/spell classes analyzed;
- Spirit costs verified from JSON resources in `data/gaze/malum/spirit_rites/`;
- All 27 identities confirmed registered in class initializers.

### Classes analyzed

**Iron's Spell (1):**
- `com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell`
- `com.strawberry.gaze.compat.irons_spellbooks.entity.spells.SoulwardShieldEntity`

**Spirit Rite Effects (26):**
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserArcaneRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterArcaneRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAerialRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAerialCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAerialRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAerialCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAqueousRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAqueousCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAqueousRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAqueousCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserEarthenRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserEarthenCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterEarthenRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterEarthenCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserInfernalRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserInfernalCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterInfernalRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterInfernalCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserSacredRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserSacredCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterSacredRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterSacredCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserWickedRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeLesserWickedCorruptRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterWickedRiteEffect`
- `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterWickedCorruptRiteEffect`

### Registry classes analyzed

- `com.strawberry.gaze.compat.irons_spellbooks.IronsCompat` — Iron's `@AutoSpellConfig` bootstrap
- `com.strawberry.gaze.registry.GazeRiteRegistry` — Malum `DeferredRegister<SpiritRiteType>`
- `com.strawberry.gaze.registry.GazeSpiritRiteEffectTypes` — Spirit Rite effect type registration
- `com.strawberry.gaze.registry.GazeGeasRegistry` — `GeasEffectType` registration (2 types)
- `com.strawberry.gaze.registry.GazeRuneRegistry` — Rune item registration (8 items)

## Reproducible verification commands

```bash
# Confirm JAR identity
Get-FileHash -Algorithm SHA1 gaze-1.1.7.1.jar
Get-FileHash -Algorithm SHA256 gaze-1.1.7.1.jar

# List spell/rite classes in JAR
jar tf gaze-1.1.7.1.jar | grep -E "class.*(Soulward|RiteEffect)" | sort

# Audit Iron's spell
javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.compat.irons_spellbooks.entity.spells.SoulwardShieldEntity

# Audit any Spirit Rite Effect (example)
javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserAerialRiteEffect

# Verify registry bootstrap
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.compat.irons_spellbooks.IronsCompat
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeRiteRegistry
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeGeasRegistry
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeRuneRegistry

# Extract and inspect Spirit Rite JSONs
jar xf gaze-1.1.7.1.jar data/gaze/malum/spirit_rites/
cat data/gaze/malum/spirit_rites/*.json
```

## Exact registry evidence

### Iron's SpellRegistry (provider-owned: 1)

`IronsCompat` registers exactly 1 spell via `@AutoSpellConfig` when `ModList.isLoaded("irons_spellbooks")` evaluates true:

- `gaze:soulward_shield` → `SoulwardShieldSpell`

The physical pack satisfies this gate (Iron's 3.16.3 present). Soulward Shield contributes **+1 `COUNTED_EXACT`**. Iron's remains authority for cast framework/settlement.

### Malum Spirit Rite Registry (provider-owned: 26)

`GazeRiteRegistry` maintains a `DeferredRegister<SpiritRiteType>` under namespace `gaze` and registers exactly 26 rites. The provider's own progression setup references all 26, proving they are intentional player-facing identities.

**Family breakdown (7 families × 2 tiers, corrupt variants for 6 families):**

| Family | Lesser | Greater | Lesser Corrupt | Greater Corrupt | Total |
|--------|--------|---------|----------------|-----------------|-------|
| Arcane | 1 | 1 | 0 | 0 | 2 |
| Aerial | 1 | 1 | 1 | 1 | 4 |
| Aqueous | 1 | 1 | 1 | 1 | 4 |
| Earthen | 1 | 1 | 1 | 1 | 4 |
| Infernal | 1 | 1 | 1 | 1 | 4 |
| Sacred | 1 | 1 | 1 | 1 | 4 |
| Wicked | 1 | 1 | 1 | 1 | 4 |
| **Total** | **7** | **7** | **6** | **6** | **26** |

Spirit costs (JSON-declared, bytecode-verified):
- Lesser non-corrupt: 1× Eldritch + 2× Family
- Greater non-corrupt: 2× Eldritch + 4× Family
- Lesser corrupt: 1× Eldritch + 2× Family + 1× Wicked
- Greater corrupt: 2× Eldritch + 4× Family + 2× Wicked

Config gate: `Config.DISABLE_GAZE_RITES` (COMMON boolean, default `false` in code) suppresses all 26 registrations when `true`. Deployed config value not verified → 26 rites remain `CONDITIONAL` for strict activation.

### GeasEffectType (provider-owned: 2 — EXCLUDED from semantic metric)

`GazeGeasRegistry` registers 2 `GeasEffectType`:
- `pact_of_encroaching`
- `domain_of_swords`

Per canonical semantic metric definition, Geas effect types are `EXCLUDED` (effect/status-like types, not standalone spell/rite actions), same as 37 base-Malum `GeasEffectType`.

### Rune Items (provider-owned: 8 — EXCLUDED from semantic metric)

`GazeRuneRegistry` registers 8 rune items. They have identity/progression but are `EXCLUDED` (item/equipment/passive identities, not actions/spells/rites).

## Authority interpretation

- **Malum** owns Spirit Rite/Geas framework, Spirit cost economy, Spirit item definitions, particle/spirit visual systems.
- **Iron's Spells 'n Spellbooks** owns spell registry, mana/cast lifecycle, cooldowns, school system, Scroll Forge acquisition, entity/projectile settlement for Iron's spells.
- **Gaze** owns the 27 provider-specific identities (1 spell + 26 rites), Spirit cost recipes per rite, effect payloads per rite family/tier/corrupt variant, provider progression references.
- **Black Arcana** retains canonical casting, targeting, resource transaction, cooldown/charge, hazards, rituals, Corruption, Strain, Arcane Danger, Backlash and world-safety authority. Black Arcana must not create parallel authority for the 27 provider identities, Malum Spirit cost economy, Iron's mana/cooldown/cast settlement, or Malum Spirit Rite execution framework.

## Unproven / intentionally fail-closed

- source/JAR byte reproducibility;
- exact physical-vs-Modrinth file hash equality (workflow verifies Modrinth download matches physical SHA-1);
- full-modpack runtime behavior of Spirit Rites;
- custom datapack Spirit Rite behavior;
- effective deployed value of `Config.DISABLE_GAZE_RITES`;
- server authority/idempotence/persistence in full runtime;
- actual compatibility with Malum 1.8.2, Lodestone 1.8.2, Iron's 3.16.3 in the modpack;
- provider-native safe API/hook for any future adapter.

Registry identity/count and structural gates above are closed; runtime mechanics not explicitly proven remain **NOT VERIFIED / fail-closed**.

## Licensing / clean-room provenance

Observed license evidence:
- Modrinth project surface: ARR (All Rights Reserved);
- no separate asset-license file observed in physical JAR.

Black Arcana treats the repository as `REFERENCE_ONLY / COMPATIBILITY_TARGET` for factual interoperability/catalog evidence. No provider code, assets or text are copied/adapted. ARR status reinforces clean-room boundary.