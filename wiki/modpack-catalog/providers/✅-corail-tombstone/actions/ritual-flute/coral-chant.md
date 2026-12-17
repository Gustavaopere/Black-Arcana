# Coral Chant

Status: `CERTIFIED_LEVEL2`

## Identity

**Provider:** Corail Tombstone 9.5.6 (JAR `tombstone-neoforge-1.21.1-9.5.6.jar`, SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`)
**Class:** `ovh.corail.tombstone.item.ItemRitualFlute` (SHA-256 `E6B9D9FE3BD6B9B09A39F443A9768FBFB9D16BFCB47BDE9511D982D78C55100E`)
**Action ID:** `coral-chant` (Ritual Flute melody/action)
**ReadableScrollType:** `CORAL_CHANT` (`ItemReadableScroll$ReadableScrollType.CORAL_CHANT`)

## Activation

**Trigger:** Right-click (`useOn`) with Ritual Flute in main hand on a block tagged `ModTags.Blocks.living_corals` (living coral blocks: brain, bubble, fire, horn, tube coral blocks/fans/wall fans).
**Preconditions:**
- Player is `ServerPlayer`
- World is server-side (`!level.isClientSide`)
- Ritual Flute not on global item cooldown (`EntityHelper.hasGlobalItemCooldown` returns false)
- Player has discovered `CORAL_CHANT` scroll at least `getCount()` times (`getScrollFound(player) >= getCount()`)
- Block at clicked position `is` `ModTags.Blocks.living_corals`

**Failure mode:** If scroll not found enough times, sends `MESSAGE_WATCHER_KNOWLEDGE_2_FIND_CORAL_CHANT` and returns false (no melody played).

## Effects

**Primary:** Plays `NOTES_CORAL_CHANT` melody via `playMelody()` → sequences `NoteStep` entries through `CallbackHandler.addRepeatingCallback` → each note triggers `playNote()`:
- Sound: `SoundEvents.NOTE_BLOCK_FLUTE` at pitch `2^((noteId-12)/12)` × random variance (0.55–0.65 base × 0.9–1.1)
- Particles: `ParticleTypes.NOTE` at player position ±0.5×2×random per axis

**On completion (lambda `lambda$tryCoralChant$1`):**
- If player lacks `CORAL_CHANT` watcher knowledge: `TBPlayerCapabilityHandler.rewardKnowledge(player, 10)` + `unlockWatcherKnowledge(player, CORAL_CHANT)` + sync packet `CMessagePlayerCapSetWatcherKnowledge` + `MESSAGE_WATCHER_KNOWLEDGE_2_UNLOCKED`
- Applies `ModEffects.aquatic_life` (Holder) for duration derived from scroll count (exact ticks `NÃO VERIFICADO`; lambda uses `aquatic_life` Holder directly)
- Sends `MESSAGE_SPELL_CAST_ON_YOU` with effect name

**Stats:** None directly awarded by this action (HEALED_CORAL is Heal Dead Coral only).

## Parameters

| Parameter | Value | Source |
|-----------|-------|--------|
| Melody notes | `NOTES_CORAL_CHANT` (List<NoteStep>) | Constructor, `putfield #43` |
| NoteStep format | `record NoteStep(int noteId, int delayTicks)` | `ItemRitualFlute$NoteStep` |
| Silence note | `NoteStep(-1, 6)` | Constructor `putfield #29` |
| Required scroll discoveries | `getCount()` on `CORAL_CHANT` | `ReadableScrollType.getCount()` |
| Cooldown | Global item cooldown (EntityHelper) | `EntityHelper.hasGlobalItemCooldown` |
| Effect | `ModEffects.aquatic_life` | `lambda$tryCoralChant$1` line 57–59 |
| Effect duration | `NÃO VERIFICADO` (scroll-count dependent) | Bytecode uses Holder directly |

## Targeting

**Target:** Player (self) — effect applied to `ServerPlayer` who activated the flute.
**Area:** Single entity (activator).
**Block interaction:** Consumes click on living coral block (block not consumed/changed).

## Costs

| Cost | Value | Notes |
|------|-------|-------|
| Item durability | None (Ritual Flute `maxStackSize=1`, `fireResistant`, not damageable) | `ItemGeneric` base |
| Global cooldown | Yes (EntityHelper) | Shared with all Ritual Flute actions |
| Scroll knowledge | Requires `getScrollFound >= getCount` | Gate, not consumed |
| Knowledge reward | 10 knowledge points (first unlock) | `rewardKnowledge(10)` |

## Integration

**Capabilities:** `TBPlayerCapabilityHandler` (watcher knowledge BitSet, knowledge points).
**Network:** `CMessagePlayerCapSetWatcherKnowledge` (sync), `PacketHandler.sendToPlayer`.
**Registries:** `ModTags.Blocks.living_corals`, `ModEffects.aquatic_life`, `ReadableScrollType.CORAL_CHANT`, `ModStats` (none for this action).
**Triggers:** No `ModTriggers` entry observed for Coral Chant (unlike Prayers).
**Config:** No Ritual Flute enable/disable config token found in 9.5.6 scan.
**Perk boundary:** Black Arcana must not duplicate melody state, NoteStep sequencing, watcher knowledge BitSet, or `aquatic_life` effect application. Read-only integration points: scroll discovery count, watcher knowledge state, custom stats.

## Validation

**Evidence grade:** PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY
**Artifact:** `tombstone-neoforge-1.21.1-9.5.6.jar` (SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`)
**Class:** `ItemRitualFlute.class` (SHA-256 `E6B9D9FE3BD6B9B09A39F443A9768FBFB9D16BFCB47BDE9511D982D78C55100E`)
**Bytecode verified:** `javap -p -c -classpath scratch/corail-tombstone-956 ovh.corail.tombstone.item.ItemRitualFlute` → methods `tryCoralChant`, `playMelody`, `playNote`, `lambda$tryCoralChant$1`, constructor note lists.
**Divergences:** Effect duration not fixed in bytecode (depends on scroll count via `ReadableScrollType` logic `NÃO VERIFICADO`); exact `NOTES_CORAL_CHANT` noteId/delayTick sequence not enumerated here (requires full constructor dump).
**Scope:** STATIC_TECHNICAL_CATALOG_ONLY; NO_MUTATION; fail-closed; clean-room.