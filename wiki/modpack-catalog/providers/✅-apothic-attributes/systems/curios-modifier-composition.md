# curios-modifier-composition — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Integração nativa opcional CuriosCompat/CurioEquipmentSlot; não é bridge de Black Arcana. [Proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

ApothicAttributes inicializa se ModList.isLoaded(curios); classe rejeita carga sem Curios. CurioAttributeModifierEvent HIGH: busca slot por identifier em cache/registry, só continua se CurioEquipmentSlot correspondente.

## 3. Efeitos primários e secundários

Se grupo de mesmo ResourceLocation existe, converte modifiers originais; publica StackAttributeModifiersEvent. Se hasChanges, limpa originais apenas se grupo encontrado, e adiciona entradas cujo grupo contém slot. Se não mapeado, não há adaptação; múltiplos mods com mesmo curio type são ambíguos conforme comentário. ModifierSourceType prioridade 20, extrai atribuição de tooltip via Curios API; não é settlement separado.

## 4. Parâmetros e fórmulas

getSlotForCurio synchronized computeIfAbsent; retorna primeiro slot CurioEquipmentSlot com curioType igual ou null. CurioEquipmentSlot.getStacks usa inventário/tipo ou lista vazia; iterator usa IntStream.rangeClosed(0,handler.getSlots()), inclui limite superior (risco de índice, não afirmar exceção sem host).

## 5. Grafo técnico, targeting e consumidores

CurioAttributeModifierEvent → CuriosCompat.stackAttrModifierCompat → StackAttributeModifiersEvent → e.addModifier; alvo slot/equipamento do living da SlotContext. Registries externos devem fornecer slot e grupo; provider não registra todos os tipos Curios.

## 6. Autoria, estado e persistência

Cache estático de correspondência, componentes item e inventário pertencem ao host; configuração efetiva e coexistência externa não verificadas.

## 7. Interoperabilidade e custos

Sem mana/cooldown; optional boundary somente, não criar adaptador nem presumir que Curios instalado implica grupos registrados. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Não implementar mixin, duplicar efeito, alterar settlement ou presumir configuração física. A integração futura exige homologação separada.

## 8. Validação e pendências

Inspeção de fonte fixada em 686361b2c7b0e76bf4158890bb8a2e42ef805622: [CuriosCompat.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/compat/CuriosCompat.java); [CurioEquipmentSlot.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/compat/CurioEquipmentSlot.java); [ApothicAttributes.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ApothicAttributes.java); [StackAttributeModifiersEvent.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/modifiers/StackAttributeModifiersEvent.java). Reproduzir com `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/compat/CuriosCompat.java` no repositório oficial. Sem confirmação de JAR local, config/datapack efetivo, execução física ou hook externo. Contrato limitado à árvore de fonte e às condições descritas.
