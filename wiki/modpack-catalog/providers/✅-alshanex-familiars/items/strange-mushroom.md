# Strange Mushroom

**✅ Contrato técnico estático certificado — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:strange_mushroom`, ItemRegistry.<clinit> @436; stack 16; FAMILIAR_CONSUMABLE ENRAGED tier 1. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md); identidade física instalada não verificada.

## Ativação, efeitos, parâmetros e limites

Interação do dono: C'=min(C+1,10); rejeita C≥10; shrink(1) após aplicação. ATTACK_DAMAGE ADD_VALUE=0,5×C', até +5 no atributo, não dano final. Enum e consumidor comprovados no dossiê compartilhado. [Parâmetros comuns](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Não atribuir Mastery à mera tentativa ou alteração de estado.

## Aquisição

Loot additional_mushroom_cow_loot: killed_by_player, uma rolagem; sem Looting 0,20; com nível L≥1, 0,25+0,05×(L−1). Vínculo efetivo do modificador comprovado no replay abaixo.

- `data/alshanex_familiars/loot_table/entities/additional_mushroom_cow_loot.json` SHA-256 `bafcdc4bbb8b18d8e7371e42b6b3ccc58dbb149486f8a975595350fa87bdc27a`.

## Localizadores e validação

- `net/alshanex/alshanex_familiars/item/consumables/StrangeMushroom.<init>()V` — class SHA-256 `60d4ba93c20a0885e23cf71a59987276329a6808940809875de3c8ed899a30a2`; code SHA-256 `d7e395470d4c6230335ae5b33beeb4cb496d5ea08a105043566ae8df17f007ab`; offsets 5, 8, 10, 13, 16, 21, 28, 31, 32, 35, 38.

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Lacunas anteriores complementadas abaixo. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Fechamento estático — replay 47685863463

`data/alshanex_familiars/loot_modifiers/entity_loot/strange_mushroom_loot.json` SHA-256 `72453770b71f975485899e777ae98d0a57c2271be7fb5ac73cd8dfe0384a0a07` liga insert a minecraft:entities/mooshroom; `data/alshanex_familiars/loot_modifiers/entity_loot/items_from_shearing_bogged.json` SHA-256 `abc1475674002c709f5a6e74d600c2f156c7f102a640ef59dd22ff2faddda216` declara chance 1, lista unitária strange_mushroom e gate minecraft:shearing/bogged; ambas registradas globalmente. Consumidor de progressão: [enum](../EXACT-5.1-CONSUMABLE-PARAMETERS.md), ENRAGED ID 5, tier1; não atribuir dano diretamente ao item. [Vínculos](../EXACT-5.1-LOOT-BINDINGS.md).

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098) success. Contrato de consumo e aquisição stock comprovado; não garante resultado físico. `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `provider_universe_closed=false`.

## Reabertura justificada — efeito independente ainda não localizado

A [documentação oficial de itens](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items) descreve também chance de ativar Heartstop ao receber dano, consumindo stack de Enraged. O replay anterior certificou somente o consumo e o atributo ATTACK_DAMAGE; não demonstra o consumidor de dano, chance, duração, custo por ativação nem ordem de atualização do estado. A certificação anterior foi retirada por esta lacuna funcional material, preservando as evidências válidas. Não confundir descrição de versão não fixada com comportamento binário confirmado de 5.1. Próximo passo: localizar eventos/goals do provider e verificar a cadeia de dano no publisher pinado.

## Consumidor Heartstop localizado — replay 47708945519

`net/alshanex/alshanex_familiars/event/ServerEvents.onDamageTaken(Lnet/neoforged/neoforge/event/entity/living/LivingDamageEvent$Pre;)V`, class SHA-256 `e4f58cad4b57043ecf89b5692d98dd61315464528a633ecbb06a26647304d9fa`, code SHA-256 `599eedc520f2c123c344b04e7709efb288f90e3e417c27ba2f009467c3e066a4`: @120–143 exige vítima AbstractSpellCastingPet e C>0; @150–162 Random.nextInt(100)<10 (10/100), independente da quantidade de stacks; @167–178 grava C−1 antes de solicitar HEARTSTOP por 100 ticks, amplifier 0, flags false,false,true (@186–198). O retorno booleano addEffect é descartado; não há restituição de stack nesse ramo. @203–258 animação interact e partículas Blood. `AbstractSpellCastingPet.setEnragedStacks(Ljava/lang/Integer;)V`, code SHA-256 `95a93c553ac6ecfa4b547dede63fadb69bf5712b5eb5b67296d0307d8e3a8af9`, escreve ConsumableData ENRAGED e chama updateConsumableData @18. O ramo BLOCKING é avaliado depois e independentemente. [Replay SHA-exato success](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). Falta verificar o consumidor Heartstop no host e consequências sobre dano acumulado/expiração; manter parcial. NO_MUTATION.

## Consumidor Heartstop no host — replay 47891099803

Iron's 3.16.4 `ServerPlayerEvents.onBeforeDamageTaken(LivingDamageEvent$Pre)V`, class SHA-256 `06bfa4980ac3ec0c6d147d897514c4c289a1619be37ef510b30551e1f4310af8`, code `37501ec305f5c56da1255241a11f1a0bb7d8cf97a2e2a199eed9a8770d3990fb`: @6/13 exige IMagicEntity ou ServerPlayer, @25–31 HEARTSTOP presente; @39–46 passa 0,5×getOriginalDamage() a SyncedSpellData.addHeartstopDamage; @51 setNewDamage(0). `HeartstopEffect.onEffectRemoved(LivingEntity,I)V` class SHA-256 `9b2d41940f484dc33f7a628c6b0fc0b05a065bb8f6ddd024ba97c353ba0bf03d`, code `593f352d09e4c8d5c28a1121846bc59db84032227a3c0b784bf79a0743c62439`: tickCount>60 solicita hurt(HEARTSTOP, getHeartstopAccumulatedDamage()), caso contrário kill(); depois zera acumulador. applyEffectTick (`908c56d90d7869259d0160b25551060c52cc3ad711c5ea343327220ecff2448b`) tem feedback cardíaco client-side Player. A anotação SubscribeEvent do produtor Alshanex está verificada. Falta selar os métodos do acumulador, registro/ordem do listener host e o lifecycle de merge/remoção. Não afirmar imunidade ou metade do dano final. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135).

## Acumulador e ordem de eventos — replay 47897813014

SyncedSpellData.addHeartstopDamage(F)V (corpo 4b7c4b43004b2ce39583ba534e8554773f6658de5904b60284b33d81a509cedc) soma float ao campo heartStopAccumulatedDamage e doSync, sem clamp explícito; getHeartstopAccumulatedDamage()F (bb23e3f13f386b7d33e8a569e675917e4cc0f6cd19965d33d68a74742313654f) lê o campo; setHeartstopAccumulatedDamage(F)V (59c65f624f80fe05515d423e0809cad13cb89bfcabf1e82dedd500b42aae2a47) sobrescreve e sincroniza. Metadados confirmam EventBusSubscriber em ambos produtores, SubscribeEvent sem parâmetros explícitos em onDamageTaken e onBeforeDamageTaken; ambos LivingDamageEvent.Pre. Não garantir ordem relativa de subscribers de mesma prioridade ou interceptação do primeiro impacto disparador. Duração solicitada 100 ticks, aceitação/refresh/removal seguem lifecycle host/vanilla; callback de remoção e consequência comprovados, sem promessa de duração cumulativa ou dano final. Ponto candidato: evento de dano, decremento de stack e acumulador; NO_MUTATION, não duplicar dano diferido. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251) (saída ALSHANEX_51_NEXT/RESOURCE/REFERENCE/EVENT_METADATA). Contrato estático concluído.
