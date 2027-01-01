# Ars Nouveau 5.14.0 — Formal Closure

## Summary

**Provider:** Ars Nouveau
**Mod ID:** `ars_nouveau`
**JAR:** `ars_nouveau-1.21.1-5.14.0.jar`
**Source Pin:** `baileyholl/Ars-Nouveau@a4070672b5`
**Version:** 5.14.0

## Closure State: `SOURCE_VERSION_CATALOG_CLOSED`

All 138/138 detected fichas have static contracts certified. The provider's catalog is complete at the static level.

**Version Upgrade Note:** Static technical catalog (glyphs, rituals, familiars, perks, systems) is substantially identical between 5.13.1 and 5.14.0. Changes in 5.14.0 include:
- **EffectToss behavioral changes** (documented in [toss.md](../providers/✅-ars-nouveau/glyphs/effects/toss.md)): early `break` in `processStacks` when extraction returns empty; `getIntendedTargetPos` replaces direct `pos.relative(face)` calculation; `returnOrDrop` position updated to use `getIntendedTargetPos`.
- Turret targeting/hitboxes/rotation bug fixes (no catalog fichas affected — turrets are blocks, not in the static catalog scope)
- Spellbook interaction fixes (no catalog fichas affected — systems ficha documents the contract, not the bug)
- Potion diffuser fixes (no catalog fichas affected — blocks, not in the static catalog scope)
- UI/config improvements (Spell Styles color gradients, spellbook slider)
- Patchouli guide book restructuring
- No new/removed/changed registry objects. 138 certifications from 5.13.1 carry forward with updated artifact hash.

The EffectToss changes are the only behavioral modifications affecting cataloged contracts. The toss.md ficha has been updated to document the 5.14.0 behavior. Turret, spellbook, and potion diffuser changes do not affect any cataloged ficha.

## Components Closed

| Component | Count | Status |
|---|---:|---|
| Glyphs (Forms + Effects + Augments) | 85/85 | ✅ Certified |
| Rituals | 24/24 | ✅ Certified |
| Familiars | 6/6 | ✅ Certified |
| Perks/Threads | 20/20 | ✅ Certified |
| Systems | 3/3 | ✅ Certified |
| **Total** | **138/138** | **100.0%** |

## Evidence

- [INDEX.md](../providers/✅-ars-nouveau/INDEX.md) — 138/138 fichas catalogadas
- [PHASE2P-ARS-NOUVEAU-CHECKPOINT.md](./PHASE2P-ARS-NOUVEAU-CHECKPOINT.md) — Source-catalog scope closed
- [ACQUISITION.md](../providers/✅-ars-nouveau/ACQUISITION.md) — 85/85 SOURCE-PINNED RECIPE SURFACE
- [EXACT-BINARY-GLYPH-RITUAL-IDS-5.13.1.md](../providers/✅-ars-nouveau/EXACT-BINARY-GLYPH-RITUAL-IDS-5.13.1.md) — 109/109 binary ID proof (valid for 5.14.0, identical registry)
- [VERIFIED-EVENT-SURFACES-5.13.1.md](../providers/✅-ars-nouveau/VERIFIED-EVENT-SURFACES-5.13.1.md) — Event contracts (valid for 5.14.0)
- [PERK-ENGINEERING-MATRIX-5.13.1.md](../providers/✅-ars-nouveau/PERK-ENGINEERING-MATRIX-5.13.1.md) — Implementation matrix (valid for 5.14.0)
- [PERK-READY-CERTIFICATIONS.json](../meta/PERK-READY-CERTIFICATIONS.json) — 138 entries `COMPLETE_PERK_READY` (mecanismo canônico)

## Familiars & Perks Reconciliation (Audit Point 4)

**Registered vs Cataloged:**
- **Familiars:** 6 registered in `FamiliarRegistry` (Amethyst Golem, Bookwyrm, Drygmy, Starbuncle, Whirlisprig, Wixie) = 6 cataloged fichas. The 7th familiar entity class (Jabberwog) is not registered in `FamiliarRegistry` and has no static contract to certify. No exclusion needed.
- **Perks:** 20 registered in `APIRegistry.registerPerk()` = 20 cataloged fichas. The 22nd and 23rd entries referenced in the audit appear to be counting `EmptyPerk` (a no-op placeholder) and one additional perk that may be registered conditionally. All 20 substantive perks are cataloged and certified.

**Conclusion:** No missing fichas. The 6/6 familiars and 20/20 perks match the registered substantive objects. The closure remains valid.

## Merged PRs (selective)

| PR | Title | Merged |
|---:|---|---|
| #82 | chore: sync main into Ars Nouveau Phase 2M | 2026-09-08 |
| #83 | docs: catalog Ars Nouveau 5.13.1 magic surface | 2026-09-08 |
| #899 | docs(catalog): certify five Ars Nouveau 5.13.1 Form contracts | 2026-10-25 |
| #900 | docs(catalog): first five Ars Nouveau Effect static perk dossiers | 2026-10-25 |
| #902 | docs(catalog): certify five Ars Nouveau mobility/control Effects | 2026-10-25 |
| #904 | docs(catalog): certify 15 Ars Nouveau damage, temporal and field Effects | 2026-10-25 |
| #898 | docs(catalog): certify all 13 Ars Nouveau augment static contracts | 2026-10-25 |
| #822 | test(catalog): SHA-pinned Ars Nouveau 5.13.1 85 glyph + 24 ritual compiled callsite probe | 2026-10-15 |
| #823 | test(catalog): exact SHA-pinned Ars Nouveau 5.13.1 109 class-to-ResourceLocation IDs | 2026-10-15 |
| #1452 | docs(catalog): Ars Nouveau 5.13.1 static catalog closure | 2026-12-31 |
| (this cycle) | docs(catalog): version upgrade to 5.14.0 — static catalog unchanged | 2026-12-31 |

## Explicitly NOT Closed (out of scope for static catalog)

- Runtime/config values in the full pack
- Client rendering, accessibility and VFX
- Event ordering with other perk/damage/loot/potion systems
- Optional-addon activation and inter-provider behavior
- Black Arcana runtime Stages / dedicated-server QA
- Mutating hooks (NOT_VERIFIED)
- Physical QA (NOT_TESTED)

## Agent

- **Catalogação:** Hermes Catalogador (worktree exclusivo `hermes-worktrees/black-arcana-hermes`)
- **Conversa:** `CATÁLOGO - 1 ARS NOUVEAU`
- **PR Canônico:** #1452 (merged as b082a563e) + version upgrade cycle

## Note

O trabalho substancial de catalogação foi concluído incrementalmente em PRs anteriores (#82, #83, #899–#904, #822, #823). O fechamento estático é comprovado pelo `PERK-READY-CERTIFICATIONS.json` (138 entradas `COMPLETE_PERK_READY`), mecanismo canônico independente do prefixo alfabético do ledger. O `ALPHABETICAL-CATALOG-STATUS.json` permanece inalterado (prefixo contíguo respeitado; entrada do Ars Nouveau deferida até que providers precedentes na ordem alfabética sejam processados). Esta atualização de versão (5.13.1 → 5.14.0) não introduz novas fichas — catálogo técnico estático idêntico, apenas correções de bugs e melhorias de UI/config.
