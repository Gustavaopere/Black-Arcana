# IronSable — drift note (installed 1.3.0 vs catalog 1.2.0)

Status: `VERSION DRIFT (installed 1.3.0 vs catalog 1.2.0) / 7-SPELL ROSTER STRUCTURALLY UNCHANGED / SEMANTIC CLOSURE PRESERVED AS DOCUMENTARY FOR 1.2.0 / CURRENT PHYSICAL IDENTITY NOT RE-VERIFIED / NOT RE-CERTIFIED / FAIL-CLOSED`

## Installed physical authority (local modpack, this pass — 2026-12-19)

- Installed JAR: `ironsable-1.3.0.jar`, size `274.437` bytes, physical SHA-1 `319dbc28fd5ffc2c29b8e2e79c701e43a23bbd53`;
- `jar tf` structural inventory: `160` entries, `99` top-level classes, `META-INF/neoforge.mods.toml` (NeoForge), one mixin config `ironsable.mixins.json`;
- all **7 provider-owned spell implementation classes** are present in the installed 1.3.0 JAR, unchanged at the class-name level:
  - `com/ironsable/spells/DownburstSpell.class` — `ironsable:downburst`
  - `com/ironsable/spells/ElasticTetherSpell.class` — `ironsable:elastic_tether`
  - `com/ironsable/spells/GyroscopicSpinSpell.class` — `ironsable:gyroscopic_spin`
  - `com/ironsable/spells/KineticBarrierSpell.class` — `ironsable:kinetic_barrier`
  - `com/ironsable/spells/MaelstromSpell.class` — `ironsable:maelstrom`
  - `com/ironsable/spells/StasisLockSpell.class` — `ironsable:stasis_lock`
  - `com/ironsable/spells/TempestsGraspSpell.class` — `ironsable:tempests_grasp`
- a sibling addon `ironsable-wind-1.0.0.jar` (24.366 B, SHA-1 `c09c73a83deaf6439f2d33652898eb610dbfa4f3`) is also installed; it is **not** this provider's cataloged artifact and is not assessed here.
- structural evidence kept at `scratch/ironsable_130.txt` (session scratch, not versioned).

## Drift from prior catalog (1.2.0)

- Prior catalog pin: installed `1.2.0` (`ironsable-1.2.0.jar`, CurseForge file `8598255`, 130.973 B, physical SHA-1 `6ea9ce03144ec741a1e8d322f06985366d9ecc9e`), with the **7/7 exact-binary closure** (`EXACT-BINARY-SPELLS-1.2.0.md`) — see "Prova binária mais recente (2026-10-13)" below.
- Installed identity is now `1.3.0` — version/hash drift, so the 1.2.0 exact-binary closure is **not** re-certified against the installed 1.3.0 artifact (fail-closed protocol, same as providers 102/104/105/106/107).
- Structural observation only (no decompilation): the installed 1.3.0 JAR still carries the **same 7 spell-class identities**; no spell class added or removed at the class-name level. In-class behavioral differences (levels, mana, cooldown, formulas, school routing, physics API) between 1.2.0 and 1.3.0 are **not** assessed in this drift pass.
- The existing ✅ 7/7 closure remains valid **only for the 1.2.0 artifact**; the current physical 1.3.0 identity is **NOT re-verified / NÃO revalidado**.

## Prior 1.2.0 catalog (kept below as historical; current physical identity not re-verified)

# IronSable — provider catalog

**✅ Prova binária mais recente (2026-10-13):** [dossiê 7/7 IDs próprios](EXACT-BINARY-SPELLS-1.2.0.md), [Java 21 #38408009738](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38408009738) SUCCESS, JAR CurseForge 8598255 **130973 bytes**, SHA-1 físico/publicador `6ea9ce03144ec741a1e8d322f06985366d9ecc9e`. `COUNTED_EXACT` para os **7 registros estáticos**, dez overlays seguem separados e sem incremento, **+0** raízes, campanha **16/39 exact / 23/39 pending**, mínimos **1857/1855**. Escolas das quatro fichas anteriormente indeterminadas comprovadas: Gyroscopic Spin Lightning, Stasis Lock Ender, Kinetic Barrier Evocation, Elastic Tether Ender; três Wind condicionais com fallback Evocation. Runtimes Sable/Iron's, física, configs e Survival ⚠️. O estado `RELEASE-PINNED/JAR BYTECODE QA PENDING` abaixo é checkpoint histórico superado para registry/ID, **não** para gameplay.


## Installed identity

- Mod ID: `ironsable`
- Installed JAR: `ironsable-1.2.0.jar`
- Runtime: `1.2.0`
- Minecraft: `1.21.1`
- Loader: NeoForge
- CurseForge project: `1625528`
- Exact installed release: file `8598255`, `ironsable-1.2.0.jar`, published 2026-08-07.
- Required systems: Iron's Spells 'n Spellbooks + Sable.
- Current pack also contains Wind's Spellbooks `1.0.5`.

## Audit state

`RELEASE-PINNED 1.2.0 / RUNTIME REGISTRY 7/7 OBSERVED / SEMANTIC CATALOG 7/7 COMPLETE / JAR BYTECODE QA PENDING`

The public project page states that IronSable 1.2.0 adds **7 new spells** and physicalizes **10 existing Iron's spells**. Historical runtime logs from this pack independently expose all seven `ironsable:*` spell IDs. The linked public GitHub repository contains issue templates and a README but no mod source tree, so this provider is **not source-pinned**. Exact bytecode/API signatures remain unverified until the installed JAR can be extracted.

## Seven IronSable-owned spells

Because Wind's Spellbooks `1.0.5` is installed, the 1.2.0 release explicitly assigns Wind school to three spells:

### Wind classification active in this pack

- [Maelstrom](wind/maelstrom.md) — `ironsable:maelstrom`
- [Tempest's Grasp](wind/tempests-grasp.md) — `ironsable:tempests_grasp`
- [Downburst](wind/downburst.md) — `ironsable:downburst`

### School not verified from exact 1.2.0 artifact/public metadata

- [Gyroscopic Spin](school-unverified/gyroscopic-spin.md) — `ironsable:gyroscopic_spin`
- [Stasis Lock](school-unverified/stasis-lock.md) — `ironsable:stasis_lock`
- [Kinetic Barrier](school-unverified/kinetic-barrier.md) — `ironsable:kinetic_barrier`
- [Elastic Tether](school-unverified/elastic-tether.md) — `ironsable:elastic_tether`

## Physicalized existing spells

IronSable also adds Sable-ship interaction to 10 existing spells without taking ownership of their normal spell stats. See [PHYSICALIZED-BASE-SPELLS.md](PHYSICALIZED-BASE-SPELLS.md).

Provider-native authority is split deliberately:

- Iron's Spells owns normal spell registration, damage, mana, cooldown, ordinary entity targeting and base spell semantics for those 10 existing spells.
- IronSable owns the additional ship/physics response.
- Black Arcana bridges must not apply a second force/rotation/orbit/tether effect when IronSable has already handled the physics object.

## Acquisition

The public IronSable description states that all seven new spells:

- use the same loot ecosystem as Iron's Spells;
- can be made at the Scroll Forge;
- appear in the IronSable creative tab with scrolls at every level.

Exact loot-table weights, Scroll Forge ingredient costs and rarity distributions: **NÃO VERIFICADO**.

## Version 1.2.0 deltas relevant to this pack

- Wind school for Tempest's Grasp, Downburst and Maelstrom when Wind's Spellbooks is installed — condition satisfied in the current pack.
- Public physics API for companion mods — API existence confirmed; exact classes, methods and signatures are **NÃO VERIFICADO** without source/JAR extraction.

## Mandatory QA gates before runtime reuse

- exact levels, rarity, mana, cooldown, cast/channel timings and numerical formulas for all seven spells;
- exact schools of Gyroscopic Spin, Stasis Lock, Kinetic Barrier and Elastic Tether;
- Sable physics API hook/signatures and server/client authority;
- ship ownership/friendly-fire/self-ship rules;
- chunk/sublevel/dimension lifecycle behavior;
- idempotence/deduplication when multiple physics bridges observe the same cast;
- optional Create Aeronautics behavior, especially Raise Hell balloon inflation;
- Wind school resource identity used at runtime.

See [TECHNICAL-AUDIT.md](TECHNICAL-AUDIT.md).