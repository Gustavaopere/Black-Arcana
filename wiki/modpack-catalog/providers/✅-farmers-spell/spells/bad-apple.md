# Rotten Apple

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.0.7.1.md). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `farmers_spell:bad_apple`
- escola: Gluttony (`farmers_spell:gluttony`)
- rarity: COMMON
- níveis: 1–5
- cast: LONG
- cast time base: 20 ticks = 1.0 s
- mana base: 30
- mana por nível: 2
- cooldown: 35 s
- spell power base: 300
- spell power por nível: 0

## Gate

Nenhum gate especial além de custo de mana e cooldown padrão.

## Descrição provider

`Throws 8 chaos slashes in a circle around the caster.`

## Efeito

Ao finalizar o cast (20 ticks), cria 8 `ChaosSlashProjectile` em ângulos de 45° (0°, 45°, 90°, 135°, 180°, 225°, 270°, 315°) com:

- **Raio da área:** `8 + 2 * (level - 1)` blocos
- **Dano por projétil:** `getSpellPower(level, caster)` = 300 (fixo, não escala com nível)
- **Tipo de corte:** 0
- **Velocidade:** padrão do projétil

## Sons

- **Cast start:** `farmers_spell:baian`
- **Cast finish:** `minecraft:entity.player.attack.sweep`

## Parâmetros de nível (tabela)

| Nível | Mana Cost | Cooldown | Spell Power | Raio (blocos) |
|-------|-----------|----------|-------------|---------------|
| 1     | 32        | 35s      | 300         | 8             |
| 2     | 34        | 35s      | 300         | 10            |
| 3     | 36        | 35s      | 300         | 12            |
| 4     | 38        | 35s      | 300         | 14            |
| 5     | 40        | 35s      | 300         | 16            |

## Evidência bytecode (SHA-1: CE0AB69210E38DA89AABC6F1A0993C6526B30517)

**Classe:** `com.chenjdy.farmers_spell.spells.BadAppleSpell`
**Registry:** `ModSpells.BAD_APPLE = registerSpell("bad_apple", BadAppleSpell::new)`

**Métodos relevantes:**
- `getUniqueInfo(int level, LivingEntity entity)` — Linha 13-22: Retorna raio e dano
- `onCast(Level level, int spellLevel, LivingEntity caster, SpellCastSource source, MagicData magicData)` — Linha 24-65: Loop 8 iterações criando ChaosSlashProjectile

**Descritores confirmados por `javap -p -s -c`:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` (valor: `farmers_spell:bad_apple`)
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`
- `getUniqueInfo`: `(ILnet/minecraft/world/entity/LivingEntity;)Ljava/util/List;`
- `onCast`: `(Lnet/minecraft/world/level/Level;ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;Lio/redspace/ironsspellbooks/api/magic/MagicData;)V`

## Interoperabilidade

- **Escola:** Gluttony (provider-owned, `ModSchools.GLUTTONY`)
- **CastType:** LONG (herdado de AbstractSpell via DefaultConfig)
- **Sistema de mana/cooldown:** Iron's Spellbooks padrão
- **Sem hooks mutadores** identificados; fail-closed

## Certificação

✅ **PERK-READY** — Contrato técnico estático nível 2 completo, universo 1.0.7.1 inventariado (8/8 spells), hash comprovado, evidência reproduzível.
