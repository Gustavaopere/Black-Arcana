# Silent Bond

Status: `CERTIFIED_LEVEL2`

## Identity

**Provider:** Corail Tombstone 9.5.6 (JAR `tombstone-neoforge-1.21.1-9.5.6.jar`, SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`)
**Class:** `ovh.corail.tombstone.item.ItemRitualFlute` (SHA-256 `E6B9D9FE3BD6B9B09A39F443A9768FBFB9D16BFCB47BDE9511D982D78C55100E`)
**Action ID:** `silent-bond` (Ritual Flute melody/action)
**ReadableScrollType:** `RITE_OF_SILENT_BOND` (`ItemReadableScroll$ReadableScrollType.RITE_OF_SILENT_BOND`)
**Provenance note:** Older publisher prose used **Silent Bound**; code uses `RITE_OF_SILENT_BOND` consistently.

## Activation

**Trigger:** Right-click (`useOn`) with Ritual Flute in main hand while **sneaking** (`player.isCrouching()`) on a block tagged `ModTags.Blocks.decorative_graves` (decorative grave blocks).
**Preconditions:**
- Player is `ServerPlayer`
- World is server-side (`!level.isClientSide`)
- Ritual Flute not on global item cooldown (`EntityHelper.hasGlobalItemCooldown` returns false)
- Player is sneaking (`isCrouching() == true`)
- Block at clicked position `is` `ModTags.Blocks.decorative_graves`
- Player has discovered `RITE_OF_SILENT_BOND` scroll at least `getCount()` times (`getScrollFound(player) >= getCount()`)

**Failure mode:** If scroll not found enough times, sends `MESSAGE_WATCHER_KNOWLEDGE_0_FIND_RITE_OF_SILENT_BOND` and returns false.

**Dispatch order in `useOn`:** Checked last (after dead coral → living coral → lectern), requires sneak.

## Effects

**Primary:** Plays `NOTES_SILENT_BOND` melody via `playMelody()` → sequences `NoteStep` entries through `CallbackHandler.addRepeatingCallback` → each note triggers `playNote()` (same sound/particle logic).

**On completion (lambda `lambda$trySilentBond$3`):**
- If player lacks `RITE_OF_SILENT_BOND` watcher knowledge:
  - `TBPlayerCapabilityHandler.rewardKnowledge(player, 10)`
  - `TBPlayerCapabilityHandler.unlockWatcherKnowledge(player, RITE_OF_SILENT_BOND)`
  - Sync packet `CMessagePlayerCapSetWatcherKnowledge` (BitSet)
  - Sends `MESSAGE_WATCHER_KNOWLEDGE_0_UNLOCKED`
- Applies `ModEffects.silent_bond` (Holder) for **15 minutes** (`TimeHelper.tickFromMinute(15)` = 18000 ticks) via `EffectHelper.addEffect`
- Sends `MESSAGE_SPELL_CAST_ON_YOU` with effect name

**No custom stat increment.**

## Parameters

| Parameter | Value | Source |
|-----------|-------|--------|
| Melody notes | `NOTES_SILENT_BOND` (List<NoteStep>) | Constructor, `putfield #49` |
| NoteStep format | `record NoteStep(int noteId, int delayTicks)` | `ItemRitualFlute$NoteStep` |
| Silence note | `NoteStep(-1, 6)` | Constructor `putfield #29` |
| Required scroll discoveries | `getCount()` on `RITE_OF_SILENT_BOND` | `ReadableScrollType.getCount()` |
| Cooldown | Global item cooldown (EntityHelper) | `EntityHelper.hasGlobalItemCooldown` |
| Target block | `ModTags.Blocks.decorative_graves` | `useOn` line 205–220 |
| Sneak required | Yes (`player.isCrouching()`) | `useOn` line 205 |
| Knowledge reward | 10 points (first unlock) | `rewardKnowledge(10)` |
| Effect | `ModEffects.silent_bond` | Lambda line 55–59 |
| Effect duration | 15 minutes (18000 ticks) | `TimeHelper.tickFromMinute(15)` |

## Targeting

**Target:** Player (self) — effect + watcher knowledge unlock.
**Area:** Single entity (activator).
**Block interaction:** Decorative grave block not consumed/changed.

## Costs

| Cost | Value | Notes |
|------|-------|-------|
| Item durability | None | Ritual Flute not damageable |
| Global cooldown | Yes (EntityHelper) | Shared with all Ritual Flute actions |
| Scroll knowledge | Requires `getScrollFound >= getCount` | Gate, not consumed |
| Knowledge reward | 10 knowledge points (first unlock) | `rewardKnowledge(10)` |
| Posture | Must be sneaking | `isCrouching()` gate |

## Integration

**Capabilities:** `TBPlayerCapabilityHandler` (watcher knowledge BitSet for `RITE_OF_SILENT_BOND`, knowledge points).
**Network:** `CMessagePlayerCapSetWatcherKnowledge` (sync), `PacketHandler.sendToPlayer`.
**Registries:** `ModTags.Blocks.decorative_graves`, `ReadableScrollType.RITE_OF_SILENT_BOND`, `ModEffects.silent_bond`, `TimeHelper.tickFromMinute`.
**Triggers:** No `ModTriggers` entry observed.
**Config:** No Ritual Flute enable/disable config token found in 9.5.6 scan.
**Perk boundary:** Black Arcana must not duplicate watcher knowledge BitSet, knowledge points, `silent_bond` effect (15 min), or melody sequencing. Read-only integration points: scroll discovery count, watcher knowledge state, decorative grave block tag.

## Validation

**Evidence grade:** PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY
**Artifact:** `tombstone-neoforge-1.21.1-9.5.6.jar` (SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`)
**Class:** `ItemRitualFlute.class` (SHA-256 `E6B9D9FE3BD6B9B09A39F443A9768FBFB9D16BFCB47BDE9511D982D78C55100E`)
**Bytecode verified:** `javap -p -c -classpath scratch/corail-tombstone-956 ovh.corail.tombstone.item.ItemRitualFlute` → methods `trySilentBond`, `playMelody`, `playNote`, `lambda$trySilentBond$3`, constructor note lists, `useOn` dispatch logic.
**Divergences:** Exact `NOTES_SILENT_BOND` noteId/delayTick sequence not enumerated here (requires full constructor dump); proactive name correction: code uses `RITE_OF_SILENT_BOND`, not "Silent Bound".
**Scope:** STATIC_TECHNICAL_CATALOG_ONLY; NO_MUTATION; fail-closed; clean-room.