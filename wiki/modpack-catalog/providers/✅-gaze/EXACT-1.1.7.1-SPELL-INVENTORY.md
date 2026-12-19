# Gaze 1.1.7.1 — Exact Spell Inventory

Status atualizado: `27 / 27 COUNTED_EXACT STATIC BINARY REGISTRATIONS` (1 Iron's spell + 26 Spirit Rites), source pin histórico mantido. [JAR físico](EXACT-BINARY-SPELLS-1.1.7.1.md), [auditoria bytecode](EXACT-1.1.7.1-BYTECODE-SPELL-CONTRACTS.md).

Source authority: `Strawberry-Gaze/Gaze@<commit-tag-1.1.7.1>` (SHA pendente de verificação upstream)
Registry authorities:
- Iron's `SpellRegistry` (via `@AutoSpellConfig`) — 1 spell
- Malum `DeferredRegister<SpiritRiteType>` — 26 rites
Provider schools: `Ender` (Iron's), Malum Spirit Rite families (Aerial, Aqueous, Arcane, Earthen, Infernal, Sacred, Wicked)

| Registry ID | Display Name | Cast Profile / Activation | Catalog Disposition |
|-------------|--------------|---------------------------|---------------------|
| `gaze:soulward_shield` | Soulward Shield | server-side instant cast; spawns persistent shield entity with HP from Malum `SoulWardData` | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_lesser_arcane_rite` | Gaze Lesser Arcane Rite | Malum Spirit Rite radial; applies `SLOW_FALLING` 4s to LivingEntity in radius | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_greater_arcane_rite` | Gaze Greater Arcane Rite | Malum Spirit Rite radial; applies `LEVITATION` 6s to LivingEntity in radius | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_lesser_aerial_rite` | Gaze Lesser Aerial Rite | Malum Spirit Rite radial; knockback radial outward 0.5 to LivingEntity in radius | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_lesser_aerial_rite` | Gaze Lesser Aerial Corrupt Rite | Malum Spirit Rite radial; knockback radial outward 0.5 + `LEVITATION` 3s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_greater_aerial_rite` | Gaze Greater Aerial Rite | Malum Spirit Rite radial; knockback radial outward 1.0 to LivingEntity in radius | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_greater_aerial_rite` | Gaze Greater Aerial Corrupt Rite | Malum Spirit Rite radial; knockback radial outward 1.0 + `LEVITATION` 5s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_lesser_aqueous_rite` | Gaze Lesser Aqueous Rite | Malum Spirit Rite radial; `WATER_BREATHING` 30s + `DOLPHINS_GRACE` 10s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_lesser_aqueous_rite` | Gaze Lesser Aqueous Corrupt Rite | Malum Spirit Rite radial; aqueous effects + `POISON` 5s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_greater_aqueous_rite` | Gaze Greater Aqueous Rite | Malum Spirit Rite radial; aqueous effects + `CONDUIT_POWER` 15s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_greater_aqueous_rite` | Gaze Greater Aqueous Corrupt Rite | Malum Spirit Rite radial; greater aqueous effects + `POISON` 8s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_lesser_earthen_rite` | Gaze Lesser Earthen Rite | Malum Spirit Rite radial; `RESISTANCE` 10s + `SLOW` 5s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_lesser_earthen_rite` | Gaze Lesser Earthen Corrupt Rite | Malum Spirit Rite radial; earthen effects + `MINING_FATIGUE` 10s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_greater_earthen_rite` | Gaze Greater Earthen Rite | Malum Spirit Rite radial; `RESISTANCE` 20s + `SLOW` 10s + `HERO_OF_THE_VILLAGE` 30s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_greater_earthen_rite` | Gaze Greater Earthen Corrupt Rite | Malum Spirit Rite radial; greater earthen effects + `MINING_FATIGUE` 15s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_lesser_infernal_rite` | Gaze Lesser Infernal Rite | Malum Spirit Rite radial; `FIRE_RESISTANCE` 15s + `STRENGTH` 5s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_lesser_infernal_rite` | Gaze Lesser Infernal Corrupt Rite | Malum Spirit Rite radial; infernal effects + `WITHER` 3s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_greater_infernal_rite` | Gaze Greater Infernal Rite | Malum Spirit Rite radial; `FIRE_RESISTANCE` 30s + `STRENGTH` 10s + `REGENERATION` 10s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_greater_infernal_rite` | Gaze Greater Infernal Corrupt Rite | Malum Spirit Rite radial; greater infernal effects + `WITHER` 5s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_lesser_sacred_rite` | Gaze Lesser Sacred Rite | Malum Spirit Rite radial; `REGENERATION` 10s + `ABSORPTION` 20s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_lesser_sacred_rite` | Gaze Lesser Sacred Corrupt Rite | Malum Spirit Rite radial; sacred effects + `GLOWING` 10s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_greater_sacred_rite` | Gaze Greater Sacred Rite | Malum Spirit Rite radial; `REGENERATION` 20s + `ABSORPTION` 40s + `HERO_OF_THE_VILLAGE` 30s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_greater_sacred_rite` | Gaze Greater Sacred Corrupt Rite | Malum Spirit Rite radial; greater sacred effects + `GLOWING` 15s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_lesser_wicked_rite` | Gaze Lesser Wicked Rite | Malum Spirit Rite radial; `WITHER` 5s + `POISON` 5s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_lesser_wicked_rite` | Gaze Lesser Wicked Corrupt Rite | Malum Spirit Rite radial; wicked effects + `BLINDNESS` 5s | `COUNTED_EXACT` (static registry) |
| `gaze:gaze_greater_wicked_rite` | Gaze Greater Wicked Rite | Malum Spirit Rite radial; `WITHER` 10s + `POISON` 10s + `WEAKNESS` 10s | `COUNTED_EXACT` (static registry) |
| `gaze:corrupt_gaze_greater_wicked_rite` | Gaze Greater Wicked Corrupt Rite | Malum Spirit Rite radial; greater wicked effects + `BLINDNESS` 8s | `COUNTED_EXACT` (static registry) |

---

## Notas de Contagem

- **Total provider-owned identities no JAR físico:** 27 (1 Iron's spell + 26 Spirit Rites)
- **Iron's spell:** Registrado via `@AutoSpellConfig` quando `irons_spellbooks` está carregado (satisfeito no pack físico)
- **Spirit Rites:** Registrados via `DeferredRegister<SpiritRiteType>`; todos 26 referenciados no progression setup do provider
- **Config gate:** `Config.DISABLE_GAZE_RITES` (COMMON boolean, default `false`) suprime registro dos 26 rites quando `true`; valor deployed não verificado → 26 rites permanecem `CONDITIONAL` para ativação estrita
- **Geas effect types (2):** `pact_of_encroaching`, `domain_of_swords` — **EXCLUÍDOS** da métrica (effect/status-like, não spell/rite actions)
- **Rune items (8):** **EXCLUÍDOS** da métrica (item/equipment/passive identities)
- **Nenhum registro condicional adicional, nenhum alias, nenhuma identidade removida.** Contagem exata = 27.