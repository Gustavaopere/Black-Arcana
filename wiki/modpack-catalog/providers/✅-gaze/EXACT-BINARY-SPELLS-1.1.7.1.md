# Gaze — Inventário Binário Exato 1.1.7.1

**Versão:** 1.1.7.1  \
**Minecraft:** 1.21.1  \
**Loader:** NeoForge  \
**JAR físico:** `gaze-1.1.7.1.jar`  \
**SHA-1:** `a8cb3190bde157f78160ce65c202ce2d47fb2041`  \
**SHA-256:** `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`  \
**Registries:** 
- Iron's `SpellRegistry` (provider-owned: 1 spell via `@AutoSpellConfig`)
- Malum `DeferredRegister<SpiritRiteType>` (provider-owned: 26 rites)
**Escolas:** `Ender` (Iron's), 7 famílias Malum Spirit Rite

---

## Universo de Identidades Registradas (27 total)

Todas as identidades abaixo são registradas no class initializer de seus respectivos registries. Nenhum registro condicional além do gate `Config.DISABLE_GAZE_RITES` (COMMON boolean), nenhum registro removido, nenhum alias. Contagem exata = 27.

### Iron's Spell (1)

| # | Spell ID | Classe | Escola | Rarity | Max Level | Cast Type | Fonte |
|---|----------|--------|--------|--------|-----------|-----------|-------|
| 1 | `gaze:soulward_shield` | `SoulwardShieldSpell` | Ender | LEGENDARY | 1 | INSTANT | `SOULWARD_SHIELD` em `IronsCompat` |

### Spirit Rites — Família Arcane (2 — sem variants corrupt)

| # | Rite ID | Classe | Family | Tier | Corrupt | Spirit Cost | Fonte |
|---|---------|--------|--------|------|---------|-------------|-------|
| 2 | `gaze:gaze_lesser_arcane_rite` | `GazeLesserArcaneRiteEffect` | Arcane | Lesser | Não | 1× Eldritch + 2× Arcane | JSON `gaze_lesser_arcane_rite.json` |
| 3 | `gaze:gaze_greater_arcane_rite` | `GazeGreaterArcaneRiteEffect` | Arcane | Greater | Não | 2× Eldritch + 4× Arcane | JSON `gaze_greater_arcane_rite.json` |

### Spirit Rites — Família Aerial (4)

| # | Rite ID | Classe | Family | Tier | Corrupt | Spirit Cost | Fonte |
|---|---------|--------|--------|------|---------|-------------|-------|
| 4 | `gaze:gaze_lesser_aerial_rite` | `GazeLesserAerialRiteEffect` | Aerial | Lesser | Não | 1× Eldritch + 2× Aerial | JSON `gaze_lesser_aerial_rite.json` |
| 5 | `gaze:corrupt_gaze_lesser_aerial_rite` | `GazeLesserAerialCorruptRiteEffect` | Aerial | Lesser | Sim | 1× Eldritch + 2× Aerial + 1× Wicked | JSON `corrupt_gaze_lesser_aerial_rite.json` |
| 6 | `gaze:gaze_greater_aerial_rite` | `GazeGreaterAerialRiteEffect` | Aerial | Greater | Não | 2× Eldritch + 4× Aerial | JSON `gaze_greater_aerial_rite.json` |
| 7 | `gaze:corrupt_gaze_greater_aerial_rite` | `GazeGreaterAerialCorruptRiteEffect` | Aerial | Greater | Sim | 2× Eldritch + 4× Aerial + 2× Wicked | JSON `corrupt_gaze_greater_aerial_rite.json` |

### Spirit Rites — Família Aqueous (4)

| # | Rite ID | Classe | Family | Tier | Corrupt | Spirit Cost | Fonte |
|---|---------|--------|--------|------|---------|-------------|-------|
| 8 | `gaze:gaze_lesser_aqueous_rite` | `GazeLesserAqueousRiteEffect` | Aqueous | Lesser | Não | 1× Eldritch + 2× Aqueous | JSON `gaze_lesser_aqueous_rite.json` |
| 9 | `gaze:corrupt_gaze_lesser_aqueous_rite` | `GazeLesserAqueousCorruptRiteEffect` | Aqueous | Lesser | Sim | 1× Eldritch + 2× Aqueous + 1× Wicked | JSON `corrupt_gaze_lesser_aqueous_rite.json` |
| 10 | `gaze:gaze_greater_aqueous_rite` | `GazeGreaterAqueousRiteEffect` | Aqueous | Greater | Não | 2× Eldritch + 4× Aqueous | JSON `gaze_greater_aqueous_rite.json` |
| 11 | `gaze:corrupt_gaze_greater_aqueous_rite` | `GazeGreaterAqueousCorruptRiteEffect` | Aqueous | Greater | Sim | 2× Eldritch + 4× Aqueous + 2× Wicked | JSON `corrupt_gaze_greater_aqueous_rite.json` |

### Spirit Rites — Família Earthen (4)

| # | Rite ID | Classe | Family | Tier | Corrupt | Spirit Cost | Fonte |
|---|---------|--------|--------|------|---------|-------------|-------|
| 12 | `gaze:gaze_lesser_earthen_rite` | `GazeLesserEarthenRiteEffect` | Earthen | Lesser | Não | 1× Eldritch + 2× Earthen | JSON `gaze_lesser_earthen_rite.json` |
| 13 | `gaze:corrupt_gaze_lesser_earthen_rite` | `GazeLesserEarthenCorruptRiteEffect` | Earthen | Lesser | Sim | 1× Eldritch + 2× Earthen + 1× Wicked | JSON `corrupt_gaze_lesser_earthen_rite.json` |
| 14 | `gaze:gaze_greater_earthen_rite` | `GazeGreaterEarthenRiteEffect` | Earthen | Greater | Não | 2× Eldritch + 4× Earthen | JSON `gaze_greater_earthen_rite.json` |
| 15 | `gaze:corrupt_gaze_greater_earthen_rite` | `GazeGreaterEarthenCorruptRiteEffect` | Earthen | Greater | Sim | 2× Eldritch + 4× Earthen + 2× Wicked | JSON `corrupt_gaze_greater_earthen_rite.json` |

### Spirit Rites — Família Infernal (4)

| # | Rite ID | Classe | Family | Tier | Corrupt | Spirit Cost | Fonte |
|---|---------|--------|--------|------|---------|-------------|-------|
| 16 | `gaze:gaze_lesser_infernal_rite` | `GazeLesserInfernalRiteEffect` | Infernal | Lesser | Não | 1× Eldritch + 2× Infernal | JSON `gaze_lesser_infernal_rite.json` |
| 17 | `gaze:corrupt_gaze_lesser_infernal_rite` | `GazeLesserInfernalCorruptRiteEffect` | Infernal | Lesser | Sim | 1× Eldritch + 2× Infernal + 1× Wicked | JSON `corrupt_gaze_lesser_infernal_rite.json` |
| 18 | `gaze:gaze_greater_infernal_rite` | `GazeGreaterInfernalRiteEffect` | Infernal | Greater | Não | 2× Eldritch + 4× Infernal | JSON `gaze_greater_infernal_rite.json` |
| 19 | `gaze:corrupt_gaze_greater_infernal_rite` | `GazeGreaterInfernalCorruptRiteEffect` | Infernal | Greater | Sim | 2× Eldritch + 4× Infernal + 2× Wicked | JSON `corrupt_gaze_greater_infernal_rite.json` |

### Spirit Rites — Família Sacred (4)

| # | Rite ID | Classe | Family | Tier | Corrupt | Spirit Cost | Fonte |
|---|---------|--------|--------|------|---------|-------------|-------|
| 20 | `gaze:gaze_lesser_sacred_rite` | `GazeLesserSacredRiteEffect` | Sacred | Lesser | Não | 1× Eldritch + 2× Sacred | JSON `gaze_lesser_sacred_rite.json` |
| 21 | `gaze:corrupt_gaze_lesser_sacred_rite` | `GazeLesserSacredCorruptRiteEffect` | Sacred | Lesser | Sim | 1× Eldritch + 2× Sacred + 1× Wicked | JSON `corrupt_gaze_lesser_sacred_rite.json` |
| 22 | `gaze:gaze_greater_sacred_rite` | `GazeGreaterSacredRiteEffect` | Sacred | Greater | Não | 2× Eldritch + 4× Sacred | JSON `gaze_greater_sacred_rite.json` |
| 23 | `gaze:corrupt_gaze_greater_sacred_rite` | `GazeGreaterSacredCorruptRiteEffect` | Sacred | Greater | Sim | 2× Eldritch + 4× Sacred + 2× Wicked | JSON `corrupt_gaze_greater_sacred_rite.json` |

### Spirit Rites — Família Wicked (4)

| # | Rite ID | Classe | Family | Tier | Corrupt | Spirit Cost | Fonte |
|---|---------|--------|--------|------|---------|-------------|-------|
| 24 | `gaze:gaze_lesser_wicked_rite` | `GazeLesserWickedRiteEffect` | Wicked | Lesser | Não | 1× Eldritch + 2× Wicked | JSON `gaze_lesser_wicked_rite.json` |
| 25 | `gaze:corrupt_gaze_lesser_wicked_rite` | `GazeLesserWickedCorruptRiteEffect` | Wicked | Lesser | Sim | 1× Eldritch + 2× Wicked + 1× Wicked | JSON `corrupt_gaze_lesser_wicked_rite.json` |
| 26 | `gaze:gaze_greater_wicked_rite` | `GazeGreaterWickedRiteEffect` | Wicked | Greater | Não | 2× Eldritch + 4× Wicked | JSON `gaze_greater_wicked_rite.json` |
| 27 | `gaze:corrupt_gaze_greater_wicked_rite` | `GazeGreaterWickedCorruptRiteEffect` | Wicked | Greater | Sim | 2× Eldritch + 4× Wicked + 2× Wicked | JSON `corrupt_gaze_greater_wicked_rite.json` |

---

## Identidades Excluídas da Métrica Semântica (0 contribuição)

| Tipo | Quantidade | IDs | Justificativa |
|------|------------|-----|---------------|
| `GeasEffectType` | 2 | `pact_of_encroaching`, `domain_of_swords` | Effect/status-like types, não discrete spell/rite actions |
| Rune Items | 8 | 8 rune items provider-owned | Item/equipment/passive identities, não standalone actions |

---

## Verificação Reproduzível

```bash
# Listar todas as classes de spell/rite no JAR
jar tf gaze-1.1.7.1.jar | grep -E "class.*(Soulward|RiteEffect)" | sort

# Verificar registros Iron's (@AutoSpellConfig)
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell

# Verificar DeferredRegister SpiritRiteType
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeRiteRegistry

# Extrair e inspecionar JSONs dos rites
jar xf gaze-1.1.7.1.jar data/gaze/malum/spirit_rites/
cat data/gaze/malum/spirit_rites/*.json

# Verificar GeasEffectType
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeGeasRegistry

# Verificar runes
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeRuneRegistry
```

---

## Notas Finais

- **Contagem exata binária:** 27 identidades provider-owned registradas estaticamente no JAR físico
- **Gate de config:** `Config.DISABLE_GAZE_RITES` (COMMON, default `false`) — quando `true`, suprime os 26 Spirit Rites; valor deployed não verificado
- **Autoridade:** Iron's = spell framework/cast settlement; Malum = Spirit Rite/Geas substrates; Gaze = addon identities apenas
- **Clean-room:** ARR — apenas fatos estruturais retidos; nenhum corpo de implementação, balance values, assets ou prose copiados