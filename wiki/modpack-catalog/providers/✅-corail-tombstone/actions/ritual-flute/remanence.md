# Remanence

Status: `CERTIFIED_LEVEL2`

## Identity

**Provider:** Corail Tombstone 9.5.6 (JAR `tombstone-neoforge-1.21.1-9.5.6.jar`, SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`)
**Class:** `ovh.corail.tombstone.item.ItemRitualFlute` (SHA-256 `E6B9D9FE3BD6B9B09A39F443A9768FBFB9D16BFCB47BDE9511D982D78C55100E`)
**Action ID:** `remanence` (Ritual Flute melody/action)
**ReadableScrollType:** `ERDOS_FRAGMENTS` (`ItemReadableScroll$ReadableScrollType.ERDOS_FRAGMENTS`)

## Activation

**Trigger:** Right-click (`useOn`) with Ritual Flute in main hand on a **Lectern** (`Blocks.LECTERN`).
**Preconditions:**
- Player is `ServerPlayer`
- World is server-side (`!level.isClientSide`)
- Ritual Flute not on global item cooldown (`EntityHelper.hasGlobalItemCooldown` returns false)
- Block at clicked position `is` `Blocks.LECTERN`
- Player has discovered `ERDOS_FRAGMENTS` scroll at least `getCount()` times (`getScrollFound(player) >= getCount()`)

**Failure mode:** If scroll not found enough times, sends `MESSAGE_WATCHER_KNOWLEDGE_3_FIND_ERDOS_FRAGMENTS` and returns false.

**Dispatch order in `useOn`:** Checked after dead coral → living coral → before silent bond (sneak + decorative grave).

## Effects

**Primary:** Plays `NOTES_REMANENCE` melody via `playMelody()` → sequences `NoteStep` entries through `CallbackHandler.addRepeatingCallback` → each note triggers `playNote()` (same sound/particle logic).

**On completion (lambda `lambda$tryRemanence$2`):**
- If player lacks `ERDOS_FRAGMENTS` watcher knowledge:
  - `TBPlayerCapabilityHandler.rewardKnowledge(player, 10)`
  - `TBPlayerCapabilityHandler.unlockWatcherKnowledge(player, ERDOS_FRAGMENTS)`
  - Sync packet `CMessagePlayerCapSetWatcherKnowledge` (BitSet)
  - Sends `MESSAGE_WATCHER_KNOWLEDGE_3_UNLOCKED`
- **No status effect applied** (unlike Coral Chant → aquatic_life, Silent Bond → silent_bond).
- **No custom stat increment.**

## Parameters

| Parameter | Value | Source |
|-----------|-------|--------|
| Melody notes | `NOTES_REMANENCE` (List<NoteStep>) | Constructor, `putfield #46` |
| NoteStep format | `record NoteStep(int noteId, int delayTicks)` | `ItemRitualFlute$NoteStep` |
| Silence note | `NoteStep(-1, 6)` | Constructor `putfield #29` |
| Required scroll discoveries | `getCount()` on `ERDOS_FRAGMENTS` | `ReadableScrollType.getCount()` |
| Cooldown | Global item cooldown (EntityHelper) | `EntityHelper.hasGlobalItemCooldown` |
| Target block | `Blocks.LECTERN` | `useOn` line 183–191 |
| Knowledge reward | 10 points (first unlock) | `rewardKnowledge(10)` |
| Effect | None | Unlike other Ritual Flute actions |

## Targeting

**Target:** Player (self) — watcher knowledge unlock only.
**Area:** Single entity (activator).
**Block interaction:** Lectern not consumed/changed.

## Costs

| Cost | Value | Notes |
|------|-------|-------|
| Item durability | None | Ritual Flute not damageable |
| Global cooldown | Yes (EntityHelper) | Shared with all Ritual Flute actions |
| Scroll knowledge | Requires `getScrollFound >= getCount` | Gate, not consumed |
| Knowledge reward | 10 knowledge points (first unlock) | `rewardKnowledge(10)` |

## Integration

**Capabilities:** `TBPlayerCapabilityHandler` (watcher knowledge BitSet for `ERDOS_FRAGMENTS`, knowledge points).
**Network:** `CMessagePlayerCapSetWatcherKnowledge` (sync), `PacketHandler.sendToPlayer`.
**Registries:** `ReadableScrollType.ERDOS_FRAGMENTS`, `Blocks.LECTERN`.
**Triggers:** No `ModTriggers` entry observed.
**Config:** No Ritual Flute enable/disable config token found in 9.5.6 scan.
**Perk boundary:** Black Arcana must not duplicate watcher knowledge BitSet, knowledge points, or melody sequencing. Read-only integration points: scroll discovery count, watcher knowledge state.

## Validation

**Evidence grade:** PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY
**Artifact:** `tombstone-neoforge-1.21.1-9.5.6.jar` (SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`)
**Class:** `ItemRitualFlute.class` (SHA-256 `E6B9D9FE3BD6B9B09A39F443A9768FBFB9D16BFCB47BDE9511D982D78C55100E`)
**Bytecode verified:** `javap -p -c -classpath scratch/corail-tombstone-956 ovh.corail.tombstone.item.ItemRitualFlute` → methods `tryRemanence`, `playMelody`, `playNote`, `lambda$tryRemanence$2`, constructor note lists, `useOn` dispatch logic.
**Divergences:** Exact `NOTES_REMANENCE` noteId/delayTick sequence not enumerated here (requires full constructor dump); no effect applied distinguishes this from Coral Chant/Silent Bond.
**Scope:** STATIC_TECHNICAL_CATALOG_ONLY; NO_MUTATION; fail-closed; clean-room.