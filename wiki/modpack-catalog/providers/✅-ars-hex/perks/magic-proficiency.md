# Magic Proficiency — Ars Hex Unity 5.0.4b

✅ **Thread `ars_hex:thread_magic_proficiency`** · `ars_hex` · `ars_hex-1.21.1-5.0.4b.jar` · SHA-1 `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4` · Minecraft 1.21.1, NeoForge 21.1.250, Java 21.

Descrição técnica própria. [Manifesto de classes e dados](../EXACT-5.0.4b-N2-EVIDENCE.json) · [Reprodução e dependências](../README.md) · [Registros](../REGISTRIES.md). Classe de referência `com/alexthw/ars_hex/malum/perks/MagicProficencyPerk.class`, SHA-256 `8a4fe229bf5632020526860f7f36d73e3de6e02e5e6aae849a688419563ae64b`. Offsets decimais de `javap -p -c` antes das transformações do modpack.

## Ativação e estado

`ArsNouveauRegistry.registerCompatPerks` @0–8 exige `malum` e @18–21 registra o singleton no `PerkRegistry`. A [receita](../ACQUISITION.md) `data/ars_hex/recipe/thread_magic_proficiency.json` no Enchanting Apparatus usa uma Blank Thread, pedestais próprios, 0 Source e `keepNbtOfReagent=false`. A receita depende de Malum e da seleção efetiva de datapacks.

`AlterationTile` verifica compatibilidade do slot e armazena as perks na armadura. `IPerkHolder.getPerkInstances` @10–101 combina pelos índices comuns a lista do tier e as perks gravadas. `AnimatedMagicArmor.getDefaultAttributeModifiers` @7–74 chama `MagicProficencyPerk.applyAttributeModifiers(ItemAttributeModifiers, ItemStack, int, EquipmentSlotGroup)` com `s=PerkSlot.value` e o grupo da peça. O valor depende da grade, não de XP ou de quantas vezes o alvo foi atingido.

O retorno é uma lista de modificadores para o portador. O identificador vem de `INSTANCE.getRegistryName()`. Não há sufixo por slot nesta classe. Duplicatas do mesmo par atributo/ID podem substituir uma contribuição anterior. A pilha guarda a seleção em `ARMOR_PERKS`. Reavaliar ao trocar, retirar ou carregar a peça. O efeito da thread não exige mana, cast, alvo espacial, período próprio, AOE ou projétil.


## Efeito sobre dano

`MagicProficencyPerk` conserva a grafia compilada. @1–28 grava `LodestoneAttributes.MAGIC_PROFICIENCY` com `ADD_MULTIPLIED_BASE` de `0,1 × s`. Slots 1, 2 e 3 dão parcelas 0,1, 0,2 e 0,3. `LodestoneAttributes.<clinit>` @51–74 registra `lodestone:magic_proficiency` com base 1, mínimo 0 e máximo 2048 e habilita sincronização.

`LodestoneAttributeEventHandler.processAttributes(LivingDamageEvent$Pre)` @1–133 parte do dano **original** positivo. O teste `LodestoneDamageTypeTags.IS_MAGIC` usa [`#c:is_magic`](../systems/damage-tags.md). Se a vítima possui o atributo de resistência mágica, divide o dano por `max(resistência, 0,01)`. Para fonte mágica com `DamageSource.getEntity()` vivo no sentido de `LivingEntity`, multiplica pelo valor de proficiência desse causador quando o atributo existe e grava `setNewDamage`. Não confundir entidade causadora com a entidade direta de uma fonte indireta. O dano efetivo ainda depende dos demais listeners.

Exemplo isolado com base 1, slot 2 e resistência 1,5, sem outros ajustes. O pedido inicial 15 produz 12 nesse handler. `triggerMagicDamage` segue outro caminho e usa `MAGIC_DAMAGE`. A thread altera proficiência, sem criar o dano adicional.

**Interoperabilidade e teste pendente.** Observar atributo e `LivingDamageEvent$Pre` separadamente. Comparar Voodoo, dano físico e fonte sem causador, múltiplas peças com o mesmo ID e ordem relativa a Soul Ward. Não multiplicar de novo no processamento de Mastery.

[Fluxo compilado das três threads](../EXACT-BINARY-PERK-SCYTHE-DATAFLOW-5.0.4b.md) · [Matriz causal](../PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md).

**Escopo** — `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Black Arcana preserva um único processamento no servidor. RPG Skill Tree e Enshrouded não devem atribuir progressão, custo ou perigo a um callback sem confirmar sua origem e resultado. Manter a integração desativada se faltar o contrato.
