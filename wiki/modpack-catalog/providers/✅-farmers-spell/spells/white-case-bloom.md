# White Case Bloom

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.0.7.1.md). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `farmers_spell:white_case_bloom`
- escola: Gluttony (`farmers_spell:gluttony`)
- rarity: COMMON
- níveis: 1–5
- cast: LONG
- cast time base: 10 ticks = 0.5 s
- mana base: 100
- mana por nível: 10
- cooldown: 5 s
- spell power base: 5
- spell power por nível: 1

## Gate

Nenhum gate especial além de custo de mana e cooldown padrão.

## Descrição provider

`Blooms a volley of chaos slashes.`

## Efeito

Ao finalizar o cast (10 ticks), cria 8 `ChaosSlashProjectile` em ângulos de 45° (0°, 45°, 90°, 135°, 180°, 225°, 270°, 315°) com:

- **Dano por projétil:** `getSpellPower(level, caster)` = `5 + level`
- **Tipo de corte:** 0
- **Velocidade:** padrão do projétil

## Sons

- **Cast start:** `farmers_spell:baian`
- **Cast finish:** `minecraft:entity.player.attack.sweep`

## Parâmetros de nível (tabela)

| Nível | Mana Cost | Cooldown | Spell Power | Dano/projétil |
|-------|-----------|----------|-------------|---------------|
| 1     | 110       | 5s       | 6           | 6             |
| 2     | 120       | 5s       | 7           | 7             |
| 3     | 130       | 5s       | 8           | 8             |
| 4     | 140       | 5s       | 9           | 9             |
| 5     | 150       | 5s       | 10          | 10            |

## Evidência bytecode (SHA-1: CE0AB69210E38DA89AABC6F1A0993C6526B30517)

**Classe:** `com.chenjdy.farmers_spell.spells.WhiteCaseBloomSpell`
**Registry:** `ModSpells.WHITE_CASE_BLOOM = registerSpell("white_case_bloom", WhiteCaseBloomSpell::new)`

**Métodos relevantes:**
- `onCast(Level level, int spellLevel, LivingEntity caster, SpellCastSource source, MagicData magicData)` — Loop 8 iterações criando ChaosSlashProjectile

**Descritores confirmados por `javap -p -s -c`:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` (valor: `farmers_spell:white_case_bloom`)
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`
- `onCast`: `(Lnet/minecraft/world/level/Level;ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;Lio/redspace/ironsspellbooks/api/magic/MagicData;)V`

## Interoperabilidade

- **Escola:** Gluttony (provider-owned, `ModSchools.GLUTTONY`)
- **CastType:** LONG
- **Sistema de mana/cooldown:** Iron's Spellbooks padrão
- **Projétil compartilhado:** `ChaosSlashProjectile` (mesmo usado por BadAppleSpell e ChaosSlashSpell)
- **Sem hooks mutadores** identificados; fail-closed

## Certificação

✅ **PERK-READY** — Contrato técnico estático nível 2 completo, universo 1.0.7.1 inventariado (8/8 spells), hash comprovado, evidência reproduzível.
