# Gaze 1.1.7.1

**Prova binária 2026-12-19:** [JAR exato com 27 identidades estáticas](EXACT-BINARY-SPELLS-1.1.7.1.md) (1 Iron's spell + 26 Spirit Rites), SHA-1 `a8cb3190bde157f78160ce65c202ce2d47fb2041`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`. **✅ 27/27 COUNTED_EXACT**. Casting, config, Spirit economy, progression, runtime QA ainda `NOT_TESTED`.

Status: `EXACT BINARY 1.1.7.1 CATALOG / 27 REGISTERED IDENTITIES / MALUM+IRONS SUBSTRATE REACHABILITY / COMPONENT #085 / CURRENT-HOST RUNTIME QA FAIL-CLOSED`

## Installed authority

- Current JAR: `gaze-1.1.7.1.jar`
- Mod id: `gaze`
- Runtime version: `1.1.7.1`
- Minecraft / loader: `1.21.1` / NeoForge
- Physical SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Physical SHA-256: `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- License: `All Rights Reserved`
- Provider class: `MIXED` (Iron's spell + Malum Spirit Rites)
- Required providers: Malum 1.8.2, Lodestone 1.8.2
- Optional provider: Iron's Spells 'n Spellbooks

The physical modlist remains authority for the installed JAR/version. An independent [binary audit](EXACT-BINARY-SPELLS-1.1.7.1.md) proves 27 static registrations in JAR 1.1.7.1. The public source remains a separate contract/baseline; neither source-to-JAR build equivalence nor deployed runtime is claimed.

## Exact official source checkpoint (pending)

The public source repository for Gaze is `Strawberry-Gaze/Gaze`. The exact 1.1.7.1 source commit is **pending upstream verification**. The 1.1.7.1 catalog is grounded in the physical JAR SHA-1 `a8cb3190bde157f78160ce65c202ce2d47fb2041`, not the public source.

## Fichas por spell/rite

As **27 identidades registradas** de Gaze 1.1.7.1 estão materializadas em [`SPELL-CARDS-1.1.7.1.md`](SPELL-CARDS-1.1.7.1.md) e nas fichas individuais em `irons/` e `spirit-rites/`. A pasta permanece corretamente marcada como **✅**, porque o inventário semântico está fechado; runtime QA continua separado e não rebaixa a catalogação.

## Provider role

Gaze is a Malum addon that also integrates with Iron's Spells 'n Spellbooks. It owns:
- 1 Iron's spell registration (`gaze:soulward_shield`, Ender school, LEGENDARY)
- 26 Malum Spirit Rite registrations across 7 families × 2 tiers, with corrupt variants for 6 families (Arcane has no corrupt variants)

Under the canonical taxonomy this is a `MIXED` provider.

The semantic inventory is closed in [EXACT-1.1.7.1-SPELL-INVENTORY.md](EXACT-1.1.7.1-SPELL-INVENTORY.md).

## Spirit Rite acquisition and reachability

Spirit Rites follow Malum's native progression system. The provider registers 26 rites via `DeferredRegister<SpiritRiteType>` and references them in its progression setup. Rites consume Spirit items (Eldritch, family-specific, Wicked for corrupt variants) and produce radial effects on `LivingEntity` targets within radius `(int)v - 1`.

Config gate: `Config.DISABLE_GAZE_RITES` (COMMON boolean, default `false`) suppresses registration of all 26 Spirit Rites when `true`. Deployed config value not verified → 26 rites remain `CONDITIONAL` for strict activation.

## Authority and deduplication

**Malum** remains authority for:
- Spirit Rite framework, registry, execution, Spirit cost economy
- Geas system, Spirit item definitions
- Particle/spirit visual systems

**Iron's Spells 'n Spellbooks** remains authority for:
- Spell registry, mana/cast lifecycle, cooldowns
- School system, Scroll Forge acquisition
- Entity/projectile settlement for Iron's spells

**Gaze** owns:
- The 27 provider-specific identities (1 spell + 26 rites)
- Spirit cost recipes per rite (JSON-declared, bytecode-verified)
- Effect payloads per rite family/tier/corrupt variant
- Provider progression references

**Black Arcana** must not create parallel authority for:
- the 27 provider spell/rite registrations
- Malum Spirit cost economy or Spirit item identities
- Iron's mana/cooldown/cast settlement for the Iron's spell
- Malum Spirit Rite execution framework
- provider projectiles, area entities or status effect payloads

A future Black Arcana integration must use a verified provider/host-native boundary and preserve one causal settlement. Black Arcana remains authority over Black Arcana casting, Arcane Danger, Corruption, Strain, persistence and `WorldEffectPolicy`.

## Current runtime ceiling

Source and **physical static binary registry identity** are closed; current-host runtime compatibility is still not.

- physical Malum: `1.8.2` (pack), `1.8.2` (source range)
- physical Lodestone: `1.8.2`
- physical Iron's: present in pack (version per modlist)
- physical NeoForge: `21.1.248`
- provider has client mixins for visual effects
- client boot, dedicated-server boot, mixin application, provider progression and representative execution of all 27 identities remain direct QA work.

Dependency ranges or version-label equality are not a runtime PASS.

## Clean-room boundary

The upstream is All Rights Reserved. Black Arcana retains only factual identities, physical SHA-1/SHA-256, registry/count/type relationships, narrow acquisition relationships and interoperability risk facts. No upstream implementation bodies, assets, localization prose, models, sounds or creative text are copied or adapted.