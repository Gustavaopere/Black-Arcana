# Mysterious Orb

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade

`alshanex_familiars:mysterious_orb`, ItemRegistry.<clinit> @510; registro condicional a Tunes N' Tomes @501–528; factory lambda$static$22. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md), identidade física instalada não verificada.

## Ativação e comportamento

use consulta FamiliarAdvancementsHelper.hasCompletedTamingEvents @8 e isTunesNTomesInstalled @14; quando ambos verdadeiros, shrink(1), Inventory.add(TunesCompat.getBardHarp), se holder BARD_TRINKET não nulo adiciona uma unidade. Os retornos de add são descartados; ao fim delega Item.use. Não há gate explícito de servidor no callback; não assumir atomicidade ou entrega efetiva. TunesCompat.getBardHarp cria ItemStack de TItemRegistry.BARD_HARP count 1. Falta prova dos critérios exatos de taming e origem do orb; não inferir conjuração, cooldown ou acesso fora da condição.

## Localizadores e autoridade

- `net/alshanex/alshanex_familiars/item/MysteriousOrb.<init>(Lnet/minecraft/world/item/Item$Properties;)V` — class SHA-256 `89c311c2446750a60044631479a6d41d0fde1c3724404149a209c802ee10f1bf`; code SHA-256 `405f81f0b51683db4ab14a729fb164a2c889439967d0bfe6248ebe8183a4873d`; offsets 2.
- `net/alshanex/alshanex_familiars/item/MysteriousOrb.use(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder;` — class SHA-256 `89c311c2446750a60044631479a6d41d0fde1c3724404149a209c802ee10f1bf`; code SHA-256 `6f96ca3a69ffbc9623ac59717d64f62d0e4bbf727fc20a37d5248d7a575cdf7f`; offsets 2, 8, 11, 14, 17, 22, 23, 27, 30, 33, 36, 37, 40, 44, 51, 54, 59, 62, 63, 66, 69, 74.

[Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Não há hook homologado; NO_MUTATION; physical_qa=NOT_TESTED; provider_universe_closed=false. Manter parcial até fechar a cadeia causal material.
