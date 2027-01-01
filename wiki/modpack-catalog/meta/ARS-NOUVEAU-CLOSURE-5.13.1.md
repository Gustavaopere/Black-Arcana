# Ars Nouveau 5.13.1 — Formal Closure

## Summary

**Provider:** Ars Nouveau
**Mod ID:** `ars_nouveau`
**JAR:** `ars_nouveau-1.21.1-5.13.1.jar`
**Source Pin:** `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`
**Version:** 5.13.1

## Closure State: `SOURCE_VERSION_CATALOG_CLOSED`

All 138/138 detected fichas have static contracts certified. The provider's catalog is complete at the static level.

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
- [EXACT-BINARY-GLYPH-RITUAL-IDS-5.13.1.md](../providers/✅-ars-nouveau/EXACT-BINARY-GLYPH-RITUAL-IDS-5.13.1.md) — 109/109 binary ID proof
- [VERIFIED-EVENT-SURFACES-5.13.1.md](../providers/✅-ars-nouveau/VERIFIED-EVENT-SURFACES-5.13.1.md) — Event contracts
- [PERK-ENGINEERING-MATRIX-5.13.1.md](../providers/✅-ars-nouveau/PERK-ENGINEERING-MATRIX-5.13.1.md) — Implementation matrix
- [PERK-READY-CERTIFICATIONS.json](../meta/PERK-READY-CERTIFICATIONS.json) — 138 entries `COMPLETE_PERK_READY` (mecanismo canônico)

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
- **PR Canônico:** #1452 (merged as b082a563e)

## Note

O trabalho substancial de catalogação foi concluído incrementalmente em PRs anteriores (#82, #83, #899–#904, #822, #823). O fechamento estático é comprovado pelo `PERK-READY-CERTIFICATIONS.json` (138 entradas `COMPLETE_PERK_READY`), mecanismo canônico independente do prefixo alfabético do ledger. O `ALPHABETICAL-CATALOG-STATUS.json` permanece inalterado (prefixo contíguo respeitado; entrada do Ars Nouveau deferida até que providers precedentes na ordem alfabética sejam processados). Não introduz novas fichas.