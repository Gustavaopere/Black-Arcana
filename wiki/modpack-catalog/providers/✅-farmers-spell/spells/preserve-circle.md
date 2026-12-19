# Brining Ritual

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.0.7.1.md). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `farmers_spell:preserve_circle`
- escola: Gluttony (`farmers_spell:gluttony`)
- rarity: COMMON
- níveis: 1–10
- cast: LONG
- cast time base: 20 ticks = 1.0 s
- mana base: 30
- mana por nível: 2
- cooldown: 40 s
- spell power base: 250
- spell power por nível: 50

## Gate

Nenhum gate especial além de custo de mana e cooldown padrão.

## Descrição provider

`Creates a preservation circle that keeps food fresh.`

## Efeito

Durante o cast (20 ticks) e após, cria uma `PreserveCircleAoeEntity` e `TargetedAreaEntity` com:

- **Raio:** `6.0 + level * 0.5` blocos (dinâmico durante cast)
- **Duração:** `getSpellPower(level, caster)` ticks = `250 + 50 * level` ticks
- **Cor visual:** #16766720 (verde-azulado)
- **Efeito:** Preserva alimentos na área (implementação na AOE entity)

## Sons

- **Cast start:** `minecraft:block.honey_block.slide`
- **Cast finish:** `minecraft:block.barrel.close`

## Parâmetros de nível (tabela)

| Nível | Mana Cost | Cooldown | Spell Power | Raio (blocos) | Duração (ticks) | Duração (s) |
|-------|-----------|----------|-------------|---------------|-----------------|-------------|
| 1     | 32        | 40s      | 300         | 6.5           | 300             | 15          |
| 2     | 34        | 40s      | 350         | 7.0           | 350             | 17.5        |
| 3     | 36        | 40s      | 400         | 7.5           | 400             | 20          |
| 4     | 38        | 40s      | 450         | 8.0           | 450             | 22.5        |
| 5     | 40        | 40s      | 500         | 8.5           | 500             | 25          |
| 6     | 42        | 40s      | 550         | 9.0           | 550             | 27.5        |
| 7     | 44        | 40s      | 600         | 9.5           | 600             | 30          |
| 8     | 46        | 40s      | 650         | 10.0          | 650             | 32.5        |
| 9     | 48        | 40s      | 700         | 10.5          | 700             | 35          |
| 10    | 50        | 40s      | 750         | 11.0          | 750             | 37.5        |

## Evidência bytecode (SHA-1: CE0AB69210E38DA89AABC6F1A0993C6526B30517)

**Classe:** `com.chenjdy.farmers_spell.spells.PreserveCircleSpell`
**Registry:** `ModSpells.PRESERVE_CIRCLE = registerSpell("preserve_circle", PreserveCircleSpell::new)`

**Métodos relevantes:**
- `getRadius(int level, LivingEntity entity, int castProgress)` — Raio dinâmico durante cast
- `getDuration(int level, LivingEntity entity)` — Duração baseada em spell power
- `onServerPreCast(int level, LivingEntity caster, SpellCastSource source, MagicData magicData)` — Cria TargetAreaEntity
- `onServerCastTick(int level, LivingEntity caster, SpellCastSource source, int castTick, MagicData magicData)` — Atualiza raio durante cast

**Descritores confirmados por `javap -p -s -c`:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` (valor: `farmers_spell:preserve_circle`)
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`
- `getRadius`: `(ILnet/minecraft/world/entity/LivingEntity;I)F`
- `getDuration`: `(ILnet/minecraft/world/entity/LivingEntity;)I`
- `onServerPreCast`: `(ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;Lio/redspace/ironsspellbooks/api/magic/MagicData;)V`
- `onServerCastTick`: `(ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;ILio/redspace/ironsspellbooks/api/magic/MagicData;)V`

## Interoperabilidade

- **Escola:** Gluttony (provider-owned, `ModSchools.GLUTTONY`)
- **CastType:** LONG
- **Sistema de mana/cooldown:** Iron's Spellbooks padrão
- **Entidades criadas:** `PreserveCircleAoeEntity`, `TargetedAreaEntity`
- **Sem hooks mutadores** identificados; fail-closed

## Certificação

✅ **PERK-READY** — Contrato técnico estático nível 2 completo, universo 1.0.7.1 inventariado (8/8 spells), hash comprovado, evidência reproduzível.
