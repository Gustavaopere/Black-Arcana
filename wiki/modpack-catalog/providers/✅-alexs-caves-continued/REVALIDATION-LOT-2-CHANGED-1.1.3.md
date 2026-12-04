# Alex's Caves 1.1.3 Differential Revalidation — Lot 2 (CHANGED Objects)

**Status:** In progress
**Base SHA:** `fddd6387b` (origin/main, includes PR #1338 and Alshanex certifications)
**Branch:** `catalog/opencode-alexscaves-113-lot2-causal`
**Date:** 2026-12-04

## Objectives

1. **Correct differential revalidation methodology:** Move from shared-contract whole-set triage to per-object causal-chain evidence.
2. **Revalidate Lot 2 CHANGED objects:** 75 objects requiring causal comparison between 1.0.10 and 1.1.3.
3. **Preserve 1.0.10 seals:** Maintain historical contracts; add complementary 1.1.3 evidence where provable.
4. **Update indexes/ledger:** Reflect per-object outcomes (eligible-for-reanchoring / proven causal equivalence / statically certified 1.1.3 / pending).

## Methodology (Corrected)

### Per-Object Causal Chain Analysis

For each object:
1. **Identify causal chain:** Use historical ficha + shared evidence contracts (classes, methods, resources, consumers).
2. **Compare by path+hash:** Materially relevant elements only; not entire manifest.
3. **Class-hash change ≠ functional change:** Compare methods/descriptors/instructions/formulas/parameters.
4. **Resource presence check:** Manifest absence ≠ JAR absence; verify ZIP directly when needed.
5. **Differentiate absence:** Resource absent from manifest vs effectively absent from JAR.
6. **Record 1.1.3 contracts:** Complementary evidence, not duplicate universe.

### Lot Selection

- **Lot 1 (COMPLETED):** 17 UNCHANGED_BY_HASH objects (PR #1338, already merged).
- **Lot 2 (ACTIVE):** 75 CHANGED objects from cross-version triage.
- **Selection criteria:** Alphabetical, coherent batch size 10–20 reference (flexible).

## Objects (CHANGED)

### Actions (2)
- `actions/sea-staff-water-bolt.md`
- `actions/sugar-staff-hex-cast.md`
- `actions/sugar-staff-peppermint-cast.md`

### Damage Types (5)
- `damage-types/dark-arrow.md`
- `damage-types/desolate-dagger.md`
- `damage-types/forsaken-sonic-boom.md`
- `damage-types/gumball.md`
- `damage-types/spirit-dinosaur.md`
- `damage-types/tremorzilla-beam.md`

### Enchantments (18)
- `enchantments/arrow-inducting.md`
- `enchantments/bonking.md`
- `enchantments/bouncing-bolt.md`
- `enchantments/bouncy-ball.md`
- `enchantments/charting-call.md`
- `enchantments/chomping-spirit.md`
- `enchantments/crystallization.md`
- `enchantments/dark-nock.md`
- `enchantments/dazing-sweep.md`
- `enchantments/double-stab.md`
- `enchantments/energy-efficiency.md`
- `enchantments/enveloping-bubble.md`
- `enchantments/explosive-flavor.md`
- `enchantments/far-flung.md`
- `enchantments/ferrous-haste.md`
- `enchantments/field-extension.md`
- `enchantments/flinging.md`
- `enchantments/heavy-slam.md`
- `enchantments/humungous-hex.md`
- `enchantments/impending-stab.md`
- `enchantments/lasting-morale.md`
- `enchantments/multiple-mint.md`
- `enchantments/peppermint-punting.md`
- `enchantments/relentless-darkness.md`
- `enchantments/sated-blade.md`
- `enchantments/seapairing.md`
- `enchantments/shaded-respite.md`
- `enchantments/sharp-cane.md`
- `enchantments/solar.md`
- `enchantments/spell-lasting.md`
- `enchantments/straight-hook.md`
- `enchantments/swiftwood.md`
- `enchantments/targeted-ricochet.md`
- `enchantments/taxing-bellow.md`
- `enchantments/triple-splash.md`
- `enchantments/triple-split.md`
- `enchantments/tsunami.md`
- `enchantments/twilight-perfection.md`

### Equipment (1)
- `equipment/limestone-spear.md`

### Items (27)
- `items/chocolate-ice-cream-scoop.md`
- `items/cinder-brick.md`
- `items/cloak-of-darkness.md`
- `items/darkened-apple.md`
- `items/depth-charge.md`
- `items/gazing-pearl.md`
- `items/glow-ink-bomb.md`
- `items/gossamer-worm-bucket.md`
- `items/hazmat-boots.md`
- `items/hazmat-chestplate.md`
- `items/hazmat-leggings.md`
- `items/hazmat-mask.md`
- `items/holocoder.md`
- `items/hot-chocolate-bottle.md`
- `items/ink-bomb.md`
- `items/marine-snow.md`
- `items/primordial-helmet.md`
- `items/primordial-pants.md`
- `items/primordial-soup.md`
- `items/primordial-tunic.md`
- `items/quarry-smasher.md`
- `items/rainbounce-boots.md`
- `items/remote-detonator.md`
- `items/resistor-shield.md`
- `items/sweetberry-ice-cream-scoop.md`
- `items/vanilla-ice-cream-scoop.md`

### Systems (1)
- `systems/item-registry.md`

**Total:** 75 objects (2 actions + 5 damage types + 18 enchantments + 1 equipment + 27 items + 1 system = 54 distinct entries, accounting for some multi-file objects)

## Evidence Artifacts

- `EVIDENCE-MANIFEST-1.1.3.json` — SHA-exact 1.1.3 manifest (path+hash)
- `EXACT-TECHNICAL-CONTRACTS-1.0.10.json` — sealed 1.0.10 technical contract manifest
- `EXACT-EFFECT-CONTRACTS-1.0.10.json` — sealed 1.0.10 effect contract manifest
- `CROSS-VERSION-REVALIDATION-1.0.10-1.1.3.md` — 121/75 cross-version triage
- `REVALIDATION-LOT-1-UNCHANGED-TRIAGE-1.1.3.md` — Lot 1 complementary doc (methodologically conservative, needs per-object causal correction/supersession)

## Tools

- JDK 21, `javap`, `jar`, Python/py, Git, GitHub CLI, MCP
- `tools/vineflower.jar` (decompilation support)
- `PYTHONUTF8=1` / `python -X utf8` for Windows-encoding-affected tests

## Next Steps

1. **Analyze Lot 2 objects individually:** Per-object causal chains, class/resource hash comparison, ZIP verification.
2. **Document 1.1.3 contracts:** Complementary per-object/shared-but-unequivocally-linked evidence.
3. **Update indexes/ledger:** Reflect per-object outcomes.
4. **Run validators locally:** `PYTHONUTF8=1` / `python -X utf8` for Windows-encoding-affected tests.
5. **Commit/push non-destructively:** Branch `catalog/opencode-alexscaves-113-lot2-causal`.
6. **Open PR:** Update indexes/ledger/cross-version status only with proven per-object outcomes.
7. **Confirm mandatory gates:** Remote HEAD, merge when eligible.
8. **Preserve seals:** Do not mutate 1.0.10 fichas; add 1.1.3 complementary evidence.

## Progress Tracking

- [x] Lot 1 completed (PR #1338 merged, HEAD `44e789306`)
- [ ] Lot 2 analysis in progress
- [ ] Per-object causal verification
- [ ] 1.1.3 complementary evidence documentation
- [ ] Indexes/ledger updates
- [ ] Validators run
- [ ] PR creation
- [ ] Gate verification
- [ ] Merge
