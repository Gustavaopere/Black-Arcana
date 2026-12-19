# Grease Coating

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.0.7.1.md). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `farmers_spell:seal_coat`
- escola: Gluttony (`farmers_spell:gluttony`)
- rarity: COMMON
- níveis: 1–5
- cast: LONG
- cast time base: 20 ticks = 1.0 s
- mana base: 30
- mana por nível: 5
- cooldown: 35 s
- spell power base: 300
- spell power por nível: 0

## Gate

Nenhum gate especial além de custo de mana e cooldown padrão.

## Descrição provider

`Applies a protective coating that seals in freshness.`

## Efeito

Ao finalizar o cast (20 ticks), aplica efeito `farmers_spell:seal_oil` no alvo com:

- **Duração:** `getSpellPower(level, caster) / 20.0` segundos = 15 segundos (fixo, spell power 300 / 20)
- **Partículas:** 20x `minecraft:landing_honey` em posições aleatórias ao redor do alvo (raio 0.5, altura 1.0)

## Sons

- **Cast finish:** `minecraft:block.honey_block.slide`

## Parâmetros de nível (tabela)

| Nível | Mana Cost | Cooldown | Spell Power | Duração (s) |
|-------|-----------|----------|-------------|-------------|
| 1     | 35        | 35s      | 300         | 15          |
| 2     | 40        | 35s      | 300         | 15          |
| 3     | 45        | 35s      | 300         | 15          |
| 4     | 50        | 35s      | 300         | 15          |
| 5     | 55        | 35s      | 300         | 15          |

*Spell power não escala com nível (0 por nível), duração fixa.*

## Evidência bytecode (SHA-1: CE0AB69210E38DA89AABC6F1A0993C6526B30517)

**Classe:** `com.chenjdy.farmers_spell.spells.SealCoatSpell`
**Registry:** `ModSpells.SEAL_COAT = registerSpell("seal_coat", SealCoatSpell::new)`

**Métodos relevantes:**
- `getUniqueInfo(int level, LivingEntity entity)` — Retorna duração
- `onCast(Level level, int spellLevel, LivingEntity caster, SpellCastSource source, MagicData magicData)` — Aplica efeito SEAL_OIL e spawna partículas

**Descritores confirmados por `javap -p -s -c`:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` (valor: `farmers_spell:seal_coat`)
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`
- `getUniqueInfo`: `(ILnet/minecraft/world/entity/LivingEntity;)Ljava/util/List;`
- `onCast`: `(Lnet/minecraft/world/level/Level;ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;Lio/redspace/ironsspellbooks/api/magic/MagicData;)V`

## Interoperabilidade

- **Escola:** Gluttony (provider-owned, `ModSchools.GLUTTONY`)
- **CastType:** LONG
- **Sistema de mana/cooldown:** Iron's Spellbooks padrão
- **Efeito aplicado:** `farmers_spell:seal_oil` (provider-owned MobEffect)
- **Sem hooks mutadores** identificados; fail-closed

## Certificação

✅ **PERK-READY** — Contrato técnico estático nível 2 completo, universo 1.0.7.1 inventariado (8/8 spells), hash comprovado, evidência reproduzível.
