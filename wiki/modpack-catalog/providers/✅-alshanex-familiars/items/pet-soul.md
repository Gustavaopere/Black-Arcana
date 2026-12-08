# Pet Soul

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:pet_soul`, ItemRegistry.<clinit> @32; holder FAMILIAR_SOUL; lambda$static$1 @35; stack 16, RARE. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md), identidade física instalada não verificada.

## Ativação e comportamento

useOn obtém Level, Player, bloco clicado e stack; shrink(1) @25; Inventory.add(GLASS_BOTTLE,1) @43, retorno descartado; cria SoulEntity pelo holder SOUL, posição centro do bloco+(0,1,0), YRot do player, solicita addFreshEntity @95 (retorno descartado) e retorna SUCCESS @99. Nenhum gate cliente/servidor explícito demonstrado nesse callback, nem setOwnerUUID. Não presumir sucesso de inserção, recuperação ou vínculo. A ação de liberar SoulEntity é independente das receitas que usam a Familiar Soul. Comportamento/captura/vida da entidade e aquisição nativa detalhados abaixo.

## Localizadores e autoridade

- `net/alshanex/alshanex_familiars/item/BottledSoul.<init>()V` — class SHA-256 `ac94020b15e027bbb1346af3fd43eb44ef7ff4c890c2645fcd0e47c5ca4b6492`; code SHA-256 `38d058ebcbcead58844c28e3afb7e30ef74ca7b612fa21303084fd8a18d47310`; offsets 5, 8, 10, 13, 16, 19.
- `net/alshanex/alshanex_familiars/item/BottledSoul.useOn(Lnet/minecraft/world/item/context/UseOnContext;)Lnet/minecraft/world/InteractionResult;` — class SHA-256 `ac94020b15e027bbb1346af3fd43eb44ef7ff4c890c2645fcd0e47c5ca4b6492`; code SHA-256 `671979c84f68ea0c442cd9b9772b78a9e515f95f695f931bb8191365ff366795`; offsets 1, 6, 11, 17, 24, 25, 29, 36, 39, 40, 43, 46, 51, 54, 57, 61, 70, 73, 74, 75, 76, 79, 85, 89, 95, 98, 99.

[Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Não há hook homologado; NO_MUTATION; physical_qa=NOT_TESTED; provider_universe_closed=false. Cadeia de captura e soltura fechada no complemento.

## Captura, entidade e ciclo de vida — 5.1

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. `net/alshanex/alshanex_familiars/entity/misc/SoulEntity.mobInteract(Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResult;` code SHA-256 `af2fafe66cde931ed12f7cae9f66674e7cc05d6afc988bce0457f5d83c6cadf9`. Só no servidor (@1–7) e com GLASS_BOTTLE na mão (@12–21), reduz stack em 1 (@30), emite partículas, cria ItemEntity de FAMILIAR_SOUL na posição da alma (@71–110), solicita addFreshEntity (@113, retorno descartado) e discard (@118). Retorna SUCCESS inclusive em ramos sem captura; não usar InteractionResult como prova do efeito. Não há condição de dono nesse callback. A wiki oficial descreve almas em Origin Island; o caminho de captura/release independe da distribuição de spawn, não inferida aqui. [Documentação oficial](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items).

`prepareAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;` code SHA-256 `74a020942703f41380fcb3cf403637faea2b34fe8af1d6f59d91e7ef785df434` registra ATTACK_DAMAGE=3, ATTACK_KNOCKBACK=0, MAX_HEALTH=50, FOLLOW_RANGE=24, FLYING_SPEED=0,10000000149011612 e MOVEMENT_SPEED=0,25. `registerGoals()V` hash `e4f9bf82fd2ab95090798cf0cd3577c6311526d05eca5c460917d921b0628f95` FloatGoal prioridade 1 e WaterAvoidingRandomFlyingGoal prioridade 10 velocidade 1; nenhum goal de ataque registrado neste método. isAttackable() retorna false; isInvulnerableTo(DamageSource) retorna true (hash `95ef737cd8a13db65e3eb3c18e8816a5179dcbdf341309522ab00e95d5aae6d2`). Save/load delega PathfinderMob. Não é familiar vinculado, não há dano/raio/cooldown de captura. Custo da soltura: um pet_soul, tentativa de devolver garrafa, spawn solicitado; custo da captura: uma garrafa, tentativa de drop, descarte da alma. Não há garantia de atomicidade nem hook mutador homologado.
