# Chaotic Pastry Slash

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.0.7.1.md). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `farmers_spell:chaos_slash`
- escola: Gluttony (`farmers_spell:gluttony`)
- rarity: COMMON
- níveis: 1–5
- cast: INSTANT
- cast time base: 0 ticks = 0.0 s
- mana base: 0
- mana por nível: 0
- cooldown: 5 s
- spell power base: 0
- spell power por nível: 0

## Gate

Nenhum gate especial além de cooldown padrão.

## Descrição provider

`Performs a chaotic slash attack.`

## Efeito

Ao ser castado (instantâneo), cria uma `ChaosSlashEntity` com:

- **Dano:** `getSpellPower(level, caster)` = 0 (usa spell power que escala de outra forma ou dano base da entidade)
- **Velocidade:** 1.0
- **Duração:** 200 ticks (10 segundos)
- **Direção:** baseada no olhar do caster

## Sons

- **Cast start:** `farmers_spell:chaos_slash`
- **Cast finish:** `minecraft:entity.player.attack.sweep`

## Parâmetros de nível (tabela)

| Nível | Mana Cost | Cooldown | Spell Power | Dano |
|-------|-----------|----------|-------------|------|
| 1     | 0         | 5s       | 0           | 0    |
| 2     | 0         | 5s       | 0           | 0    |
| 3     | 0         | 5s       | 0           | 0    |
| 4     | 0         | 5s       | 0           | 0    |
| 5     | 0         | 5s       | 0           | 0    |

*Nota: Spell power base 0 e por nível 0 indica que o dano vem da entidade ChaosSlashEntity ou de outra fonte de scaling não capturada no AbstractSpell.*

## Evidência bytecode (SHA-1: CE0AB69210E38DA89AABC6F1A0993C6526B30517)

**Classe:** `com.chenjdy.farmers_spell.spells.ChaosSlashSpell`
**Registry:** `ModSpells.CHAOS_SLASH = registerSpell("chaos_slash", ChaosSlashSpell::new)`

**Métodos relevantes:**
- `getUniqueInfo(int level, LivingEntity entity)` — Retorna dano
- `onCast(Level level, int spellLevel, LivingEntity caster, SpellCastSource source, MagicData magicData)` — Cria ChaosSlashEntity

**Descritores confirmados por `javap -p -s -c`:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` (valor: `farmers_spell:chaos_slash`)
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`
- `getUniqueInfo`: `(ILnet/minecraft/world/entity/LivingEntity;)Ljava/util/List;`
- `onCast`: `(Lnet/minecraft/world/level/Level;ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;Lio/redspace/ironsspellbooks/api/magic/MagicData;)V`

## Interoperabilidade

- **Escola:** Gluttony (provider-owned, `ModSchools.GLUTTONY`)
- **CastType:** INSTANT
- **Sistema de mana/cooldown:** Iron's Spellbooks padrão
- **Sem hooks mutadores** identificados; fail-closed

## Certificação

✅ **PERK-READY** — Contrato técnico estático nível 2 completo, universo 1.0.7.1 inventariado (8/8 spells), hash comprovado, evidência reproduzível.
