# Iron's Spellbooks KubeJS — 4.0.3 (physical ABSENT in current instance, drift/absence note)

Status: `PHYSICAL_JAR_ABSENT (4.0.3 not installed) / SOURCE-PIN CLOSURE PRESERVED AS DOCUMENTARY / KUBEJS SCRIPT SURFACE: 0 PACK-AUTHORED SPELL/SCHOOL/ATTRIBUTE DEFINITIONS (BOILERPLATE ONLY) / CURRENT PHYSICAL IDENTITY NOT RE-VERIFIED / NOT RE-CERTIFIED / FAIL-CLOSED`

## Installed physical authority (local modpack, this pass)

- Provider JAR `irons_spells_js-4.0.3.jar`: **ABSENT** from the current `mods/` directory;
- KubeJS core mod (`kubejs-neoforge-*.jar`): **ABSENT** from the current `mods/` directory;
- the only trace is a historical crash-assistant metadata cache entry `local/crash_assistant/mod_data_cache_v5/irons_spells_js-4.0.3.jar.m.` (a cache record, not an installed artifact; not used as physical authority);
- KubeJS script surface inspected read-only:
  - `kubejs/startup_scripts/main.js`, `client_scripts/main.js`, `server_scripts/main.js` — boilerplate example scripts only (`console.info('Hello, World! ...')`);
  - `local/kubejs/local_startup_scripts`, `local_server_scripts` — empty;
  - `local/kubejs/dev.json` — KubeJS dev settings only;
  - `local/kubejs/exported_packs`, `local/kubejs/export` — empty;
- **0 pack-authored spell / school / attribute / magic-item definitions** found in the KubeJS script surface (consistent with the prior owner attestation of 0 pack-authored spell/school definitions).

Hash/size not computed for `irons_spells_js` because the artifact is not present in the current instance.

## Drift/absence from prior catalog (4.0.3)

The prior repo catalog is **4.0.3** — `EXACT OFFICIAL SOURCE VERSION PIN` (`sentwayfarer/irons_spells_js` @ `f3c05a10...` on branch `2101`), `modId irons_spells_js`, physical SHA-1 `0481395c5847e2920d1425e77833bef87df63139`, and asserted `CURRENT PHYSICAL 4.0.3`. In the current instance the provider JAR is **absent** (and KubeJS core is absent). Therefore:

- the **source-pin framework-surface closure** (scriptable Iron's spell+school framework, `IronsSpellsJSPlugin` KubeJS builder types, 5 declared `ISSEvents` handlers, no fixed built-in spell roster) remains valid **as documentary/source evidence**;
- the **current physical identity (4.0.3 installed)** can **NOT** be re-verified in this instance (artifact absent) → **not re-certified** (fail-closed);
- the KubeJS script surface observation above **confirms 0 pack-authored spell/school/attribute definitions**, corroborating the prior owner attestation.

## Prior 4.0.3 catalog (kept below as historical; source-pin evidence valid, physical identity not re-verified for the current instance)

# Iron's Spellbooks KubeJS — 4.0.3

Status: `✅ CATALOGED / CURRENT PHYSICAL 4.0.3 / EXACT OFFICIAL SOURCE VERSION PIN / SCRIPTABLE IRON'S SPELL+SCHOOL FRAMEWORK / 0 FIXED BUILT-IN SPELL IDENTITIES / OWNER-ATTESTED 0 PACK-AUTHORED SPELL/SCHOOL DEFINITIONS / DEPLOYED-INSTANCE PARITY QA PENDING`

## Current physical identity

Current sibling authority rechecked at `neoforge-rpg-skilltree@de80b186357cad20ba5b81892a8682777e96e35a`.

Certified dossier: `PROJECT-INSTRUCTIONS/modlist/Addons + Adventure and RPG + KubeJS + Magic + Utility & QoL/✅-irons-spellbooks-kubejs v4.0.3.md`.

- JAR: `irons_spells_js-4.0.3.jar`;
- mod id: `irons_spells_js`;
- runtime: `4.0.3`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `0481395c5847e2920d1425e77833bef87df63139`;
- current physical Iron's Spells: `1.21.1-3.16.3`;
- current physical KubeJS: `2101.7.2-build.377`.

The sibling dossier classifies this mod as the KubeJS bridge for creating custom Iron's spells, schools, attributes and magic items, and explicitly states that the mod adds no content by itself without scripts. That statement does not prove that the assembled pack contains no relevant scripts.

## Exact official source pin

Official repository: `sentwayfarer/irons_spells_js`.

Exact 1.21.1 / 4.0.3 source checkpoint: `f3c05a102707a87ac3b8f0d2df5d2ffa5ae5b6c7` on branch `2101`.

The pin is dated 2025-11-18. Its `gradle.properties` declares:

- `minecraftVersion=1.21.1`;
- `modId=irons_spells_js`;
- `modVersion=4.0.3`;
- `neoVersion=21.1.199`;
- Iron's source baseline `1.21.1-3.11.0`;
- KubeJS source baseline `2101.7.2-build.315`;
- license `MIT`.

This is an exact source-version pin, not a physical-JAR↔source-build byte-equivalence claim.

The exact source tree at this pin contains 49 files including 30 Java files. The only JSON path in that tree is the provider mixin configuration; no packaged data spell-definition inventory is present.

## Framework surface

Exact `IronsSpellsJSPlugin` source registers KubeJS builder types for:

- Iron's `SpellRegistry.SPELL_REGISTRY_KEY` using `CustomSpell.Builder`;
- Iron's `SchoolRegistry.SCHOOL_REGISTRY_KEY` using `SchoolTypeJSBuilder`;
- spell-related attributes;
- custom magic swords;
- custom staves;
- custom spellbooks.

The same plugin exposes Iron's spell/school/casting bindings, cast/mana/selection events, EntityJS spell-casting helpers and Alchemist Cauldron recipe schemas.

The exact required mixin set also matters to that surface: `AbstractSpellMixin` supplies non-player targeted pre-cast and targeted post-cast posting, `LivingEntityMixin` exposes Iron's `MagicData` through `MagicEntityKJS`, and `PathfinderMobMixin` supplies Iron's `IMagicEntity` casting machinery to generic pathfinder mobs. With those required mixins included, all **5 declared `ISSEvents` handlers have a verified subscription/posting path** at the exact 4.0.3 pin.

Exact `IronsSpellsJSMod` does not define a fixed gameplay spell roster. During inter-mod enqueue it iterates KubeJS `RegistryObjectStorage` for the Iron's spell registry and creates Iron's server-config entries for objects built there.

Exact `CustomSpell` is a generic script-configurable `AbstractSpell` implementation whose builder exposes resource ID, school, rarity, max level, cooldown, mana/power fields, cast type/timing, callbacks, looting/learning/crafting gates, animations and pre-cast conditions.

Together, these surfaces establish a spell-construction framework rather than a provider-owned fixed spell catalog.

## Exact 4.0.3 framework surface catalog

See [`EXACT-4.0.3-FRAMEWORK-SURFACE.md`](EXACT-4.0.3-FRAMEWORK-SURFACE.md) for the source-pinned inventory of spell/school/item builders, synchronized magic-attribute construction, 21 KubeJS bindings, event bridge, Alchemist Cauldron schemas, conditional EntityJS magic mobs/projectiles and client support for script-built spellbooks/staves. Those are framework capabilities, not pack spell identities. The exact dossier now also contains a **30/30 Java source coverage ledger** plus the structural resources controlling version/dependencies, mixins, plugin loading and official KubeJS development fixtures. This closes provider-source coverage while leaving current-pack script content fail-closed.
It now also classifies the **entire exact repository tree: 49/49 paths**. The pin contains 30 Java files, 5 main resources, 3 development fixtures, 11 repository/build-tooling files and **0 generated-resource files**; no packaged `data/**`/`assets/**` magic roster exists outside the already-audited builder/runtime framework.
## Semantic disposition

### Base addon

- fixed built-in standalone spell identities established by the base addon itself: **0**;
- fixed built-in spell-school gameplay identities established by the base addon itself: **0**;
- scriptable spell/school/item builders: **present**.

This does not mean the current modpack has zero KubeJS-defined Iron's spells.

### Current pack scripts

On **2026-10-05**, the project owner explicitly attested that no custom Iron's spells or schools were authored through KubeJS for the current modpack, and that Iron's Spellbooks KubeJS was added specifically as infrastructure for future creation work.

That owner attestation is catalog-authority evidence about project-authored content. Combined with the exact 4.0.3 provider-source audit — which establishes **0 fixed built-in spell identities** and **0 fixed built-in school identities** — it closes the catalog denominator for this provider at the project's accepted evidence ceiling:

- provider-built fixed spells: **0**;
- provider-built fixed schools: **0**;
- project-authored KubeJS Iron's spells/schools: **0, owner-attested**;
- catalog semantic delta: **+0**.

The exact current assembled instance's `kubejs/` tree still has **not** been physically inspected. That residual question is classified as **deployed-instance parity QA**, not as an unknown catalog denominator. No claim is made that the filesystem is empty.

If later physical inspection finds an Iron's spell/school registration script, this catalog closure is invalidated and the provider must immediately reopen for object-level cataloging.

See [`OWNER-ATTESTATION-2026-10-05.md`](OWNER-ATTESTATION-2026-10-05.md).

Current disposition:

**✅ cataloged — zero-semantic scripting framework at the current authored-content evidence ceiling.**

Strict semantic contribution: **+0**.

## Historical assembled-instance script evidence — corroboration only

Project Library logs from a physical boot on 2026-09-08 provide a bounded historical observation:

- KubeJS Startup logged `startup_scripts:main.js#2: Hello, World! (Loaded startup example script)`;
- it then logged `Loaded 1/1 KubeJS startup scripts ... with 0 errors and 0 warnings`;
- the same boot inventory reports Iron's Spellbooks KubeJS 4.0.3 and KubeJS `2101.7.2-build.374`.

This strongly indicates that **that 2026-09-08 instance** had only the default/example startup script and no observed custom Iron's spell registration script.

It does **not** close the current pack: current sibling authority now records KubeJS `2101.7.2-build.377`, and the exact current `kubejs/` directory has not been captured. Historical script absence is not propagated across a later physical pack checkpoint.

Accordingly the current script-defined inventory remains `UNVERIFIED / NOT ADDITIVE` until current-instance evidence is available.

## Deployed-instance parity QA

See [`PACK-SCRIPT-CLOSURE-CHECKLIST.md`](PACK-SCRIPT-CLOSURE-CHECKLIST.md), now retained as the deployed-instance parity procedure.

The deployed-evidence collector fingerprints all three binaries from the **same assembled instance**:

- `irons_spells_js-4.0.3.jar` -> `current_physical_4_0_3_equality` against SHA-1 `0481395c5847e2920d1425e77833bef87df63139`;
- `irons_spellbooks-1.21.1-3.16.3.jar` -> `current_physical_3_16_3_equality` against SHA-1 `017fd8140c477f9ae602cf95594f1c23bef1d6e3`;
- `kubejs-neoforge-2101.7.2-build.377.jar` -> `current_physical_build_377_equality` against SHA-1 `150c5d6efc09b969ac350ea205128dff832e0850`.

The collector combines those checks with `kubejs_script_inventory` into `irons_spellbooks_kubejs_closure`. Its statuses remain useful for deployment review, but **they no longer gate the catalog's ✅ state**.

- `ZERO_CONTENT_REVIEW_CANDIDATE` corroborates the owner-attested zero-content catalog state when provenance/current-instance scope is valid.
- `SCRIPT_REVIEW_REQUIRED` means the physical instance contains bounded KubeJS files and those exact files must be inspected. If any file registers Iron's spell/school objects, reopen this provider's catalog immediately.
- artifact or host mismatch states remain fail-closed for deployment parity.

The marker inventory remains review acceleration only; marker presence/absence does not by itself prove semantic registration or absence.

## Authority boundary

- Iron's Spells owns the spell registry, casting pipeline, mana, cooldown/config settlement and host semantics.
- KubeJS owns script lifecycle and registry-builder execution.
- Iron's Spellbooks KubeJS owns the bridge/builders/events that let scripts create or observe Iron's content.
- Pack scripts, when present, own the custom definitions they declare.
- Black Arcana must not synthesize missing script definitions, mirror Iron's settlement, double-debit mana/cooldown or treat client callbacks as cast authority.
- RPG Skill Tree receives no casting/runtime authority from this bridge.

## Runtime QA remains fail-closed

Exact source 4.0.3 was built against older host baselines than the current pack: Iron's 3.11.0 vs physical 3.16.3, and KubeJS build 315 vs physical build 377. Declared ranges permitting newer hosts are not an assembled-pack PASS.

Still separate from semantic inventory closure: startup registry lifecycle, Iron's config regeneration, server-script reload, duplicate listeners/IDs, mana/cooldown exactly-once settlement, EntityJS attribution, custom item persistence and dedicated-server/client behavior.

## Result

**✅ Cataloged.**

Iron's Spellbooks KubeJS 4.0.3 is cataloged as a scriptable Iron's/KubeJS framework with:

- **0** fixed provider-built spell identities;
- **0** fixed provider-built school identities;
- **0** project-authored custom Iron's spell/school definitions, by explicit project-owner attestation dated 2026-10-05;
- strict semantic delta: **+0**.

The exact current `kubejs/` filesystem remains uninspected and therefore stays as **deployed-instance parity QA**, not a catalog-content blocker. A future contradictory physical script finding reopens the provider automatically.
