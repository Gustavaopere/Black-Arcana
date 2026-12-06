# Tiny Totem

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:tiny_totem`, ItemRegistry.<clinit> @904; stack 1; UNCOMMON; estende AbstractFamiliarTotem. Superclasse `net/alshanex/familiarslib/item/AbstractFamiliarTotem`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md); identidade física instalada não verificada.

## Ativação, efeitos, parâmetros e limites

Construtor delega ao pai. Falta evento consumidor e parâmetros de sobrevivência; não presumir ressurreição, cura, invulnerabilidade nem perda do item. [Parâmetros comuns](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Não atribuir Mastery à mera tentativa ou alteração de estado.

## Aquisição

Receita shrinking de totem_of_undying.

- `data/alshanex_familiars/recipe/shrinking/tiny_totem.json` SHA-256 `c4762afa4445349264efe3e3de5c184df4ac20037b068939681040064b450259`.

## Localizadores e validação

- `net/alshanex/alshanex_familiars/item/TinyTotem.<init>()V` — class SHA-256 `13ac8fb92429000fa7cd5ef54790cd8c7d8ef8d2ec2ec399a68d1f81371cb702`; code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`; offsets 1, 4, 5, 8, 11, 14.

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Lacunas acima impedem promoção do contrato. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Vínculo binário e consumidor dependente — 5.1

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. `net/alshanex/familiarslib/item/AbstractFamiliarTotem.interactLivingEntity(ItemStack,Player,LivingEntity,InteractionHand)InteractionResult` code SHA-256 `e94b6aacb43f0e4b9ddc56bbd96d8f9350adeee2875f20af9e17dc422ecdb289`: rejeita isValidPet=false e pet.getTotem=true, exige bind, swing e setItemInHand no sucesso. `bind(ItemStack,LivingEntity,Player)Z` code SHA-256 `9c31842a588e53d9353784ceffad2aa169693246db856b97facba27db3403dfb` exige servidor, AbstractSpellCastingPet e summoner.is(player), @1–45; guarda SOUL_LINK com petUUID, nome opcional, entity type, saveWithoutId; setTotem(true) @194/@295. Se SOUL_LINK anterior existe, remove antes de comparar UUID; se mesmo UUID pula substituição, mas ainda seta flag verdadeira. Não presumir unbind consistente. [Sobrevivência](../systems/familiologist-familiar-survival.md) comprova prioridade HIGH da FamiliarsLib e HIGHEST da armadura, com rota de 80 mana precedente ao totem. A fonte oficial [FamiliarDeathEventHandler](https://github.com/Alshanex/FamiliarsLib/blob/6b237b5f56797f1910503f95297e97eac1388cc7/src/main/java/net/alshanex/familiarslib/event/FamiliarDeathEventHandler.java) corrobora busca do SOUL_LINK por UUID, cura à metade do máximo, cancelamento, shrink(1), setTotem(false), removeEffectsCuredBy(PROTECTED_BY_TOTEM), broadcastEntityEvent(35). A prova exata completa da cadeia de inventário/settlement segue no replay direcionado; não converter fonte corroborativa isolada em selo.
