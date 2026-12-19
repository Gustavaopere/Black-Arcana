# Ubiquitous

**Status do registro:** ✅ `COUNTED_EXACT` para ID estático no JAR físico — [evidência](../EXACT-BINARY-SPELLS-1.0.7.1.md). Contrato técnico estático de nível 2 certificado em [bytecode SHA-exato](../EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md); QA física de execução/Survival permanece `NOT_TESTED`.

- ID: `farmers_spell:phantom_loot`
- escola: Gluttony (`farmers_spell:gluttony`)
- rarity: RARE
- níveis: 1 (max level 1)
- cast: LONG
- cast time base: 5 ticks = 0.25 s
- mana base: 200
- mana por nível: 0
- cooldown: 10 s
- spell power base: 0
- spell power por nível: 0

## Gate

- Alvo deve ser LivingEntity
- HP do alvo < config `phantom_loot.max_hp_threshold` (padrão 40.0)
- Tamanho do alvo < 3x3x3 blocos (AABB)
- Alvo não pode já ter sido "lootado" (flag NBT `farmers_spell.phantom_looted`)

## Descrição provider

`Extracts loot from a target, making it hostile.`

## Efeito

Ao finalizar o cast (5 ticks), executa dois efeitos no alvo:

1. **GrantLoot:** Executa a loot table do alvo (`target.getLootTable()`) na posição do alvo, dropando itens para o jogador
2. **Agitate:** Se o alvo for Mob, define target do AI para o jogador (torna hostil)

Define flag NBT `farmers_spell.phantom_looted = true` no alvo para impedir uso repetido.

## Sons

- **Cast start:** `minecraft:entity.illusioner.prepare_mirror`
- **Cast finish:** (nenhum)

## Parâmetros de nível (tabela)

| Nível | Mana Cost | Cooldown | Spell Power | HP Threshold |
|-------|-----------|----------|-------------|--------------|
| 1     | 200       | 10s      | 0           | < 40.0       |

*Max level = 1, não escala.*

## Evidência bytecode (SHA-1: CE0AB69210E38DA89AABC6F1A0993C6526B30517)

**Classe:** `com.chenjdy.farmers_spell.spells.PhantomLootSpell`
**Registry:** `ModSpells.PHANTOM_LOOT = registerSpell("phantom_loot", PhantomLootSpell::new)`

**Métodos relevantes:**
- `checkPreCastConditions(int level, LivingEntity caster, SpellCastSource source, LivingEntity target, MagicData magicData)` — Valida HP, tamanho, flag NBT
- `grantLoot(Level level, LivingEntity target, LivingEntity caster)` — Executa loot table
- `agitate(LivingEntity target, LivingEntity caster)` — Torna mob hostil
- `isTargetAlreadyLooted(LivingEntity target)` — Verifica flag NBT

**Descritores confirmados por `javap -p -s -c`:**
- `spellId`: `Lnet/minecraft/resources/ResourceLocation;` (valor: `farmers_spell:phantom_loot`)
- `defaultConfig`: `Lio/redspace/ironsspellbooks/api/config/DefaultConfig;`
- `checkPreCastConditions`: `(ILnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/spells/SpellCastSource;Lnet/minecraft/world/entity/LivingEntity;Lio/redspace/ironsspellbooks/api/magic/MagicData;)Z`
- `grantLoot`: `(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/LivingEntity;)V`
- `agitate`: `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/LivingEntity;)V`
- `isTargetAlreadyLooted`: `(Lnet/minecraft/world/entity/LivingEntity;)Z`

## Interoperabilidade

- **Escola:** Gluttony (provider-owned, `ModSchools.GLUTTONY`)
- **CastType:** LONG
- **Sistema de mana/cooldown:** Iron's Spellbooks padrão
- **Configuração:** `ModConfigs.PHANTOM_LOOT_MAX_HP_THRESHOLD` (default 40.0)
- **Sem hooks mutadores** identificados; fail-closed

## Certificação

✅ **PERK-READY** — Contrato técnico estático nível 2 completo, universo 1.0.7.1 inventariado (8/8 spells), hash comprovado, evidência reproduzível.
