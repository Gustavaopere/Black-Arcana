# Magic Proficiency — ficha técnica para perks | Ars Hex 5.0.6

**Tipo de evidência:** `SHA_EXACT_BINARY_BEHAVIOR` — identidade de registry, atributo, fórmula, operação e modifier ID comprovados no classfile do JAR físico 5.0.6; **⚠️ execução/configuração/recipe/Survival condicionados**.

## Identidade e propósito
- **ID source/registry no JAR físico 5.0.6:** `ars_hex:thread_magic_proficiency`; classe compilável `MagicProficencyPerk` (**grafia efetiva do bytecode**, sem corrigir artificialmente).
- **Mod ID:** `ars_hex`; JAR instalado `ars_hex-1.21.1-5.0.6.jar`; SHA-256 físico `C64F79A5909DC9B5BAFF54407F1153717F416871583FC845DD3F8F74959FB2B4`; SHA-1 `C29A6E3C883BD2F74C08BA06BF92BC88B0407B78`; 374.913 bytes.
- **Classfile auditado:** `com.alexthw.ars_hex.malum.perks.MagicProficencyPerk`; major version 65 (Java 21); flags `ACC_PUBLIC, ACC_SUPER`.
- **Descrição técnica (paráfrase):** thread que aumenta o atributo de proficiência mágica do Lodestone; quais tipos de ataque são afetados e em que magnitude final depende do provider.
- **Ativação:** `ArsNouveauRegistry.registerCompatPerks()` o registra somente se `ModList.isLoaded("malum")` (bytecode: invokestatic `ModList.isLoaded` + ifeq guard). Apesar de o atributo projetado pertencer a Lodestone, isto **não** comprova execução sem Lodestone.

## Contrato exato observado no bytecode 5.0.6

| Eixo | Observação | Evidência bytecode |
|---|---|---|
| Atributo | `LodestoneAttributes.MAGIC_PROFICIENCY` | `getstatic LodestoneAttributes.MAGIC_PROFICIENCY` |
| Quantidade | `0.1 * slotValue` | `iload slotValue` → `i2d` → `ldc2_w 0.1` → `dmul` |
| Operação | `AttributeModifier.Operation.ADD_MULTIPLIED_BASE` | `getstatic AttributeModifier$Operation.ADD_MULTIPLIED_BASE` |
| Modifier ID | `INSTANCE.getRegistryName()`, derivado do ID da perk (`thread_magic_proficiency`) | `aload_0` → `getfield INSTANCE` → `invokevirtual getRegistryName` |
| Equipamento | `equipmentSlotGroup` recebido é retransmitido a `withModifierAdded` | `aload equipmentSlotGroup` → passado ao método |
| Técnica | override `applyAttributeModifiers(ItemAttributeModifiers, ItemStack, int, EquipmentSlotGroup)` | Method descriptor: `(Lnet/neoforged/neoforge/common/ItemAttributeModifiers;Lnet/minecraft/world/item/ItemStack;ILnet/minecraft/world/entity/EquipmentSlotGroup;)Lnet/neoforged/neoforge/common/ItemAttributeModifiers;` |

### Bytecode de `applyAttributeModifiers` (resumo)
```java
// slotValue = parameter 3 (int)
double value = slotValue * 0.1;
AttributeModifier modifier = new AttributeModifier(
    INSTANCE.getRegistryName(),
    value,
    AttributeModifier.Operation.ADD_MULTIPLIED_BASE
);
return modifiers.withModifierAdded(LodestoneAttributes.MAGIC_PROFICIENCY, modifier, equipmentSlotGroup);
```
- Bytecode: `iload 3` (slotValue) → `i2d` → `ldc2_w 0.1` → `dmul` → `new AttributeModifier` (registryName, value, ADD_MULTIPLIED_BASE) → `invokevirtual withModifierAdded` → `areturn`.

**Equação de entrada:** `proficiency_base_multiplier = 0.1 × slotValue`. Não interpretar `0.1` como aumento final fixo de 10% sobre todos os danos mágicos: seria necessário observar os consumidores de `MAGIC_PROFICIENCY` e as outras fontes de modifiers.

## Engenharia de integração
- A perk não declara um evento de dano; portanto nenhum `SpellDamageEvent` ou alteração de `DamageType` é garantido aqui.
- Evitar somar proficiência em um segundo pipeline Black Arcana ou atribuir Mastery com base em `applyAttributeModifiers`: é preparação de atributo, não cast bem-sucedido.
- RPG Skill Tree pode usar atribuição/gate *somente* se um boundary real vincular o estado do thread ao jogador sem duplicar a autoridade Ars.
- **⚠️** Validar combinação multisslot, remoção/reload do equipment modifier, lookup exato do atributo em Lodestone 1.8.2, `AttributeInstance` no servidor e configuração efetiva; **⛔** perk adapter/Mastery não homologados.

## Proveniência
- Classfile: `com.alexthw.ars_hex.malum.perks.MagicProficencyPerk` (extraído de `ars_hex-1.21.1-5.0.6.jar`)
- `javap -cp scratch/ars-hex-506 -p -c com.alexthw.ars_hex.malum.perks.MagicProficencyPerk`
- [Registro condicionado — `ArsNouveauRegistry.java#L43-L48`](https://github.com/Alexthw46/Ars-Unity/blob/b25528adf8c0135585cd6d654582efa147e0a227/src/main/java/com/alexthw/ars_hex/ArsNouveauRegistry.java#L43-L48) — histórico source 5.0.4b
- [ID e modificador real — `MagicProficencyPerk.java#L14-L34`](https://github.com/Alexthw46/Ars-Unity/blob/b25528adf8c0135585cd6d654582efa147e0a227/src/main/java/com/alexthw/ars_hex/malum/perks/MagicProficencyPerk.java#L14-L34) — histórico source 5.0.4b
- [Índice local](../PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md)

**Clean-room:** somente fatos de registry, atributo e operação observáveis no bytecode 5.0.6; nenhum código ou asset do provider foi reutilizado.