# Soul Ward — ficha técnica para perks | Ars Hex 5.0.6

**Tipo de evidência:** `SHA_EXACT_BINARY_BEHAVIOR` — identidade de registry, dois atributos, fórmulas, operações e modifier IDs comprovados no classfile do JAR físico 5.0.6; **⚠️ execução/configuração/recipe/Survival condicionados**.

## Identidade e propósito
- **ID source/registry no JAR físico 5.0.6:** `ars_hex:thread_soul_ward`; classe `com.alexthw.ars_hex.malum.perks.SoulWardPerk`.
- **Mod ID:** `ars_hex`; JAR instalado `ars_hex-1.21.1-5.0.6.jar`; SHA-256 físico `C64F79A5909DC9B5BAFF54407F1153717F416871583FC845DD3F8F74959FB2B4`; SHA-1 `C29A6E3C883BD2F74C08BA06BF92BC88B0407B78`; 374.913 bytes.
- **Classfile auditado:** `com.alexthw.ars_hex.malum.perks.SoulWardPerk`; major version 65 (Java 21); flags `ACC_PUBLIC, ACC_SUPER`.
- **Descrição técnica (paráfrase):** thread de Ars que aumenta capacidade e integridade do Soul Ward mantido por Malum.
- **Ativação:** `ArsNouveauRegistry.registerCompatPerks()` registra esta perk apenas se `ModList.isLoaded("malum")` (bytecode: invokestatic `ModList.isLoaded` + ifeq guard). **Não é spell/cast** nem acrescenta raiz ao catálogo de magias.

## Contrato exato observado no bytecode 5.0.6

| Eixo | Observação | Evidência bytecode |
|---|---|---|
| Capacidade | `SOUL_WARD_CAPACITY` com `2 * slotValue`, `ADD_VALUE` | `iconst_2` → `iload slotValue` → `imul` → `i2d` → `getstatic ADD_VALUE` |
| Integridade | `SOUL_WARD_INTEGRITY` com `0.5 * slotValue`, `ADD_MULTIPLIED_BASE` | `iload slotValue` → `i2d` → `ldc2_w 0.5` → `dmul` → `getstatic ADD_MULTIPLIED_BASE` |
| Identificador de modifier | `INSTANCE.getRegistryName()` em ambos; o registry name da perk (`thread_soul_ward`) | `aload_0` → `getfield INSTANCE` → `invokevirtual getRegistryName` |
| Grupo de slot | o `EquipmentSlotGroup` recebido é passado aos dois modificadores | `aload equipmentSlotGroup` → passado a ambos `withModifierAdded` |
| Contexto | recebe `ItemAttributeModifiers`, `ItemStack`, `slotValue`, `equipmentSlotGroup` e devolve coleção enriquecida | Method descriptor idêntico a MagicProficencyPerk |

### Bytecode de `applyAttributeModifiers` (resumo)
```java
// Primeiro modifier: SOUL_WARD_CAPACITY
double capacityValue = 2.0 * slotValue;
AttributeModifier capacityMod = new AttributeModifier(
    INSTANCE.getRegistryName(),
    capacityValue,
    AttributeModifier.Operation.ADD_VALUE
);
modifiers = modifiers.withModifierAdded(MalumAttributes.SOUL_WARD_CAPACITY, capacityMod, equipmentSlotGroup);

// Segundo modifier: SOUL_WARD_INTEGRITY
double integrityValue = 0.5 * slotValue;
AttributeModifier integrityMod = new AttributeModifier(
    INSTANCE.getRegistryName(),
    integrityValue,
    AttributeModifier.Operation.ADD_MULTIPLIED_BASE
);
return modifiers.withModifierAdded(MalumAttributes.SOUL_WARD_INTEGRITY, integrityMod, equipmentSlotGroup);
```
- Bytecode: primeiro `iconst_2` + `iload slotValue` + `imul` + `i2d` → `new AttributeModifier(..., ADD_VALUE)` → `withModifierAdded(SOUL_WARD_CAPACITY, ...)`; segundo `iload slotValue` + `i2d` + `ldc2_w 0.5` + `dmul` → `new AttributeModifier(..., ADD_MULTIPLIED_BASE)` → `withModifierAdded(SOUL_WARD_INTEGRITY, ...)` → `areturn`.

**Equações de input da perk**, não valores finais de personagem:
- `capacity_delta = 2 × slotValue` (`ADD_VALUE`)
- `integrity_base_multiplier = 0.5 × slotValue` (`ADD_MULTIPLIED_BASE`)

O resultado agregado depende dos atributos-base e regras de combinação Malum/Minecraft, que não foram medidos nesta ficha.

**Campos não aplicáveis à perk de atributo:** seleção ativa de alvo, raycast, range, AOE, hitbox, velocidade de projétil, tipo de dano, ticks de cast, duração de projétil e cooldown de magia. A classe não declara esses mecanismos; não assumir valores zero aplicáveis a outros providers.

## Engenharia de integração
- **Owner:** Ars Thread/Perk para o equipamento; Malum para os atributos e Soul Ward; RPG Skill Tree apenas progressão/gates por contrato real; Black Arcana apenas seu runtime mágico.
- **Perk de amplificação futura:** só aplicar um modificador RPG novo após verificar se `slotValue` já está sendo aumentado por Ars; caso contrário, risco de amplificação dupla. Não sobrescrever `SOUL_WARD_CAPACITY`/`SOUL_WARD_INTEGRITY` nem fabricar hook.
- **Causalidade:** um evento de equipamento não é evento de cast nem geração de Mastery. Reequipamento/reload precisam garantir ausência de somas residuais.
- **QA bloqueado:** stacking multisslot, IDs de modifiers em dois atributos, reload, troca de equipamento, exclusão de Malum, resultado em `AttributeInstance` de `ServerPlayer` real, persistência e modpack completo. Sem API de modificação in-place certificada: **⛔ adapter**.

## Proveniência
- Classfile: `com.alexthw.ars_hex.malum.perks.SoulWardPerk` (extraído de `ars_hex-1.21.1-5.0.6.jar`)
- `javap -cp scratch/ars-hex-506 -p -c com.alexthw.ars_hex.malum.perks.SoulWardPerk`
- [Registry de perks condicionado a Malum — `ArsNouveauRegistry.java#L38-L48`](https://github.com/Alexthw46/Ars-Unity/blob/b25528adf8c0135585cd6d654582efa147e0a227/src/main/java/com/alexthw/ars_hex/ArsNouveauRegistry.java#L38-L48) — histórico source 5.0.4b
- [ID, dois atributos, fórmulas e operações — `SoulWardPerk.java#L14-L36`](https://github.com/Alexthw46/Ars-Unity/blob/b25528adf8c0135585cd6d654582efa147e0a227/src/main/java/com/alexthw/ars_hex/malum/perks/SoulWardPerk.java#L14-L36) — histórico source 5.0.4b
- [Índice local](../PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md)

**Clean-room:** apenas mapeamento factual de contratos observáveis no bytecode 5.0.6; nenhum código ou asset do provider foi reutilizado.