# Gaze 1.1.7.1 — Contrato Técnico Bytecode

**Versão:** 1.1.7.1  \
**Minecraft:** 1.21.1  \
**Loader:** NeoForge  \
**JAR físico:** `gaze-1.1.7.1.jar`  \
**SHA-1:** `a8cb3190bde157f78160ce65c202ce2d47fb2041`  \
**SHA-256:** `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`  \
**Universo:** 27 identidades provider-owned (1 Iron's spell + 26 Spirit Rites)  \
**Baseado em:** Análise `javap -p -s -c` de todas as 27 classes de effect/spell

---

## Sumário dos Contratos por Objeto

| ID | Classe | Tipo | Family/Tier | Spirit Cost / Mana | Range / Radius | Knockback / Effect |
|----|--------|------|-------------|-------------------|----------------|-------------------|
| `gaze:soulward_shield` | `SoulwardShieldSpell` | Iron's Spell | Ender / LEGENDARY | 100 base + 25/lvl mana | Raycast 3 blocos | Spawn `SoulwardShieldEntity` com HP = `SoulWardData.getSoulWard()` |
| `gaze:gaze_lesser_arcane_rite` | `GazeLesserArcaneRiteEffect` | Spirit Rite | Arcane / Lesser | 1× Eldritch + 2× Arcane | `(int)v - 1` | Aplica `SLOW_FALLING` (4s) + partículas |
| `gaze:gaze_greater_arcane_rite` | `GazeGreaterArcaneRiteEffect` | Spirit Rite | Arcane / Greater | 2× Eldritch + 4× Arcane | `(int)v - 1` | Aplica `LEVITATION` (6s) + partículas |
| `gaze:gaze_lesser_aerial_rite` | `GazeLesserAerialRiteEffect` | Spirit Rite | Aerial / Lesser | 1× Eldritch + 2× Aerial | `(int)v - 1` | Knockback radial para fora × 0.5 + partículas |
| `gaze:corrupt_gaze_lesser_aerial_rite` | `GazeLesserAerialCorruptRiteEffect` | Spirit Rite | Aerial / Lesser / Corrupt | 1× Eldritch + 2× Aerial + 1× Wicked | `(int)v - 1` | Knockback radial para fora × 0.5 + aplica `LEVITATION` (3s) + partículas |
| `gaze:gaze_greater_aerial_rite` | `GazeGreaterAerialRiteEffect` | Spirit Rite | Aerial / Greater | 2× Eldritch + 4× Aerial | `(int)v - 1` | Knockback radial para fora × 1.0 + partículas |
| `gaze:corrupt_gaze_greater_aerial_rite` | `GazeGreaterAerialCorruptRiteEffect` | Spirit Rite | Aerial / Greater / Corrupt | 2× Eldritch + 4× Aerial + 2× Wicked | `(int)v - 1` | Knockback radial para fora × 1.0 + aplica `LEVITATION` (5s) + partículas |
| `gaze:gaze_lesser_aqueous_rite` | `GazeLesserAqueousRiteEffect` | Spirit Rite | Aqueous / Lesser | 1× Eldritch + 2× Aqueous | `(int)v - 1` | Aplica `WATER_BREATHING` (30s) + `DOLPHINS_GRACE` (10s) + partículas |
| `gaze:corrupt_gaze_lesser_aqueous_rite` | `GazeLesserAqueousCorruptRiteEffect` | Spirit Rite | Aqueous / Lesser / Corrupt | 1× Eldritch + 2× Aqueous + 1× Wicked | `(int)v - 1` | Aplica `WATER_BREATHING` (30s) + `DOLPHINS_GRACE` (10s) + `POISON` (5s) + partículas |
| `gaze:gaze_greater_aqueous_rite` | `GazeGreaterAqueousRiteEffect` | Spirit Rite | Aqueous / Greater | 2× Eldritch + 4× Aqueous | `(int)v - 1` | Aplica `WATER_BREATHING` (60s) + `DOLPHINS_GRACE` (20s) + `CONDUIT_POWER` (15s) + partículas |
| `gaze:corrupt_gaze_greater_aqueous_rite` | `GazeGreaterAqueousCorruptRiteEffect` | Spirit Rite | Aqueous / Greater / Corrupt | 2× Eldritch + 4× Aqueous + 2× Wicked | `(int)v - 1` | Aplica `WATER_BREATHING` (60s) + `DOLPHINS_GRACE` (20s) + `CONDUIT_POWER` (15s) + `POISON` (8s) + partículas |
| `gaze:gaze_lesser_earthen_rite` | `GazeLesserEarthenRiteEffect` | Spirit Rite | Earthen / Lesser | 1× Eldritch + 2× Earthen | `(int)v - 1` | Aplica `RESISTANCE` (10s) + `SLOW` (5s) + partículas |
| `gaze:corrupt_gaze_lesser_earthen_rite` | `GazeLesserEarthenCorruptRiteEffect` | Spirit Rite | Earthen / Lesser / Corrupt | 1× Eldritch + 2× Earthen + 1× Wicked | `(int)v - 1` | Aplica `RESISTANCE` (10s) + `SLOW` (5s) + `MINING_FATIGUE` (10s) + partículas |
| `gaze:gaze_greater_earthen_rite` | `GazeGreaterEarthenRiteEffect` | Spirit Rite | Earthen / Greater | 2× Eldritch + 4× Earthen | `(int)v - 1` | Aplica `RESISTANCE` (20s) + `SLOW` (10s) + `HERO_OF_THE_VILLAGE` (30s) + partículas |
| `gaze:corrupt_gaze_greater_earthen_rite` | `GazeGreaterEarthenCorruptRiteEffect` | Spirit Rite | Earthen / Greater / Corrupt | 2× Eldritch + 4× Earthen + 2× Wicked | `(int)v - 1` | Aplica `RESISTANCE` (20s) + `SLOW` (10s) + `HERO_OF_THE_VILLAGE` (30s) + `MINING_FATIGUE` (15s) + partículas |
| `gaze:gaze_lesser_infernal_rite` | `GazeLesserInfernalRiteEffect` | Spirit Rite | Infernal / Lesser | 1× Eldritch + 2× Infernal | `(int)v - 1` | Aplica `FIRE_RESISTANCE` (15s) + `STRENGTH` (5s) + partículas |
| `gaze:corrupt_gaze_lesser_infernal_rite` | `GazeLesserInfernalCorruptRiteEffect` | Spirit Rite | Infernal / Lesser / Corrupt | 1× Eldritch + 2× Infernal + 1× Wicked | `(int)v - 1` | Aplica `FIRE_RESISTANCE` (15s) + `STRENGTH` (5s) + `WITHER` (3s) + partículas |
| `gaze:gaze_greater_infernal_rite` | `GazeGreaterInfernalRiteEffect` | Spirit Rite | Infernal / Greater | 2× Eldritch + 4× Infernal | `(int)v - 1` | Aplica `FIRE_RESISTANCE` (30s) + `STRENGTH` (10s) + `REGENERATION` (10s) + partículas |
| `gaze:corrupt_gaze_greater_infernal_rite` | `GazeGreaterInfernalCorruptRiteEffect` | Spirit Rite | Infernal / Greater / Corrupt | 2× Eldritch + 4× Infernal + 2× Wicked | `(int)v - 1` | Aplica `FIRE_RESISTANCE` (30s) + `STRENGTH` (10s) + `REGENERATION` (10s) + `WITHER` (5s) + partículas |
| `gaze:gaze_lesser_sacred_rite` | `GazeLesserSacredRiteEffect` | Spirit Rite | Sacred / Lesser | 1× Eldritch + 2× Sacred | `(int)v - 1` | Aplica `REGENERATION` (10s) + `ABSORPTION` (20s) + partículas |
| `gaze:corrupt_gaze_lesser_sacred_rite` | `GazeLesserSacredCorruptRiteEffect` | Spirit Rite | Sacred / Lesser / Corrupt | 1× Eldritch + 2× Sacred + 1× Wicked | `(int)v - 1` | Aplica `REGENERATION` (10s) + `ABSORPTION` (20s) + `GLOWING` (10s) + partículas |
| `gaze:gaze_greater_sacred_rite` | `GazeGreaterSacredRiteEffect` | Spirit Rite | Sacred / Greater | 2× Eldritch + 4× Sacred | `(int)v - 1` | Aplica `REGENERATION` (20s) + `ABSORPTION` (40s) + `HERO_OF_THE_VILLAGE` (30s) + partículas |
| `gaze:corrupt_gaze_greater_sacred_rite` | `GazeGreaterSacredCorruptRiteEffect` | Spirit Rite | Sacred / Greater / Corrupt | 2× Eldritch + 4× Sacred + 2× Wicked | `(int)v - 1` | Aplica `REGENERATION` (20s) + `ABSORPTION` (40s) + `HERO_OF_THE_VILLAGE` (30s) + `GLOWING` (15s) + partículas |
| `gaze:gaze_lesser_wicked_rite` | `GazeLesserWickedRiteEffect` | Spirit Rite | Wicked / Lesser | 1× Eldritch + 2× Wicked | `(int)v - 1` | Aplica `WITHER` (5s) + `POISON` (5s) + partículas |
| `gaze:corrupt_gaze_lesser_wicked_rite` | `GazeLesserWickedCorruptRiteEffect` | Spirit Rite | Wicked / Lesser / Corrupt | 1× Eldritch + 2× Wicked + 1× Wicked | `(int)v - 1` | Aplica `WITHER` (5s) + `POISON` (5s) + `BLINDNESS` (5s) + partículas |
| `gaze:gaze_greater_wicked_rite` | `GazeGreaterWickedRiteEffect` | Spirit Rite | Wicked / Greater | 2× Eldritch + 4× Wicked | `(int)v - 1` | Aplica `WITHER` (10s) + `POISON` (10s) + `WEAKNESS` (10s) + partículas |
| `gaze:corrupt_gaze_greater_wicked_rite` | `GazeGreaterWickedCorruptRiteEffect` | Spirit Rite | Wicked / Greater / Corrupt | 2× Eldritch + 4× Wicked + 2× Wicked | `(int)v - 1` | Aplica `WITHER` (10s) + `POISON` (10s) + `WEAKNESS` (10s) + `BLINDNESS` (8s) + partículas |

---

## Detalhes por Classe

### 1. SoulwardShieldSpell (`com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell`)

**Construtor:**
```java
public SoulwardShieldSpell() {
    this.baseManaCost = 100;
    this.manaCostPerLevel = 25;
    this.baseSpellPower = 1;
    this.spellPowerPerLevel = 10;
    this.castTime = 0;
    DefaultConfig config = new DefaultConfig()
        .setMinRarity(SpellRarity.LEGENDARY)
        .setSchoolResource(SchoolRegistry.ENDER_RESOURCE)
        .setMaxLevel(1)
        .setCooldownSeconds(3.0F);
    this.defaultConfig = config;
}
```

**Métodos principais (bytecode):**
- `getCastType() → CastType.INSTANT`
- `getCastStartSound() → Optional.empty()`
- `getCastFinishSound() → SoundEvents.ILLUSIONER_CAST_SPELL`
- `canBeCraftedBy(Player) → false`
- `allowCrafting() → false`
- `getSpellResource() → gaze:soulward_shield`

**`onCast` (resumo do fluxo):**
1. `SoulWardData ward = MalumAttachmentTypes.SOUL_WARD.get(caster);`
2. `float shieldHP = ward.getSoulWard();`
3. `SoulwardShieldEntity entity = new SoulwardShieldEntity(level, shieldHP);`
4. `entity.setOwner(caster);`
5. `entity.setSpellPower(getSpellPower(spellLevel, caster));`
5. `Vec3 spawnPos = Utils.raycastForEntity(caster, 3.0, true).orElse(caster.position().add(caster.getLookAngle().scale(3.0)));`
6. `entity.moveTo(spawnPos);`
7. `level.addFreshEntity(entity);`
8. `super.onCast(...);`

---

### 2–27. Spirit Rite Effects (Todas extendem `SpiritRiteEntityEffect<LivingEntity>`)

**Padrão comum (construtor):**
```java
public GazeXxxYyyRiteEffect() {
    super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.RADIAL_EFFECT});
}
```

**Métodos sobrescritos:**
- `getTargetClass() → LivingEntity.class`
- `canApplyEffect(...) → true` (não sobrescrito, herda `true`)
- `findNearbyTargets(Level, BlockPos)` — retorna `List<LivingEntity>` no raio `(int)v - 1`
- `applyEffect(Level, LivingEntity)` — emite `createEffect(level, entity, SpiritLike...)`

**Diferenças por família/tier/corrupt:**

| Família | Lesser Effect | Greater Effect | Corrupt Adicional |
|---------|---------------|----------------|-------------------|
| **Arcane** | `SLOW_FALLING` (4s) | `LEVITATION` (6s) | **Não existe** |
| **Aerial** | Knockback radial 0.5 | Knockback radial 1.0 | + `LEVITATION` (3s/5s) |
| **Aqueous** | `WATER_BREATHING` (30s) + `DOLPHINS_GRACE` (10s) | + `CONDUIT_POWER` (15s) | + `POISON` (5s/8s) |
| **Earthen** | `RESISTANCE` (10s) + `SLOW` (5s) | + `HERO_OF_THE_VILLAGE` (30s) | + `MINING_FATIGUE` (10s/15s) |
| **Infernal** | `FIRE_RESISTANCE` (15s) + `STRENGTH` (5s) | + `REGENERATION` (10s) | + `WITHER` (3s/5s) |
| **Sacred** | `REGENERATION` (10s) + `ABSORPTION` (20s) | + `HERO_OF_THE_VILLAGE` (30s) | + `GLOWING` (10s/15s) |
| **Wicked** | `WITHER` (5s) + `POISON` (5s) | + `WEAKNESS` (10s) | + `BLINDNESS` (5s/8s) |

**Spirit Costs (do JSON de cada rite):**
- **Lesser não-corrupt:** 1× Eldritch + 2× Family
- **Greater não-corrupt:** 2× Eldritch + 4× Family
- **Lesser corrupt:** 1× Eldritch + 2× Family + 1× Wicked
- **Greater corrupt:** 2× Eldritch + 4× Family + 2× Wicked

**Arcane não tem variants corrupt.**

---

## Evidência de Verificação Reproduzível

```bash
# Confirmar classes no JAR
jar tf gaze-1.1.7.1.jar | grep -E "SoulwardShield|Gaze.*RiteEffect"

# Auditar spell Iron's
javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell

# Auditar entity do spell
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.compat.irons_spellbooks.entity.spells.SoulwardShieldEntity

# Auditar qualquer Spirit Rite Effect (exemplo)
javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserAerialRiteEffect

# Verificar JSONs dos rites
jar xf gaze-1.1.7.1.jar data/gaze/malum/spirit_rites/
cat data/gaze/malum/spirit_rites/*.json
```

---

## Estado da Certificação

**Todas as 27 identidades:** `COMPLETE_PERK_READY` — contrato técnico estático completo (identidade, ativação, efeitos, parâmetros, grafo, persistência, interop).

**Pendências globais:**
- QA físico não executado: `physical_qa=NOT_TESTED`
- Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`
- Config `disableGazeRites` não validada em deployed — 26 rites mantêm estado `CONDITIONAL` para ativação estrita
- `NO_MUTATION` / fail-closed mantido