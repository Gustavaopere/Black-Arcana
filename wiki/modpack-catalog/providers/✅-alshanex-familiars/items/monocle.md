# Monocle

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:monocle`, ItemRegistry.<clinit> @1142; stack 1; UNCOMMON; factory lambda$static$42. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md); identidade física instalada não verificada.

## Ativação, efeitos, parâmetros e limites

getUseDuration=1200 ticks; animação SPYGLASS; use toca SPYGLASS_USE com volume/pitch 1 e ItemUtils.startUsingInstantly; finishUsingItem chama stopUsing, que toca SPYGLASS_STOP_USING com volume/pitch 1. Sem débito/cast demonstrado no callback. Falta consumidor MonocleOverlay (alvo, alcance, estatísticas). [Parâmetros comuns](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Não atribuir Mastery à mera tentativa ou alteração de estado.

## Aquisição

Receita spyglass + quatro arcane essence.

- `data/alshanex_familiars/recipe/monocle.json` SHA-256 `a0b6db86a370eefe5cfe7e73e63339f2e0f4c2b4938843597cbc4fc1b39fd47e`.

## Localizadores e validação

- `net/alshanex/alshanex_familiars/item/MonocleItem.<init>(Lnet/minecraft/world/item/Item$Properties;)V` — class SHA-256 `7b35330d26ed64407073a6d92ecefe84dbb53d8485dc019acaf7b4a024f97da5`; code SHA-256 `405f81f0b51683db4ab14a729fb164a2c889439967d0bfe6248ebe8183a4873d`; offsets 2.
- `net/alshanex/alshanex_familiars/item/MonocleItem.getUseDuration(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/entity/LivingEntity;)I` — class SHA-256 `7b35330d26ed64407073a6d92ecefe84dbb53d8485dc019acaf7b4a024f97da5`; code SHA-256 `57c5e4754b7f18f37a8054724558434a7b35b93049e108a611bfdda6d4567947`; offsets 0.
- `net/alshanex/alshanex_familiars/item/MonocleItem.getUseAnimation(Lnet/minecraft/world/item/ItemStack;)Lnet/minecraft/world/item/UseAnim;` — class SHA-256 `7b35330d26ed64407073a6d92ecefe84dbb53d8485dc019acaf7b4a024f97da5`; code SHA-256 `175d7611e15ddf94bc7b3a3d9cab3d8862f9215ade20028a78378158b9b8d0a7`; offsets 0.
- `net/alshanex/alshanex_familiars/item/MonocleItem.use(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder;` — class SHA-256 `7b35330d26ed64407073a6d92ecefe84dbb53d8485dc019acaf7b4a024f97da5`; code SHA-256 `a035ef3c9f6bfb7db62232519d845349e1d8013414b7011b4bc93650c747bdfa`; offsets 1, 4, 5, 6, 12.
- `net/alshanex/alshanex_familiars/item/MonocleItem.finishUsingItem(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;)Lnet/minecraft/world/item/ItemStack;` — class SHA-256 `7b35330d26ed64407073a6d92ecefe84dbb53d8485dc019acaf7b4a024f97da5`; code SHA-256 `4e9d17c7048cd5666cae19dfc34385ddd72100cd840f053e6dc0a0b05580fa99`; offsets 2.
- `net/alshanex/alshanex_familiars/item/MonocleItem.stopUsing(Lnet/minecraft/world/entity/LivingEntity;)V` — class SHA-256 `7b35330d26ed64407073a6d92ecefe84dbb53d8485dc019acaf7b4a024f97da5`; code SHA-256 `84a60fd372ea94cb76f9912463d34ad2464dc8df004841d35875b83d13274514`; offsets 1, 4, 5, 6.

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Lacunas anteriores complementadas abaixo. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Fechamento estático — replay 47685863463

`net/alshanex/alshanex_familiars/screen/MonocleOverlay.render(Lnet/minecraft/client/gui/GuiGraphics;Lnet/minecraft/client/DeltaTracker;)V` — class SHA-256 `8ddbdb46fc3e64158ead4d087d2d84d2a44601eba6a2770d236a235a3fd1d9d2`; code SHA-256 `3e07a9f5ba88834ced46f49e544e975f75abafdfb60c5e009bb2f1f867498922`: player/level cliente não nulos, primeira pessoa, MonocleItem em uso; renderiza scope e stats quando alvo válido. `net/alshanex/alshanex_familiars/screen/MonocleOverlay.getTargetedPet(Lnet/minecraft/client/Minecraft;F)Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;` — class SHA-256 `8ddbdb46fc3e64158ead4d087d2d84d2a44601eba6a2770d236a235a3fd1d9d2`; code SHA-256 `1a3787c4211edda572a6a8586d0d0551330025bfc3369bfe300d53595631d50b`: câmera obrigatória; primeiro tenta Minecraft.hitResult ENTITY com AbstractSpellCastingPet; fallback raio de visão ×64 blocos, AABB da câmera expandida na direção do raio e inflada 1, distância² 4096. `net/alshanex/alshanex_familiars/screen/MonocleOverlay.lambda$getTargetedPet$0(Lnet/minecraft/world/entity/Entity;)Z` — class SHA-256 `8ddbdb46fc3e64158ead4d087d2d84d2a44601eba6a2770d236a235a3fd1d9d2`; code SHA-256 `7902b63ed3ffc2b5e5424ca2677c7a6966355be06106c3c970efc60b0b33e723`: não espectador e isPickable; resultado deve ser familiar, sem filtro de dono ou raycast de bloco adicional no fallback. Não presumir visão através de paredes. `net/alshanex/alshanex_familiars/screen/MonocleOverlay.renderPetStats(Lnet/minecraft/client/gui/GuiGraphics;Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/minecraft/client/Minecraft;)V` — class SHA-256 `8ddbdb46fc3e64158ead4d087d2d84d2a44601eba6a2770d236a235a3fd1d9d2`; code SHA-256 `d4b9649139f4ec54a3838ab806dc4098049d36a94dab0f8479fe48da0ade091a`: lê ConsumableData, apresenta SPELL_POWER e SPELL_RESIST como acumulado/limite%, não HP ou armadura. `net/alshanex/familiarslib/util/consumables/FamiliarConsumableSystem$ConsumableType.getMaxLimit()I` — class SHA-256 `3bafc2b6f611c26edd99a86de5e9f81ad66b9697d7a9db59b2ecf2455b8a8865`; code SHA-256 `37090af5c477399adabfdbfae1e17f822a2adee074c7b0ccff345e7a7fe647c7` lê último limite, 45 para ambos. Overlay não escreve progressão nem aplica efeito. Receita shaped [" E ","ESE"," E "], E arcane_essence, S spyglass, resultado 1. Sem mana, dano, cooldown ou débito declarado no uso. QA visual e sincronização física permanecem não testadas.

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098) success. Contrato estático stock; não garante resultado físico. `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `provider_universe_closed=false`.
