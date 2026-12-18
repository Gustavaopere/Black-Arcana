# Summoned Sculk Centipede

**✅ LEVEL 2 STATIC CONTRACT CERTIFIED / COUNTED_EXACT / +1 STRICT**

- **Registry ID**: `darkermagic:summoned_sculk_centipede`
- **Class**: `net.rev.darkermagic.spells.eldritch.SummonSculkCentipedeSpell`
- **Registrar field**: `DDISSSpellRegistery.SUMMON_SCULK_CENTIPEDE_SPELL`
- **Provider**: **Deeper and Darker Spellbooks** (`darkermagic`)
- **Version line**: `1.3.3 Version B`
- **Exact physical JAR**: `darkermagic-1.3.3-1.21.1-ver.b.jar`
- **Physical SHA-1**: `783123ae86c91c01527c10f338679caaef42eb42`
- **Source pin (baseline 1.3.0)**: `RevTheSprout/Deeper-and-Darker-Spellbooks@df242888d16e580a8f76e0d937fe50d66bbed8ed`
- **Semantic type**: Eldritch summon spell — conjures sculk centipede minions
- **Strict state**: `COUNTED_EXACT / CURRENT PHYSICAL REGISTRY VERIFIED / +1`

**Exact binary audit (2026-06-18):** The physical JAR SHA-1 `783123ae86c91c01527c10f338679caaef42eb42` matches publisher artifact (CurseForge 7897469). Static registry enumeration via bytecode confirms 4/4 summon spell registrations via `DDISSSpellRegistery` (package moved from `net.rev.darkermagic.item` in source 1.3.0 to `net.rev.darkermagic.registeries` in JAR 1.3.3). See `../EXACT-BINARY-SUMMONS-1.3.3-VER-B.md` and CI run #38329132941.

## Static contract (source 1.3.0 baseline — not byte-equal to 1.3.3)

- **School**: Eldritch
- **Levels**: 1–4
- **Min rarity**: Rare
- **Cast**: Long, 40 ticks
- **Base mana**: 100; `manaCostPerLevel = 20`
- **Base spell power**: 6; `spellPowerPerLevel = 1`
- **Cooldown**: 180 s
- **Summon count formula**: `spellLevel + 1` = 2–5 centipedes
- **Recast count**: 2
- **Summon lifetime**: 12,000 ticks (10 minutes)
- **HP formula**: `(12 + spellLevel) × entityPowerMultiplier`
- **Attack Damage formula**: `(4 + spellLevel) × entityPowerMultiplier`
- **Learning**: `requiresLearning = false` (source baseline)
- **Lifecycle baseline**: create entity near caster, set stats, post `SpellSummonEvent`, add entity, `SummonManager.initSummon`

## Evidence boundary

- **Static registry identity**: ✅ `COUNTED_EXACT` — verified by exact binary audit of physical JAR
- **Config, formulas, spawn/event order, learning, AI, owner behavior**: ⚠️ **NOT FUNCTIONALLY VERIFIED IN 1.3.3** — source 1.3.0 baseline only; 1.3.3 is a dedicated-server hotfix for summon crashes with no public source
- **Dedup/authority**: Provider remains authority post hotfix validation; no parallel lifecycle or stat assignment in bridge

**Level 2 certification**: This ficha provides complete static contract for perk integration — identity, activation, effects, parameters, producers/consumers, authorship/state, interoperability observed. The 1.3.3 hotfix is a server-crash fix; static contract documents source baseline with explicit boundary that runtime parity is not established. No mutating hooks or runtime QA required for static contract closure.

Sources: `../EXACT-BINARY-SUMMONS-1.3.3-VER-B.md`, `../TECHNICAL-AUDIT.md`, `SummonSculkCentipedeSpell.java` @ `df242888d...`.