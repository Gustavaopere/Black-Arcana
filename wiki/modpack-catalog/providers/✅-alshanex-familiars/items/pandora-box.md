# Pandora Box

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:pandora_box`, ItemRegistry.<clinit> @470; estende AbstractMultiSelectionCurio. Superclasse `net/alshanex/familiarslib/item/AbstractMultiSelectionCurio`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md); identidade física instalada não verificada.

## Ativação, efeitos, parâmetros e limites

Construtor delega propriedades ao pai; seleção, limites, slots e troca herdados ainda não demonstrados. Não inferir bypass de slots, convocação automática ou custo. [Parâmetros comuns](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Não atribuir Mastery à mera tentativa ou alteração de estado.

## Aquisição

Receita quatro trinkets via tag, quatro logs e mithril_ingot.

- `data/alshanex_familiars/recipe/pandora_box.json` SHA-256 `9a6872dd6f664115c0277a0b247a5f0bced51c532692d8b2ce5ccb33489ccf67`.

## Localizadores e validação

- `net/alshanex/alshanex_familiars/item/PandoraBox.<init>(Lnet/minecraft/world/item/Item$Properties;)V` — class SHA-256 `7dad3ffc6b3a8dd0f5080159eaffde3d8eb3bea0fe89ee9c52c8c5f027b2423d`; code SHA-256 `405f81f0b51683db4ab14a729fb164a2c889439967d0bfe6248ebe8183a4873d`; offsets 2.

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Lacunas acima impedem promoção do contrato. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Componente de seleção — 5.1

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. `net/alshanex/familiarslib/item/AbstractMultiSelectionCurio.getSelectedFamiliars(ItemStack)Set` code SHA-256 `1c08ea93c683f25ad5e86bf4c8a5a9e7881fe76f8b1d867072482b89d326ec91`: lê SELECTED_FAMILIARS ou conjunto vazio. `setSelectedFamiliars(ItemStack,Set)V` code SHA-256 `d4be8735832630bd913d9b0f509d508086f7fa4f7b9ae6f8bab215d199968f49`: cria novo SelectedFamiliarsComponent e grava na stack. A wiki oficial descreve seleção de até dez familiares; não confundir limite de UI com validação servidor. Consumidores de CurioUtils/FamiliarManager, packet e retirada de equipamento precisam de evidência exata; sonda direcionada foi atualizada sem implementação de runtime.

## Consumidores de seleção, summon e retirada — replay 47708945519

`CurioUtils.updateSelectedFamiliarsInEquipped` (code SHA-256 `d9f566887b3abbb8915c78c9dd02e6e957a311578b55593c9c83bee06bd276d1`) atualiza stack equipada; `updateMultiSelectionCurio` (`48b44203a7240004fae6b6f53ac9641390f0b52c2e0c6ad5cac7efb7c92be27f`) tenta equipada e depois mãos; `handleMultiSelectionCurioUnequip` (`1c927a56f5c9c04a5d0dea52e4282da4eb9714f88683c671b0c8c2d865b26dc7`) consulta seleção e chama findAndClearAllMultiSelectionCurio. O chamador de packet e detalhes do clear permanecem pendentes.

`FamiliarManager.handleMultiSelectionSummoning(ServerPlayer)V`, code SHA-256 `732777f321ea22dd68d28429918bda88bad50bdea3839f92b503eb96d70e33f2`: seleção vazia retorna após mensagem; consulta roster do jogador e refresh; ignora UUID ausente; separa selecionados invocados e não invocados; dispensa todos os primeiros antes de tentar invocar os segundos. `hasSummonCapacity` (`9af3174b9760e0d6ac4251078ffefede5f8205108be1b5fe8b2aeacec87a90eb`) atualiza roster e exige count <10, inclusive em cada iteração. O 10 é limite de invocados, não prova de limite de seleção do componente. A ordem de spawn usa índice incremental.

`summonSpecificFamiliarAtPosition` (`c0476147a7413e42808689bdbcd24d1dcfb56bcd3f3ec2417f2664aabfc0a7af`): valida NBT, ausência de summon atual e capacidade; resolve EntityType pelo id, cria no ServerLevel, exige AbstractSpellCastingPet; load NBT, restaura UUID e vida via helper, posiciona com findSpawnPositionNearOwner, addFreshEntity (@197) cujo retorno é descartado, chama helper de atributos, marca invocado e sincroniza. Não assumir atomicidade. `desummonSpecificFamiliar` (`f8b5de22ac40a5148463a36e566728b0ebbab802d4190b0bf86919adb37e60e5`): localiza UUID no nível atual, valida dono e UUID, cancela cast ativo e reseta estado, limpa target, sitting e hasUsedSingleAttack, serializa NBT, atualiza roster, remove DISCARDED, remove atributos e marca não invocado. Se entidade não for familiar, limpa marca invocada; sincroniza ao fim. Sem custo de mana ou consumível explícito nesses métodos. Não duplicar spawn, não contabilizar dismiss como morte. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). Mantém parcial até fechar packet, seleção e posição de spawn.
