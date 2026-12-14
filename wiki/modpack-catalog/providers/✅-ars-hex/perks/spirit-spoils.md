# Spirit Spoils — ficha técnica para perks | Ars Hex 5.0.6

**Tipo de evidência:** `SHA_EXACT_BINARY_BEHAVIOR` — identidade de registry, atributo, fórmula, operação e modifier ID comprovados no classfile do JAR físico 5.0.6; **⚠️ execução/configuração/recipe/Survival condicionados**.

## Identidade e propósito
- **ID source/registry no JAR físico 5.0.6:** `ars_hex:thread_soul_spoils` (não `spirit_spoils`); classe `SpiritSpoilsPerk`.
- **Mod ID:** `ars_hex`; JAR instalado `ars_hex-1.21.1-5.0.6.jar`; SHA-256 físico `C64F79A5909DC9B5BAFF54407F1153717F416871583FC845DD3F8F74959FB2B4`; SHA-1 `C29A6E3C883BD2F74C08BA06BF92BC88B0407B78`; 374.913 bytes.
- **Classfile auditado:** `com.alexthw.ars_hex.malum.perks.SpiritSpoilsPerk`; major version 65 (Java 21); flags `ACC_PUBLIC, ACC_SUPER`.
- **Descrição técnica (paráfrase):** thread que eleva o atributo de Malum associado aos espíritos obtidos em eliminações elegíveis; **não** é fonte autônoma de espíritos.
- **Registro de perk em `ArsNouveauRegistry.registerCompatPerks`** exige `malum` (bytecode: invokestatic `ModList.isLoaded` + ifeq guard); não cria spell, cast, evento de kill nem Mastery separada.

## Contrato exato observado no bytecode 5.0.6

| Eixo | Observação | Evidência bytecode |
|---|---|---|
| Atributo | `MalumAttributes.SPIRIT_SPOILS` | `getstatic MalumAttributes.SPIRIT_SPOILS` |
| Quantidade | `slotValue` (linear, sem multiplicador local adicional) | `iload slotValue` → `i2d` (sem multiplicação) |
| Operação | `AttributeModifier.Operation.ADD_VALUE` | `getstatic AttributeModifier$Operation.ADD_VALUE` |
| Modifier ID | `INSTANCE.getRegistryName()` (`thread_soul_spoils`) | `aload_0` → `getfield INSTANCE` → `invokevirtual getRegistryName` |
| Equipamento | passa `EquipmentSlotGroup` do caller ao modificador | `aload equipmentSlotGroup` → passado a `withModifierAdded` |
| Técnica | `applyAttributeModifiers(ItemAttributeModifiers, ItemStack, int, EquipmentSlotGroup)` | Method descriptor idêntico às outras perks |

### Bytecode de `applyAttributeModifiers` (resumo)
```java
// slotValue = parameter 3 (int)
double value = slotValue; // i2d, sem multiplicação
AttributeModifier modifier = new AttributeModifier(
    INSTANCE.getRegistryName(),
    value,
    AttributeModifier.Operation.ADD_VALUE
);
return modifiers.withModifierAdded(MalumAttributes.SPIRIT_SPOILS, modifier, equipmentSlotGroup);
```
- Bytecode: `iload 3` (slotValue) → `i2d` → `new AttributeModifier` (registryName, value, ADD_VALUE) → `invokevirtual withModifierAdded` → `areturn`.

**Equação de entrada:** `spirit_spoils_attribute_delta = slotValue`. A correspondência entre o atributo e o número efetivo de espíritos, elegibilidade de morte, RNG/caps e eventos de recompensa é **desconhecida nesta classe**; requer código/QA de Malum.

## Engenharia de integração
- Não criar segundo payout de espírito no `LivingDeathEvent`, nem interpretar uma alteração de atributo como kill ou spell. O host Malum conserva o mecanismo de liquidação e suas condições.
- Para perk de loot/recompensa do RPG Skill Tree, verificar um contrato observável *após* resolução de Malum e deduplicação por morte; sem boundary comprovado, **fail-closed**.
- **⚠️** Sem prova de stack no equipamento, atributo efetivo no jogador, persistência, loot real de Malum nem paridade binária dos métodos; **⛔** adapter/hook de reward não homologado.

## Proveniência
- Classfile: `com.alexthw.ars_hex.malum.perks.SpiritSpoilsPerk` (extraído de `ars_hex-1.21.1-5.0.6.jar`)
- `javap -cp scratch/ars-hex-506 -p -c com.alexthw.ars_hex.malum.perks.SpiritSpoilsPerk`
- [Registro condicionado — `ArsNouveauRegistry.java#L43-L48`](https://github.com/Alexthw46/Ars-Unity/blob/b25528adf8c0135585cd6d654582efa147e0a227/src/main/java/com/alexthw/ars_hex/ArsNouveauRegistry.java#L43-L48) — histórico source 5.0.4b
- [ID, atributo e operação — `SpiritSpoilsPerk.java#L14-L34`](https://github.com/Alexthw46/Ars-Unity/blob/b25528adf8c0135585cd6d654582efa147e0a227/src/main/java/com/alexthw/ars_hex/malum/perks/SpiritSpoilsPerk.java#L14-L34) — histórico source 5.0.4b
- [Índice local](../PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md)

**Clean-room:** sem replicação de código ou lógica de payout proprietária; apenas fatos observáveis no bytecode 5.0.6.