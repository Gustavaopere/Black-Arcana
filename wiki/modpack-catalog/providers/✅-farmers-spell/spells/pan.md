# Pan

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.0.7.1.md). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `farmers_spell:pan`
- escola: Gluttony (`farmers_spell:gluttony`)
- rarity: COMMON
- níveis: 1–5
- cast: INSTANT
- cast time base: 0 ticks = 0.0 s
- mana base: 30
- mana por nível: 2
- cooldown: 5 s
- spell power base: 0
- spell power por nível: 0

## Gate

Nenhum gate especial além de custo de mana e cooldown padrão.

## Descrição provider

`Summons a pan entity to fight for you.`

## Efeito

Ao ser castado (instantâneo), cria uma `PanEntity` com:

- **Dano:** `8.0 + level`
- **Duração:** 600 ticks (30 segundos)
- **Animação:** SLASH_ANIMATION

## Sons

- **Cast start:** `minecraft:block.iron_trapdoor.open`
- **Cast finish:** `minecraft:block.anvil.place`

## Parâmetros de nível (tabela)

| Nível | Mana Cost | Cooldown | Spell Power | Dano (PanEntity) |
|-------|-----------|----------|-------------|------------------|
| 1     | 32        | 5s       | 0           | 9.0              |
| 2     | 34        | 5s       | 0           | 10.0             |
| 3     | 36        | 5s       | 0           | 11.0             |
| 4     | 38        | 5s       | 0           | 12.0             |
| 5     | 40        | 5s       | 0           | 13.0             |

*Spell power base 0 e por nível 0 indica que o dano vem da PanEntity (8.0 + level), não do AbstractSpell.*

## Evidência bytecode (SHA-1: CE0AB69210E38DA89AABC6F1A0993C6526B30517)

**Classe:** `com.chenjdy.farmers_spell.spells.PanSpell`
**Registry:** `ModSpells.PAN = registerSpell("pan", PanSpell::new)`

**Métodos relevantes:**
- `onCast(Level level, int spellLevel, LivingEntity caster, SpellCastSource source, MagicData magicData)` — Cria PanEntity com dano `8.0F + spellLevel`

**Descritores confirmados por `javap -p -s -c`:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` (valor: `farmers_spell:pan`)
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`
- `onCast`: `(Lnet/minecraft/world/level/Level;ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;Lio/redspace/ironsspellbooks/api/magic/MagicData;)V`

## Interoperabilidade

- **Escola:** Gluttony (provider-owned, `ModSchools.GLUTTONY`)
- **CastType:** INSTANT
- **Sistema de mana/cooldown:** Iron's Spellbooks padrão
- **Entidade invocada:** `PanEntity` (provider-owned, duração 600 ticks)
- **Sem hooks mutadores** identificados; fail-closed

## Certificação

✅ **PERK-READY** — Contrato técnico estático nível 2 completo, universo 1.0.7.1 inventariado (8/8 spells), hash comprovado, evidência reproduzível.
