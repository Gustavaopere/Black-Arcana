# StarbuncleMania — 1.5.8

Status: `✅ CATALOGED / CURRENT PHYSICAL = EXACT PUBLISHER FILE 8778598 / 2 OF 2 ARS GLYPHS / COUNTED_EXACT / RUNTIME QA SEPARATE`

## Current physical identity

Current sibling authority: `neoforge-rpg-skilltree@d1659e7abadcf03c386d17b1886a473dc6541195`.

- physical row: **#527**;
- JAR: `starbunclemania-1.21.1-1.5.8.jar`;
- mod id: `starbunclemania`;
- runtime: `1.5.8`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `6af8bc4f9dc24c9ff4d49367ca37fd914822ceb6`;
- CurseForge project/file: `746215 / 8778598`;
- exact publisher SHA-1: `6af8bc4f9dc24c9ff4d49367ca37fd914822ceb6`;
- exact publisher SHA-256: `1a16c26278a047daba8dde122eb82def0dacdca3b4cdc4c0bd008e4ef664ac1e`.
> **⚠️ Installed binary drift (verification 22/12/2026):** the current physical installation contains `starbunclemania-1.21.1-1.5.9.jar` (SHA-1 `20c56011923ca409da8ad11e2fd9b284f28d8009`, 726370 bytes), divergent from the documented 1.5.8 artifact above. The cataloged static contract remains scoped to 1.5.8; the installed 1.5.9 binary is `NOT VERIFIED` — no re-certification without re-audit; new-version behavior not inferred. The two-glyph `COUNTED_EXACT` scope remains pinned to exact publisher File `8778598` (1.5.8); 1.5.9 glyph scope is not inferred.

Physical SHA-1 equals exact publisher File `8778598`. This provider is therefore cataloged from an **exact current artifact**, not from a newer source branch.

## Exact semantic denominator

The exact 1.5.8 JAR closes **2 provider-owned Ars Nouveau glyph identities**:

1. [`starbunclemania:glyph_place_fluid`](glyphs/place-fluid.md);
2. [`starbunclemania:glyph_pickup_fluid`](glyphs/pickup-fluid.md).

Exact-artifact facts:

- exactly 2 top-level classes exist under the provider glyph package;
- the two classes are `PlaceFluidEffect` and `PickupFluidEffect`;
- both extend Ars Nouveau `AbstractEffect`;
- both are registered before the first branch in the exact provider registry path, so provider-side registration admission is unconditional;
- exactly 2 packaged glyph recipes exist;
- the recipes output the two exact IDs above and use recipe type `ars_nouveau:glyph`;
- exactly 2 corresponding Ars Nouveau notebook glyph entries are packaged.

No third provider glyph implementation class or glyph recipe exists in exact File `8778598`.

Semantic contribution: **+2 `COUNTED_EXACT`**.

## Provider systems outside the two-glyph count

The physical sibling dossier also identifies StarbuncleMania as an Ars Nouveau automation addon with Source/fluid conversion and Starbuncle logistics/job systems. Those systems can be magical in theme and integration, but they are not counted as additional spell identities merely because they use Ars infrastructure.

The current public `1.21` source branch contains later features beyond the exact 1.5.8 artifact. Those later source surfaces are not projected backward into the installed build.

## Authority boundary

- Ars Nouveau owns composition, mana/casting grammar, host glyph registry semantics and generic glyph learning/config behavior.
- StarbuncleMania owns its two glyph identities plus its Source/fluid and Starbuncle automation systems.
- Black Arcana may observe/integrate through verified provider contracts but must not replay either glyph, double-settle Ars resources or create duplicate spell-part identities.
- RPG Skill Tree remains progression/attributes/Mastery/perks/gates only.

## Runtime boundary

`✅ CATALOGED` means the current object denominator is exact and materialized. It does **not** claim a full assembled-pack runtime PASS. Generic Ars enabled/config state, fluid-handler interop, protection/world-effect behavior, multiplayer settlement and current full-pack compatibility remain runtime QA where applicable.

## Evidence

See [`EXACT-1.5.8-ARTIFACT-AUDIT.md`](EXACT-1.5.8-ARTIFACT-AUDIT.md) and [`glyphs/`](glyphs/).
