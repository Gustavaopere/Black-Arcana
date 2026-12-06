# Monocle

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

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

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Lacunas acima impedem promoção do contrato. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
