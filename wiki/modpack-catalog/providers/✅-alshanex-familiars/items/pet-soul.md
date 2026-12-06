# Pet Soul

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade

`alshanex_familiars:pet_soul`, ItemRegistry.<clinit> @32; holder FAMILIAR_SOUL; lambda$static$1 @35; stack 16, RARE. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md), identidade física instalada não verificada.

## Ativação e comportamento

useOn obtém Level, Player, bloco clicado e stack; shrink(1) @25; Inventory.add(GLASS_BOTTLE,1) @43, retorno descartado; cria SoulEntity pelo holder SOUL, posição centro do bloco+(0,1,0), YRot do player, solicita addFreshEntity @95 (retorno descartado) e retorna SUCCESS @99. Nenhum gate cliente/servidor explícito demonstrado nesse callback, nem setOwnerUUID. Não presumir sucesso de inserção, recuperação ou vínculo. A ação de liberar SoulEntity é independente das receitas que usam a Familiar Soul. Pendente comportamento/captura/vida da entidade e aquisição nativa.

## Localizadores e autoridade

- `net/alshanex/alshanex_familiars/item/BottledSoul.<init>()V` — class SHA-256 `ac94020b15e027bbb1346af3fd43eb44ef7ff4c890c2645fcd0e47c5ca4b6492`; code SHA-256 `38d058ebcbcead58844c28e3afb7e30ef74ca7b612fa21303084fd8a18d47310`; offsets 5, 8, 10, 13, 16, 19.
- `net/alshanex/alshanex_familiars/item/BottledSoul.useOn(Lnet/minecraft/world/item/context/UseOnContext;)Lnet/minecraft/world/InteractionResult;` — class SHA-256 `ac94020b15e027bbb1346af3fd43eb44ef7ff4c890c2645fcd0e47c5ca4b6492`; code SHA-256 `671979c84f68ea0c442cd9b9772b78a9e515f95f695f931bb8191365ff366795`; offsets 1, 6, 11, 17, 24, 25, 29, 36, 39, 40, 43, 46, 51, 54, 57, 61, 70, 73, 74, 75, 76, 79, 85, 89, 95, 98, 99.

[Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Não há hook homologado; NO_MUTATION; physical_qa=NOT_TESTED; provider_universe_closed=false. Manter parcial até fechar a cadeia causal material.
