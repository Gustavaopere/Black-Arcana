# Goodberry

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.0.7.1.md). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `farmers_spell:goodberry`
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

`Creates a goodberry that heals when consumed.`

## Efeito

Ao ser castado (instantâneo), cria uma `GoodberryEntity` com:

- **Cura:** `getSpellPower(level, caster)` = 0 (usa scaling da entidade ou cura fixa)
- **Duração:** 600 ticks (30 segundos)
- **Animação:** SLASH_ANIMATION

## Sons

- **Cast start:** `minecraft:block.sweet_berry_bush.pick`
- **Cast finish:** `minecraft:item.chorus_fruit.teleport`

## Parâmetros de nível (tabela)

| Nível | Mana Cost | Cooldown | Spell Power | Cura |
|-------|-----------|----------|-------------|------|
| 1     | 0         | 5s       | 0           | 0    |
| 2     | 0         | 5s       | 0           | 0    |
| 3     | 0         | 5s       | 0           | 0    |
| 4     | 0         | 5s       | 0           | 0    |
| 5     | 0         | 5s       | 0           | 0    |

*Nota: Spell power base 0 e por nível 0 indica que a cura vem da GoodberryEntity ou de outra fonte de scaling não capturada no AbstractSpell.*

## Evidência bytecode (SHA-1: CE0AB69210E38DA89AABC6F1A0993C6526B30517)

**Classe:** `com.chenjdy.farmers_spell.spells.GoodberrySpell`
**Registry:** `ModSpells.GOODBERRY = registerSpell("goodberry", GoodberrySpell::new)`

**Métodos relevantes:**
- `onCast(Level level, int spellLevel, LivingEntity caster, SpellCastSource source, MagicData magicData)` — Cria GoodberryEntity

**Descritores confirmados por `javap -p -s -c`:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` (valor: `farmers_spell:goodberry`)
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`
- `onCast`: `(Lnet/minecraft/world/level/Level;ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;Lio/redspace/ironsspellbooks/api/magic/MagicData;)V`

## Interoperabilidade

- **Escola:** Gluttony (provider-owned, `ModSchools.GLUTTONY`)
- **CastType:** INSTANT
- **Sistema de mana/cooldown:** Iron's Spellbooks padrão
- **Sem hooks mutadores** identificados; fail-closed

## Certificação

✅ **PERK-READY** — Contrato técnico estático nível 2 completo, universo 1.0.7.1 inventariado (8/8 spells), hash comprovado, evidência reproduzível.
