# `SOULWARD_SHIELD`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Iron's Spells 'n Spellbooks**
- Exact retained holder identity: `SOULWARD_SHIELD`
- State: `COUNTED_EXACT`

## 1. Identity

| Campo | Valor |
|-------|-------|
| Spell ID (ResourceLocation) | `gaze:soulward_shield` |
| Spell Class | `com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell` |
| Entity Class | `com.strawberry.gaze.compat.irons_spellbooks.entity.spells.SoulwardShieldEntity` |
| School | `Ender` (via `SchoolRegistry.ENDER_RESOURCE`) |
| Rarity | `LEGENDARY` (min) |
| Max Level | 1 |

## 2. Activation

| Parâmetro | Valor | Fonte |
|-----------|-------|-------|
| Cast Type | `INSTANT` | `getCastType()` |
| Base Mana Cost | 100 | `baseManaCost` field |
| Mana Cost Per Level | 25 | `manaCostPerLevel` field |
| Base Spell Power | 1 | `baseSpellPower` field |
| Spell Power Per Level | 10 | `spellPowerPerLevel` field |
| Cast Time | 0 ticks | `castTime` field |
| Cooldown | 3.0 seconds | `DefaultConfig.setCooldownSeconds(3.0)` |

**Casting Flow:**
1. Player casts spell (instant cast, no charge time)
2. `onCast()` computes shield HP from caster's `SoulWardData` attachment
3. Creates `SoulwardShieldEntity` at raycast position (3 blocks ahead) or 3 blocks in look direction
4. Entity added to level with caster as owner and computed spell power

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Craftable | `false` (`allowCrafting()` returns false) |
| Craftable By Player | `false` (`canBeCraftedBy()` returns false) |
| Requires Irons Spellbooks | Yes — `IronsCompat.init` gates registration behind `ModList.isLoaded("irons_spellbooks")` |
| Pack Satisfies Gate | Yes — `irons_spellbooks-1.21.1-3.16.3.jar` present (SHA-1: `017fd8140c477f9ae602cf95594f1c23bef1d6e3`) |
| Soul Ward Attachment | Caster must have `MalumAttachmentTypes.SOUL_WARD` data attachment |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Shield Entity Spawn | Spawns `SoulwardShieldEntity` at target position | `onCast()` line 78-86 |
| Shield HP | Derived from caster's current Soul Ward value | `getShieldHP()` line 90-92: `(SoulWardData)caster.getData(MalumAttachmentTypes.SOUL_WARD)).getSoulWard()` |
| Spell Power Transfer | Entity receives caster's computed spell power | `setSpellPower(this.getSpellPower(spellLevel, entity))` line 80 |
| Sound | `ILLUSIONER_CAST_SPELL` on cast finish | `getCastFinishSound()` line 74 |
| No Start Sound | `Optional.empty()` | `getCastStartSound()` line 62 |

**Shield Entity Behavior:** The `SoulwardShieldEntity` (separate class) handles the actual shielding mechanics — damage interception, duration, visual effects. This is Iron's-managed runtime; Gaze only provides the spawn parameters.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor | Observação |
|-----------|-----------------|------------|
| Shield HP | `caster.getData(MalumAttachmentTypes.SOUL_WARD).getSoulWard()` | Direct read from Malum attachment; no scaling formula in Gaze |
| Spell Power | `baseSpellPower + spellPowerPerLevel * (spellLevel - 1)` | Iron's standard: 1 + 10*(level-1); max level 1 → always 1 |
| Mana Cost | `baseManaCost + manaCostPerLevel * (spellLevel - 1)` | 100 + 25*(level-1); max level 1 → always 100 |
| Spawn Distance | Raycast up to 3.0 blocks, fallback 3.0 blocks in look direction | `Utils.raycastForEntity(level, entity, 3.0F, true)` |

**NÃO VERIFICADO:** Shield duration, damage absorption capacity, visual particles, entity tick behavior, despawn conditions — these belong to `SoulwardShieldEntity` (Iron's runtime).

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | Gaze `SpellRegistry` | Registers `Supplier<AbstractSpell>` for `SOULWARD_SHIELD` when Irons loaded |
| **Producer** | `SoulwardShieldSpell` class | Implements spell logic, computes shield HP from Malum attachment |
| **Consumer** | Iron's Spell Framework | Hosts casting, mana, cooldown, spell level, school, entity management |
| **Consumer** | `SoulwardShieldEntity` | Receives spawn pos, owner, spell power, shield HP; handles runtime shielding |
| **Consumer** | Malum `SoulWardData` | Provides current Soul Ward value as shield HP source |
| **Consumer** | Malum `MalumAttachmentTypes.SOUL_WARD` | Attachment type key for Soul Ward data |

**Boundary:** Gaze owns spell identity and HP derivation formula. Iron's owns cast settlement, entity lifecycle, mana/cooldown. Malum owns Soul Ward resource and attachment.

## 7. Authorship & State

| Atributo | Valor |
|----------|-------|
| Mod Author | Strawberry (Gaze) |
| Mod ID | `gaze` |
| Version | `1.1.7.1` |
| JAR SHA-1 | `a8cb3190bde157f78160ce65c202ce2d47fb2041` |
| JAR SHA-256 | `ef9d7ea7a56f1ba5547f4c7b90bf36c87807b9bb5a18c43b1f6c370d5b7e6c06` |
| Minecraft | 1.21.1 |
| Loader | NeoForge 21.1.248 |
| Audit Status | **EXACT HASH-MATCHED ARTIFACT / STRUCTURAL REGISTRY AUDIT CLOSED** |
| Catalog State | `COUNTED_EXACT` (Phase 2BJ) |
| Config Gate | None specific to this spell (Irons presence gate only) |
| Runtime QA | **NÃO VERIFICADO** — shield mechanics, entity behavior, server authority |

## 8. Interoperabilidade Observável

| Ponto | Status | Detalhe |
|-------|--------|---------|
| Iron's Spell Registry | ✅ Registrado | Via `IronsCompat.init` when `irons_spellbooks` loaded |
| Iron's School System | ✅ Ender | `SchoolRegistry.ENDER_RESOURCE` |
| Iron's Config System | ✅ Compatível | `DefaultConfig` with rarity, cooldown, max level |
| Malum Soul Ward | ✅ Consumido | Reads `SOUL_WARD` attachment for shield HP |
| Malum Attachment Types | ✅ Dependência | `MalumAttachmentTypes.SOUL_WARD` |
| Gaze Config | ❌ Nenhum | No Gaze-specific disable config for this spell |
| Black Arcana Adapter | ❌ Não existe | Fail-closed; no provider-native seam proven |

---

**Evidência Primária:**
- `GazeRiteRegistry` / `SpellRegistry` decompiled bytecode (structural)
- `SoulwardShieldSpell.class` decompiled (logic, formulas)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201, run `34676660467`)

**Limite da Prova:** Contrato técnico estático certificado. Runtime shielding mechanics, entity persistence, server/client sync, numerical balance em pack real — **NÃO VERIFICADO / fail-closed**.