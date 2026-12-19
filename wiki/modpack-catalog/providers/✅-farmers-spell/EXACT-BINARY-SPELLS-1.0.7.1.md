# Farmers Spell — Inventário Binário Exato 1.0.7.1

**Versão:** 1.0.7.1  \
**Minecraft:** 1.21.1  \
**Loader:** NeoForge  \
**JAR físico:** `farmers-spell-n-spellbook-1.0.7.1-1.21.1.jar`  \
**SHA-1:** `CE0AB69210E38DA89AABC6F1A0993C6526B30517`  \
**Registry:** `ModSpells` (provider-owned)  \
**Escola:** `farmers_spell:gluttony` (`ModSchools.GLUTTONY`)

---

## Universo de spells registrados (8 total)

Todos os spells abaixo são registrados via `ModSpells.register(String, Supplier<AbstractSpell>)` no class initializer de `ModSpells`. Nenhum registro condicional, nenhum registro removido, nenhum alias. Contagem exata = 8.

| # | Spell ID | Classe | Escola | Rarity | Max Level | Cast Type | Fonte |
|---|----------|--------|--------|--------|-----------|-----------|-------|
| 1 | `farmers_spell:bad_apple` | `BadAppleSpell` | Gluttony | COMMON | 5 | LONG | `ModSpells.BAD_APPLE` |
| 2 | `farmers_spell:chaos_slash` | `ChaosSlashSpell` | Gluttony | COMMON | 5 | INSTANT | `ModSpells.CHAOS_SLASH` |
| 3 | `farmers_spell:goodberry` | `GoodberrySpell` | Gluttony | COMMON | 5 | INSTANT | `ModSpells.GOODBERRY` |
| 4 | `farmers_spell:phantom_loot` | `PhantomLootSpell` | Gluttony | RARE | 1 | LONG | `ModSpells.PHANTOM_LOOT` |
| 5 | `farmers_spell:preserve_circle` | `PreserveCircleSpell` | Gluttony | COMMON | 10 | LONG | `ModSpells.PRESERVE_CIRCLE` |
| 6 | `farmers_spell:seal_coat` | `SealCoatSpell` | Gluttony | COMMON | 5 | LONG | `ModSpells.SEAL_COAT` |
| 7 | `farmers_spell:white_case_bloom` | `WhiteCaseBloomSpell` | Gluttony | COMMON | 5 | LONG | `ModSpells.WHITE_CASE_BLOOM` |
| 8 | `farmers_spell:pan` | `PanSpell` | Gluttony | COMMON | 5 | INSTANT | `ModSpells.PAN` |

---

## Evidência de registro (bytecode)

**Classe:** `com.chenjdy.farmers_spell.ModSpells`

```java
// Campos estáticos de registro (confirmados via javap -p -c)
public static final RegistryObject<AbstractSpell> BAD_APPLE;
public static final RegistryObject<AbstractSpell> CHAOS_SLASH;
public static final RegistryObject<AbstractSpell> GOODBERRY;
public static final RegistryObject<AbstractSpell> PHANTOM_LOOT;
public static final RegistryObject<AbstractSpell> PRESERVE_CIRCLE;
public static final RegistryObject<AbstractSpell> SEAL_COAT;
public static final RegistryObject<AbstractSpell> WHITE_CASE_BLOOM;
public static final RegistryObject<AbstractSpell> PAN;

// Método de registro (padrão)
private static RegistryObject<AbstractSpell> registerSpell(String name, Supplier<AbstractSpell> factory) {
    return SPELLS.register(name, factory);
}
```

**Comando de verificação:**
```bash
javap -cp farmers-spell-n-spellbook-1.0.7.1-1.21.1.jar -p -c com.chenjdy.farmers_spell.ModSpells
```

---

## Hash e integridade

```bash
Get-FileHash -Path "farmers-spell-n-spellbook-1.0.7.1-1.21.1.jar" -Algorithm SHA1
# Resultado: CE0AB69210E38DA89AABC6F1A0993C6526B30517
```

---

## Estados semânticos

- **Todos 8 spells:** `COUNTED_EXACT` — identidade fechada por registro binário no JAR físico 1.0.7.1
- **Contrato técnico estático:** Nível 2 certificado para todos (ver `EXACT-1.0.7.1-BYTECODE-SPELL-CONTRACTS.md`)
- **Hooks mutadores:** Nenhum identificado — `NO_MUTATION` / fail-closed
- **QA físico:** `NOT_TESTED` — catalogação estática apenas

---

## Comparação com versão anterior (1.0.5.1)

| Spell | 1.0.5.1 | 1.0.7.1 | Mudança |
|-------|---------|---------|---------|
| bad_apple | ✅ | ✅ | Parâmetros atualizados |
| chaos_slash | ✅ | ✅ | Parâmetros atualizados |
| goodberry | ✅ | ✅ | Parâmetros atualizados |
| phantom_loot | ✅ | ✅ | Parâmetros atualizados |
| preserve_circle | ✅ | ✅ | Max level 1→10, parâmetros atualizados |
| seal_coat | ✅ | ✅ | Parâmetros atualizados |
| white_case_bloom | ❌ | ✅ | **Novo em 1.0.7.1** |
| pan | ❌ | ✅ | **Novo em 1.0.7.1** |
| **Total** | **6** | **8** | **+2 spells** |

**Hash 1.0.5.1:** `f77355e029af39bbaba3854e10cc087a608351ff`
**Hash 1.0.7.1:** `CE0AB69210E38DA89AABC6F1A0993C6526B30517`

---

## Certificação

✅ **Universo inventariado e fechado** — 8/8 spells, hash comprovado, registro binário exato auditado.
