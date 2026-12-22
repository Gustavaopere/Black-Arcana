# HazentouveLib - 1.0.14 (physical installed) — provider catalog

Status: ⚠️ PHYSICAL_ID_CONFIRMED / PUBLISHER_SOURCE_EQUIVALENCE_NOT_VERIFIED / SEMANTIC_DELTA_NOT_VERIFIED / CLEAN_ROOM_FAIL_CLOSED

## Installed physical authority (local modpack)

- Current JAR (installed): hazentouvelib-1.0.14.jar
- Mod id (mods.toml): hazentouvelib
- Runtime version (mods.toml): 1.0.14
- Minecraft / loader: 1.21.1 / NeoForge (loaderVersion [4,), neoforge dep [21.1.0,))
- Physical SHA-1: fa3dd3c59dfbcbce77779375a99522a5faac771
- Physical size: 575482 bytes
- License (mods.toml): Polyform Shield
- Declared deps (mods.toml): irons_spellbooks (required), caelus (required)
- Mixins declared: hazentouvelib.mixins.json; enum extensions: META-INF/enumextensions.json

Hash/size computed locally (read-only) from the installed JAR. mods.toml extracted read-only.

## Divergence from prior catalog (1.0.9)

The previous repo catalog documented hazentouvelib-1.0.9.jar (SHA-1 5d68711babb604e368b918683eb89a4d1492077) with an exact source pin at Hazentouvel/HazentouveLib@641acf4e9e254f1af9f59b2eb2251ff0f1fcfc08 (commit "HazentouveLib 1.0.9"). The installed artifact is **1.0.14** with a different SHA-1/size. Therefore the 1.0.9 source-pin, registry counts (3 schools / 6 attributes / Hexed / Soul Fire / 0 concrete spells-glyphs-rituals), and strict semantic delta +0 **do NOT transfer automatically** to 1.0.14.

## Provider role (bounded, carried forward as UNVERIFIED for 1.0.14)

For 1.0.9 the library registered Iron's schools/attributes/effects/Soul Fire infrastructure and no concrete provider spell/glyph/ritual registry. For 1.0.14 this role/inventory is **NÃO VERIFICADO** against the exact 1.0.14 source/artifact (not re-audited in this pass). No standalone provider-owned spell identity is claimed.

## Semantic magic disposition

- standalone provider-owned spells: **NÃO VERIFICADO**
- provider-owned glyph/spell-part primitives: **NÃO VERIFICADO**
- provider-owned rituals/rites: **NÃO VERIFICADO**
- schools/attributes/effects infrastructure: **NÃO VERIFICADO** for 1.0.14 (1.0.9 evidence exists but not reused)

Semantic delta: **NÃO VERIFICADO** (fail-closed due to version drift).

## Clean-room / fail-closed boundary

Polyform Shield. This update uses only: local file hash/size, filename, and mods.toml metadata extracted read-only. No decompilation, no class/method signature inventory, no copied code/assets. Registry internals and runtime behavior remain **NÃO VERIFICADO**.

## Sources

- Installed JAR (local, read-only): hazentouvelib-1.0.14.jar SHA-1 fa3dd3c59dfbcbce77779375a99522a5faac771.
- Prior catalog (1.0.9, not installed): repo history / PR #583.
- Official repo (not re-verified for 1.0.14): https://github.com/Hazentouvel/HazentouveLib
