# Gaze 1.1.7.1 — fichas canônicas de spells/rites

Este índice materializa as **27 identidades provider-owned** fechadas no JAR físico `gaze-1.1.7.1.jar` (SHA-1 `a8cb3190bde157f78160ce65c202ce2d47fb2041`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

O provider permanece **✅ catalogado / COMPLETE_PERK_READY 27/27 no registry estático do JAR físico**, [auditoria binária](EXACT-BINARY-SPELLS-1.1.7.1.md), [contrato bytecode](EXACT-1.1.7.1-BYTECODE-SPELL-CONTRACTS.md).

## Iron's Spell — 1

- [Soulward Shield](irons/soulward-shield.md) — `gaze:soulward_shield`

## Spirit Rites — 26 (7 famílias × 2 tiers, 6 famílias × 2 corrupt variants, Arcane sem corrupt)

### Família Arcane (2 — sem variants corrupt)
- [Gaze Lesser Arcane Rite](spirit-rites/arcane/gaze-lesser-arcane-rite.md) — `gaze:gaze_lesser_arcane_rite`
- [Gaze Greater Arcane Rite](spirit-rites/arcane/gaze-greater-arcane-rite.md) — `gaze:gaze_greater_arcane_rite`

### Família Aerial (4)
- [Gaze Lesser Aerial Rite](spirit-rites/aerial/gaze-lesser-aerial-rite.md) — `gaze:gaze_lesser_aerial_rite`
- [Gaze Lesser Aerial Corrupt Rite](spirit-rites/aerial/gaze-lesser-aerial-corrupt-rite.md) — `gaze:corrupt_gaze_lesser_aerial_rite`
- [Gaze Greater Aerial Rite](spirit-rites/aerial/gaze-greater-aerial-rite.md) — `gaze:gaze_greater_aerial_rite`
- [Gaze Greater Aerial Corrupt Rite](spirit-rites/aerial/gaze-greater-aerial-corrupt-rite.md) — `gaze:corrupt_gaze_greater_aerial_rite`

### Família Aqueous (4)
- [Gaze Lesser Aqueous Rite](spirit-rites/aqueous/gaze-lesser-aqueous-rite.md) — `gaze:gaze_lesser_aqueous_rite`
- [Gaze Lesser Aqueous Corrupt Rite](spirit-rites/aqueous/gaze-lesser-aqueous-corrupt-rite.md) — `gaze:corrupt_gaze_lesser_aqueous_rite`
- [Gaze Greater Aqueous Rite](spirit-rites/aqueous/gaze-greater-aqueous-rite.md) — `gaze:gaze_greater_aqueous_rite`
- [Gaze Greater Aqueous Corrupt Rite](spirit-rites/aqueous/gaze-greater-aqueous-corrupt-rite.md) — `gaze:corrupt_gaze_greater_aqueous_rite`

### Família Earthen (4)
- [Gaze Lesser Earthen Rite](spirit-rites/earthen/gaze-lesser-earthen-rite.md) — `gaze:gaze_lesser_earthen_rite`
- [Gaze Lesser Earthen Corrupt Rite](spirit-rites/earthen/gaze-lesser-earthen-corrupt-rite.md) — `gaze:corrupt_gaze_lesser_earthen_rite`
- [Gaze Greater Earthen Rite](spirit-rites/earthen/gaze-greater-earthen-rite.md) — `gaze:gaze_greater_earthen_rite`
- [Gaze Greater Earthen Corrupt Rite](spirit-rites/earthen/gaze-greater-earthen-corrupt-rite.md) — `gaze:corrupt_gaze_greater_earthen_rite`

### Família Infernal (4)
- [Gaze Lesser Infernal Rite](spirit-rites/infernal/gaze-lesser-infernal-rite.md) — `gaze:gaze_lesser_infernal_rite`
- [Gaze Lesser Infernal Corrupt Rite](spirit-rites/infernal/gaze-lesser-infernal-corrupt-rite.md) — `gaze:corrupt_gaze_lesser_infernal_rite`
- [Gaze Greater Infernal Rite](spirit-rites/infernal/gaze-greater-infernal-rite.md) — `gaze:gaze_greater_infernal_rite`
- [Gaze Greater Infernal Corrupt Rite](spirit-rites/infernal/gaze-greater-infernal-corrupt-rite.md) — `gaze:corrupt_gaze_greater_infernal_rite`

### Família Sacred (4)
- [Gaze Lesser Sacred Rite](spirit-rites/sacred/gaze-lesser-sacred-rite.md) — `gaze:gaze_lesser_sacred_rite`
- [Gaze Lesser Sacred Corrupt Rite](spirit-rites/sacred/gaze-lesser-sacred-corrupt-rite.md) — `gaze:corrupt_gaze_lesser_sacred_rite`
- [Gaze Greater Sacred Rite](spirit-rites/sacred/gaze-greater-sacred-rite.md) — `gaze:gaze_greater_sacred_rite`
- [Gaze Greater Sacred Corrupt Rite](spirit-rites/sacred/gaze-greater-sacred-corrupt-rite.md) — `gaze:corrupt_gaze_greater_sacred_rite`

### Família Wicked (4)
- [Gaze Lesser Wicked Rite](spirit-rites/wicked/gaze-lesser-wicked-rite.md) — `gaze:gaze_lesser_wicked_rite`
- [Gaze Lesser Wicked Corrupt Rite](spirit-rites/wicked/gaze-lesser-wicked-corrupt-rite.md) — `gaze:corrupt_gaze_lesser_wicked_rite`
- [Gaze Greater Wicked Rite](spirit-rites/wicked/gaze-greater-wicked-rite.md) — `gaze:gaze_greater_wicked_rite`
- [Gaze Greater Wicked Corrupt Rite](spirit-rites/wicked/gaze-greater-wicked-corrupt-rite.md) — `gaze:corrupt_gaze_greater_wicked_rite`

## Registry authority

**Iron's Spell Registry:** `IronsCompat` registra 1 spell via `@AutoSpellConfig` quando `irons_spellbooks` está carregado (satisfeito no pack físico). Spell ID: `gaze:soulward_shield`.

**Malum Spirit Rite Registry:** `GazeRiteRegistry` mantém um `DeferredRegister<SpiritRiteType>` sob namespace `gaze` e registra exatamente 26 IDs acima. Todos referenciados no progression setup do provider.

A análise Java 21 do **JAR físico 1.1.7.1** provou 27 registros estáticos sem branches condicionais além do gate `Config.DISABLE_GAZE_RITES` (COMMON boolean, default `false`). [Dossiê](EXACT-BINARY-SPELLS-1.1.7.1.md).

## Identidades de suporte não-contadas

Não são contadas como spells/rites adicionais:
- 2 `GeasEffectType`: `pact_of_encroaching`, `domain_of_swords` (effect/status-like types)
- 8 Rune items provider-owned (item/equipment/passive identities)

## Authority boundary

Gaze é authority para as 27 identidades provider-owned (1 Iron's spell + 26 Spirit Rites) e progressão associada. Iron's Spells 'n Spellbooks continua authority para host spell registry, mana, casting, cooldowns. Malum continua authority para Spirit Rite/Geas substrates, Spirit cost economy e rite execution framework.

Fontes canônicas: [EXACT-1.1.7.1-SPELL-INVENTORY.md](EXACT-1.1.7.1-SPELL-INVENTORY.md), [README.md](README.md), [EVIDENCE-AND-PROVENANCE.md](EVIDENCE-AND-PROVENANCE.md).