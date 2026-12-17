# Heal Dead Coral

Status: `CERTIFIED_LEVEL2`

## Identity

**Provider:** Corail Tombstone 9.5.6 (JAR `tombstone-neoforge-1.21.1-9.5.6.jar`, SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`)
**Class:** `ovh.corail.tombstone.item.ItemRitualFlute` (SHA-256 `E6B9D9FE3BD6B9B09A39F443A9768FBFB9D16BFCB47BDE9511D982D78C55100E`)
**Action ID:** `heal-dead-coral` (Ritual Flute melody/action)
**ReadableScrollType:** `CORAL_CHANT` (same scroll type as Coral Chant; requires ≥1 discovery)

## Activation

**Trigger:** Right-click (`useOn`) with Ritual Flute in main hand on a block tagged `ModTags.Blocks.dead_corals` (dead coral blocks: brain, bubble, fire, horn, tube coral blocks/fans/wall fans).
**Preconditions:**
- Player is `ServerPlayer`
- World is server-side (`!level.isClientSide`)
- Ritual Flute not on global item cooldown (`EntityHelper.hasGlobalItemCooldown` returns false)
- Block at clicked position `is` `ModTags.Blocks.dead_corals`
- Block position NOT tracked by `PlacedBlocksTracker` (player-placed dead coral ignored)
- Player has discovered `CORAL_CHANT` scroll at least 1 time (`getScrollFound(player) >= 1`)

**Failure modes:**
- Scroll not found: sends `MESSAGE_RITUAL_FLUTE_NOTHING_HAPPENS`, returns false
- Block in `PlacedBlocksTracker`: skips to next condition (living coral → lectern → silent bond)

## Effects

**Primary:** Plays `NOTES_HEAL_DEAD_CORAL` melody via `playMelody()` → sequences `NoteStep` entries through `CallbackHandler.addRepeatingCallback` → each note triggers `playNote()` (same sound/particle logic as Coral Chant).

**On completion (lambda `lambda$tryHealDeadCoral$0`):**
- Determines living coral item via `getCoralItemFrom(deadBlock)` mapping:
  - Dead coral block/fan/wall fan → corresponding living coral item (block or fan)
- Gives item to player via `ItemHandlerHelper.giveItemToPlayer`
- Removes dead coral block: `level.removeBlock(pos, false)` (no drop)
- If `getScrollFound == 1` (first discovery): rewards 2 `CORAL_CHANT` scrolls via `rewardReadableScroll(player, 2)`
- Increments custom stat: `ModStats.HEALED_CORAL` (+1) via `EntityHelper.increaseCustomStat`
- Sends `MESSAGE_HEAL_CORAL_SUCCESS`

**No watcher knowledge unlock** (unlike Coral Chant/Remanence/Silent Bond).
**No status effect applied.**

## Parameters

| Parameter | Value | Source |
|-----------|-------|--------|
| Melody notes | `NOTES_HEAL_DEAD_CORAL` (List<NoteStep>) | Constructor, `putfield #39` |
| NoteStep format | `record NoteStep(int noteId, int delayTicks)` | `ItemRitualFlute$NoteStep` |
| Silence note | `NoteStep(-1, 6)` | Constructor `putfield #29` |
| Required scroll discoveries | ≥1 (`CORAL_CHANT`) | `getScrollFound >= 1` |
| Cooldown | Global item cooldown (EntityHelper) | `EntityHelper.hasGlobalItemCooldown` |
| Block tag | `ModTags.Blocks.dead_corals` | `useOn` line 107–115 |
| Placed block check | `PlacedBlocksTracker.contains(pos)` | `useOn` line 128–135 |
| Coral item mapping | `getCoralItemFrom(Block)` | Private method, 16 dead→living mappings |
| Scroll reward | 2× `CORAL_CHANT` (only if `found == 1`) | Lambda line 44–47 |
| Stat | `ModStats.HEALED_CORAL` | Lambda line 56–61 |

## Targeting

**Target:** Block (dead coral at clicked position) + Player (receives item).
**Area:** Single block + single entity.
**Block interaction:** Dead coral block removed (set to air), living coral item given to player.

## Costs

| Cost | Value | Notes |
|------|-------|-------|
| Item durability | None | Ritual Flute not damageable |
| Global cooldown | Yes (EntityHelper) | Shared with all Ritual Flute actions |
| Scroll knowledge | Requires ≥1 `CORAL_CHANT` discovery | Gate, not consumed |
| Block consumption | Dead coral block removed | No drop, replaced by item gift |

## Integration

**Capabilities:** `TBPlayerCapabilityHandler` (scroll discovery count only; no knowledge reward).
**Network:** None directly (item give/block remove are server-side).
**Registries:** `ModTags.Blocks.dead_corals`, `ModTags.Blocks.living_corals` (for mapping), `ReadableScrollType.CORAL_CHANT`, `ModStats.HEALED_CORAL`, `PlacedBlocksTracker`.
**Triggers:** No `ModTriggers` entry observed.
**Config:** No Ritual Flute enable/disable config token found in 9.5.6 scan.
**Perk boundary:** Black Arcana must not duplicate `PlacedBlocksTracker` logic, dead→living coral mapping, `HEALED_CORAL` stat, or melody sequencing. Read-only integration points: scroll discovery count, custom stats, block tags.

## Validation

**Evidence grade:** PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY
**Artifact:** `tombstone-neoforge-1.21.1-9.5.6.jar` (SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`)
**Class:** `ItemRitualFlute.class` (SHA-256 `E6B9D9FE3BD6B9B09A39F443A9768FBFB9D16BFCB47BDE9511D982D78C55100E`)
**Bytecode verified:** `javap -p -c -classpath scratch/corail-tombstone-956 ovh.corail.tombstone.item.ItemRitualFlute` → methods `tryHealDeadCoral`, `playMelody`, `playNote`, `lambda$tryHealDeadCoral$0`, `getCoralItemFrom`, constructor note lists, `useOn` dispatch logic.
**Divergences:** Exact `NOTES_HEAL_DEAD_CORAL` noteId/delayTick sequence not enumerated here (requires full constructor dump); `getCoralItemFrom` covers 16 dead coral variants (blocks, fans, wall fans).
**Scope:** STATIC_TECHNICAL_CATALOG_ONLY; NO_MUTATION; fail-closed; clean-room.