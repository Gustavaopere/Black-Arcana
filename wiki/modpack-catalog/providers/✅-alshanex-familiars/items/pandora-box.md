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
