# Tiny Totem

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:tiny_totem`, ItemRegistry.<clinit> @904; stack 1; UNCOMMON; estende AbstractFamiliarTotem. Superclasse `net/alshanex/familiarslib/item/AbstractFamiliarTotem`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md); identidade física instalada não verificada.

## Ativação, efeitos, parâmetros e limites

Construtor delega ao pai. Evento consumidor e parâmetros de sobrevivência demonstrados abaixo; não presumir ressurreição, cura, invulnerabilidade nem perda do item. [Parâmetros comuns](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Não atribuir Mastery à mera tentativa ou alteração de estado.

## Aquisição

Receita shrinking de totem_of_undying.

- `data/alshanex_familiars/recipe/shrinking/tiny_totem.json` SHA-256 `c4762afa4445349264efe3e3de5c184df4ac20037b068939681040064b450259`.

## Localizadores e validação

- `net/alshanex/alshanex_familiars/item/TinyTotem.<init>()V` — class SHA-256 `13ac8fb92429000fa7cd5ef54790cd8c7d8ef8d2ec2ec399a68d1f81371cb702`; code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`; offsets 1, 4, 5, 8, 11, 14.

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Lacunas anteriores complementadas no fechamento abaixo. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Vínculo binário e consumidor dependente — 5.1

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. `net/alshanex/familiarslib/item/AbstractFamiliarTotem.interactLivingEntity(ItemStack,Player,LivingEntity,InteractionHand)InteractionResult` code SHA-256 `e94b6aacb43f0e4b9ddc56bbd96d8f9350adeee2875f20af9e17dc422ecdb289`: rejeita isValidPet=false e pet.getTotem=true, exige bind, swing e setItemInHand no sucesso. `bind(ItemStack,LivingEntity,Player)Z` code SHA-256 `9c31842a588e53d9353784ceffad2aa169693246db856b97facba27db3403dfb` exige servidor, AbstractSpellCastingPet e summoner.is(player), @1–45; guarda SOUL_LINK com petUUID, nome opcional, entity type, saveWithoutId; setTotem(true) @194/@295. Se SOUL_LINK anterior existe, remove antes de comparar UUID; se mesmo UUID pula substituição, mas ainda seta flag verdadeira. Não presumir unbind consistente. [Sobrevivência](../systems/familiologist-familiar-survival.md) comprova prioridade HIGH da FamiliarsLib e HIGHEST da armadura, com rota de 80 mana precedente ao totem. A fonte oficial [FamiliarDeathEventHandler](https://github.com/Alshanex/FamiliarsLib/blob/6b237b5f56797f1910503f95297e97eac1388cc7/src/main/java/net/alshanex/familiarslib/event/FamiliarDeathEventHandler.java) corrobora busca do SOUL_LINK por UUID, cura à metade do máximo, cancelamento, shrink(1), setTotem(false), removeEffectsCuredBy(PROTECTED_BY_TOTEM), broadcastEntityEvent(35). A prova exata da cadeia de inventário e settlement está no fechamento abaixo.

## Fechamento estático — vínculo, sobrevivência e aquisição

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) success. `net/alshanex/familiarslib/event/FamiliarDeathEventHandler.onLivingDeath(Lnet/neoforged/neoforge/event/entity/living/LivingDeathEvent;)V`, class SHA-256 `7d9cd4d0f38aac32164d5fa735494bd58fa6300340284e55bb5b49ab8bf1c26b`, code SHA-256 `7e7bcafc8f050507369e60fd5d1a15d0ddd4b474f9cedf7010a52f91a6547873`: @1–51 exige lado servidor, familiar e summoner ServerPlayer. Se advancement de revival e mana≥80, ramo @63–124 recupera metade do HP máximo, debita 80 mana, sincroniza e cancela morte; não usa totem. Se mana insuficiente ou advancement ausente, @130–170 ou @179–216 procura vínculo; quando encontrado, seta HP=maxHP/2, cancela morte, shrink(1), setTotem(false), triggerTotem. Não há invulnerabilidade ou efeito positivo explícito nesse ramo. `findBoundSoulLink(Player,AbstractSpellCastingPet)ItemStack` hash `22733e1804f4e6d34267537619a16b87067a02870d14360c5585f3464b4a29ce` busca primeiro vínculo nos itens do inventário, depois hotbar 0–8, armor e offhand slot 0; `isSoulLinkBoundToPet(ItemStack,AbstractSpellCastingPet)Z` hash `3bf276b77cf68132b605e5726c792a246bb020592fd7b3007c279864a3b6457c` exige AbstractFamiliarTotem, containsEntity, SOUL_LINK com petUUID igual ao UUID do familiar. Não exige classe concreta TinyTotem ou flag de totem no evento. `triggerTotem(AbstractSpellCastingPet)V` hash `65033b8f8cabcda44fe0ad46e489bf0b73d5f830339535da7553318eaa1882b5` remove efeitos curáveis por PROTECTED_BY_TOTEM e emite evento de entidade 35; retorno de remoção descartado. Ramo de morte sem prevenção segue handleDeath; prioridade externa em [sobrevivência](../systems/familiologist-familiar-survival.md). Receita stock transforma um totem_of_undying em tiny_totem ×1, estação 100 ticks com saída vazia e consumo de uma unidade conforme [Broken Shield](broken-shield.md#fechamento-estático--aquisição-e-consumidor-blocking). Sem afirmar sucesso físico, sem duplicar proteção ou Mastery. NO_MUTATION.
