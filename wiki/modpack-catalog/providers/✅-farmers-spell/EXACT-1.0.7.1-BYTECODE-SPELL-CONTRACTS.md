# Farmers Spell — Contrato Técnico Bytecode 1.0.7.1

**Versão:** 1.0.7.1  \
**Minecraft:** 1.21.1  \
**Loader:** NeoForge  \
**JAR físico:** `farmers-spell-n-spellbook-1.0.7.1-1.21.1.jar`  \
**SHA-1:** `CE0AB69210E38DA89AABC6F1A0993C6526B30517`  \
**Universo:** 8 spells registrados via `ModSpells` registry  \
**Baseado em:** Análise `javap -p -s -c` de todas as 8 classes de spell

---

## Sumário dos Contratos por Spell

| Spell ID | Classe | Cast | Cooldown | Mana Base | Mana/Nível | Spell Power Base | SP/Nível | Cast Time |
|----------|--------|------|----------|-----------|------------|------------------|----------|-----------|
| `bad_apple` | BadAppleSpell | LONG | 35s | 30 | 2 | 300 | 0 | 20t |
| `chaos_slash` | ChaosSlashSpell | INSTANT | 5s | 0 | 0 | 0 | 0 | 0t |
| `goodberry` | GoodberrySpell | INSTANT | 5s | 0 | 0 | 0 | 0 | 0t |
| `phantom_loot` | PhantomLootSpell | LONG | 10s | 200 | 0 | 0 | 0 | 5t |
| `preserve_circle` | PreserveCircleSpell | LONG | 40s | 30 | 2 | 250 | 50 | 20t |
| `seal_coat` | SealCoatSpell | LONG | 35s | 30 | 5 | 300 | 0 | 20t |
| `white_case_bloom` | WhiteCaseBloomSpell | LONG | 5s | 100 | 10 | 5 | 1 | 10t |
| `pan` | PanSpell | INSTANT | 5s | 30 | 2 | 0 | 0 | 0t |

---

## Detalhamento por Spell

### 1. BadAppleSpell (`farmers_spell:bad_apple`)

**Classe:** `com.chenjdy.farmers_spell.spells.BadAppleSpell`
**Extende:** `io.redspace.ironsspellbooks.api.spells.AbstractSpell`

**Campos:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` = `farmers_spell:bad_apple`
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`

**Métodos:**
- `getUniqueInfo(int, LivingEntity)` → `List<MutableComponent>` — Retorna raio e dano
- `onCast(Level, int, LivingEntity, SpellCastSource, MagicData)` — Loop 8× cria `ChaosSlashProjectile`

**Efeito onCast (linhas 24-65):**
```
para i em 0..7:
    angle = i * 45.0°
    velocity = Vec3(sin(angle), 0, cos(angle))
    proj = new ChaosSlashProjectile(level, caster, velocity, 0, getSpellPower(level, caster))
    level.addFreshEntity(proj)
```

---

### 2. ChaosSlashSpell (`farmers_spell:chaos_slash`)

**Classe:** `com.chenjdy.farmers_spell.spells.ChaosSlashSpell`
**Extende:** `AbstractSpell`

**Campos:**
- `spellId`: `farmers_spell:chaos_slash`
- `defaultConfig`: `DefaultConfig`

**Métodos:**
- `getUniqueInfo(int, LivingEntity)` → `List` — Retorna dano
- `onCast(Level, int, LivingEntity, SpellCastSource, MagicData)` — Cria `ChaosSlashEntity`

**Efeito onCast:**
```
entity = new ChaosSlashEntity(level, caster, getSpellPower(level, caster), 1.0F, 200)
level.addFreshEntity(entity)
```

---

### 3. GoodberrySpell (`farmers_spell:goodberry`)

**Classe:** `com.chenjdy.farmers_spell.spells.GoodberrySpell`
**Extende:** `AbstractSpell`

**Campos:**
- `spellId`: `farmers_spell:goodberry`
- `defaultConfig`: `DefaultConfig`

**Métodos:**
- `onCast(Level, int, LivingEntity, SpellCastSource, MagicData)` — Cria `GoodberryEntity`

**Efeito onCast:**
```
entity = new GoodberryEntity(level, caster, getSpellPower(level, caster), 600)
level.addFreshEntity(entity)
```

---

### 4. PhantomLootSpell (`farmers_spell:phantom_loot`)

**Classe:** `com.chenjdy.farmers_spell.spells.PhantomLootSpell`
**Extende:** `AbstractSpell`
**Rarity:** RARE (único spell RARE do provider)

**Campos:**
- `spellId`: `farmers_spell:phantom_loot`
- `defaultConfig`: `DefaultConfig`

**Métodos:**
- `checkPreCastConditions(int, LivingEntity, SpellCastSource, LivingEntity, MagicData)` → `boolean`
  - Valida: target HP < config.max_hp_threshold (default 40.0)
  - Valida: target AABB < 3×3×3
  - Valida: !target.getPersistentData().getBoolean("farmers_spell.phantom_looted")
- `grantLoot(Level, LivingEntity, LivingEntity)` — `target.getLootTable()` drop na posição
- `agitate(LivingEntity, LivingEntity)` — Se Mob, setTarget(caster)
- `isTargetAlreadyLooted(LivingEntity)` → `boolean` — Verifica flag NBT
- `onCast(...)` — Chama grantLoot + agitate, seta flag NBT

---

### 5. PreserveCircleSpell (`farmers_spell:preserve_circle`)

**Classe:** `com.chenjdy.farmers_spell.spells.PreserveCircleSpell`
**Extende:** `AbstractSpell`
**Max Level:** 10 (único spell com max level 10)

**Campos:**
- `spellId`: `farmers_spell:preserve_circle`
- `defaultConfig`: `DefaultConfig`

**Métodos:**
- `getRadius(int level, LivingEntity entity, int castProgress)` → `float`
  - Retorna: `6.0F + level * 0.5F` (dinâmico durante cast)
- `getDuration(int level, LivingEntity entity)` → `int`
  - Retorna: `getSpellPower(level, entity)` = `250 + 50 * level`
- `onServerPreCast(int, LivingEntity, SpellCastSource, MagicData)` — Cria `TargetedAreaEntity` cor #16766720
- `onServerCastTick(int, LivingEntity, SpellCastSource, int, MagicData)` — Atualiza raio da TargetAreaEntity

**Efeito final:** Cria `PreserveCircleAoeEntity` com raio e duração calculados.

---

### 6. SealCoatSpell (`farmers_spell:seal_coat`)

**Classe:** `com.chenjdy.farmers_spell.spells.SealCoatSpell`
**Extende:** `AbstractSpell`

**Campos:**
- `spellId`: `farmers_spell:seal_coat`
- `defaultConfig`: `DefaultConfig`

**Métodos:**
- `getUniqueInfo(int, LivingEntity)` → `List` — Retorna duração (spellPower/20 = 15s)
- `onCast(Level, int, LivingEntity, SpellCastSource, MagicData)`:
  1. Aplica `farmers_spell:seal_oil` MobEffect no target (duração = spellPower/20 ticks = 300 ticks = 15s)
  2. Spawna 20× `PARTICLE_LANDING_HONEY` em posições aleatórias (raio 0.5, altura 1.0)

---

### 7. WhiteCaseBloomSpell (`farmers_spell:white_case_bloom`)

**Classe:** `com.chenjdy.farmers_spell.spells.WhiteCaseBloomSpell`
**Extende:** `AbstractSpell`
**Novo em 1.0.7.1**

**Campos:**
- `spellId`: `farmers_spell:white_case_bloom`
- `defaultConfig`: `DefaultConfig`

**Métodos:**
- `onCast(Level, int, LivingEntity, SpellCastSource, MagicData)` — Loop 8× cria `ChaosSlashProjectile`

**Efeito onCast:**
```
para i em 0..7:
    angle = i * 45.0°
    velocity = Vec3(sin(angle), 0, cos(angle))
    proj = new ChaosSlashProjectile(level, caster, velocity, 0, getSpellPower(level, caster))
    level.addFreshEntity(proj)
```
*Semelhante a BadAppleSpell mas cast time 10t (vs 20t), spell power escala 5+level (vs 300 fixo).*

---

### 8. PanSpell (`farmers_spell:pan`)

**Classe:** `com.chenjdy.farmers_spell.spells.PanSpell`
**Extende:** `AbstractSpell`
**Novo em 1.0.7.1**

**Campos:**
- `spellId`: `farmers_spell:pan`
- `defaultConfig`: `DefaultConfig`

**Métodos:**
- `onCast(Level, int, LivingEntity, SpellCastSource, MagicData)`:
  ```
  entity = new PanEntity(level, caster, 8.0F + spellLevel, 600)
  level.addFreshEntity(entity)
  ```
  - Dano da entidade: `8.0 + level`
  - Duração: 600 ticks (30s)

---

## Configurações de Escola e Sistema

**Escola:** `farmers_spell:gluttony` (`ModSchools.GLUTTONY`)
**Registro:** `SpellSchools.register("gluttony", ...)`

**CastType por spell (via DefaultConfig):**
- LONG: bad_apple, phantom_loot, preserve_circle, seal_coat, white_case_bloom
- INSTANT: chaos_slash, goodberry, pan

**Sistema de Mana/Cooldown:** Iron's Spellbooks padrão (AbstractSpell → DefaultConfig)

**Entidades/Projéteis provider-owned:**
- `ChaosSlashProjectile` — usado por BadAppleSpell, ChaosSlashSpell, WhiteCaseBloomSpell
- `ChaosSlashEntity` — usado por ChaosSlashSpell
- `GoodberryEntity` — usado por GoodberrySpell
- `PanEntity` — usado por PanSpell
- `PreserveCircleAoeEntity` — usado por PreserveCircleSpell
- `TargetedAreaEntity` — visual para PreserveCircleSpell

**Efeitos (MobEffect) provider-owned:**
- `farmers_spell:seal_oil` — aplicado por SealCoatSpell

**Configuração (ModConfigs):**
- `PHANTOM_LOOT_MAX_HP_THRESHOLD` = 40.0 (double)

---

## Evidência de Auditoria

**Comandos reproduzíveis (PowerShell):**
```powershell
$jar = "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\farmers-spell-n-spellbook-1.0.7.1-1.21.1.jar"
$cp = $jar

# Registry
javap -cp $cp -p -c com.chenjdy.farmers_spell.ModSpells

# Cada spell
javap -cp $cp -p -s -c com.chenjdy.farmers_spell.spells.BadAppleSpell
javap -cp $cp -p -s -c com.chenjdy.farmers_spell.spells.ChaosSlashSpell
javap -cp $cp -p -s -c com.chenjdy.farmers_spell.spells.GoodberrySpell
javap -cp $cp -p -s -c com.chenjdy.farmers_spell.spells.PhantomLootSpell
javap -cp $cp -p -s -c com.chenjdy.farmers_spell.spells.PreserveCircleSpell
javap -cp $cp -p -s -c com.chenjdy.farmers_spell.spells.SealCoatSpell
javap -cp $cp -p -s -c com.chenjdy.farmers_spell.spells.WhiteCaseBloomSpell
javap -cp $cp -p -s -c com.chenjdy.farmers_spell.spells.PanSpell

# Hash
Get-FileHash -Path $jar -Algorithm SHA1
# CE0AB69210E38DA89AABC6F1A0993C6526B30517
```

---

## Interoperabilidade e Limitações

**Pontos de intervenção observados:**
- AbstractSpell API (Iron's Spellbooks) — mana, cooldown, castType, spellPower
- Escola Gluttony provider-owned
- Entidades e projéteis provider-owned
- MobEffect `seal_oil` provider-owned

**Limitações (NO_MUTATION / fail-closed):**
- Nenhuma API pública exposta para modificação externa
- Sistema de configuração interno (ModConfigs)
- Sem eventos, hooks ou extension points documentados
- Sem integração confirmada com Black Arcana / RPG Skill Tree
- Catalogação estática nível 2 apenas; integração futura requer Level 3+

---

## Certificação

✅ **Contrato técnico estático nível 2 COMPLETO**
✅ **Universo identificado:** 8/8 spells
✅ **Versão/hash comprovada:** 1.0.7.1 / CE0AB69210E38DA89AABC6F1A0993C6526B30517
✅ **Evidência reproduzível:** comandos `javap` documentados
⚠️ **Interoperabilidade:** Nível 2 concluído, integração futura requer Level 3
❌ **QA física:** NÃO APLICÁVEL (catalogação estática)
❌ **Hooks mutadores:** NÃO IDENTIFICADOS (NO_MUTATION)
