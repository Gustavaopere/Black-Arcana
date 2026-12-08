# Cleric Support

**✅ Contrato técnico estático certificado — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `ClericPetEntity.registerGoals()V`, class SHA-256 `34199d69981a9ab9ebb27a85da0b5762bbb16bf6a02cdf6bce93eec00e467b67`, code SHA-256 `6170c4ae835cf69e274ebd67c0bccca290ee8af50ecdb32be90e4bf6651b2775`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@4–14 obtém listas CLERIC_HEALING_SPELLS e CLERIC_BUFFING_SPELLS; @19–44 registra WizardSupportGoal prioridade 2, speed 1,25, argumentos de intervalo 100 e 180, setSpells com duas listas. @48–49 registra ataque na prioridade 2 em separado. @86–119 cria supportTargetSelector, FindSupportableTargetGoal prioridade 0, argumento boolean true e predicado via invokedynamic. Consumidores, fórmula, predicado e limite de agendamento documentados abaixo. Não tratar como cura de valor fixo nem dois casts por tick.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. O contrato estático não garante seleção autônoma ou execução do cast.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.

## Consumidores nativos — replay 47891099803 / job 146881264135

`registerGoals` @108 usa classe literal LivingEntity; @111 aponta para `lambda$registerGoals$1`. Tags stock replace=false: healing = cleanse, healing_circle, blessing_of_life (SHA-256 `4c14a577c82e62a8a788d57c480f6a6dc9f783d72af7676ee505d1cc523a2cbe`), buffing = fortify (`d1535667bcf336e2fad1b6958b227edf700dc27c8447ba9576d23ccc95824a30`).

FindSupportableTargetGoal usa TargetingConditions.forNonCombat, alcance 2×followDistance, predicado fornecido, intervalo de busca vanilla 40; start seta supportTarget e limpa target de combate; a cada tickCount%20 revalida o alvo, stop limpa referências. WizardSupportGoal inicializa qualidade 0,1–0,3 e raio 20; exige mob não agressivo, alvo de suporte vivo, Utils.shouldHealEntity e HP <90%. Durante tick acumula seeTime com LOS, zera sem LOS, controla movimento e timer. Se casting terrestre, velocidade ×0,2. Com d²<400 e seeTime≥5, para navegação e olha alvo. Timer = trunc(100 + 80×sqrt(d²)/20), sem clamp observado; start passa d²=100. Ao vencer timer, se não estiver casting, tenta ação e reseta timer; cancela cast se alvo morrer ou shouldAIStopCasting. Escolha de buff usa p=HP/maxHP apenas quando lista buff não vazia e alvo Mob agressivo, senão p=0. nextFloat>p escolhe lista healing, senão buffing; sorteia elemento uniforme, lista vazia retorna NONE. **doSpellAction chama getNextSpellType duas vezes:** primeira seleção fornece maxLevel M, nível=max(1,trunc(M×lerp(U,0,1,0,3))), segunda seleção fornece a magia efetivamente solicitada e shouldAIStopCasting. As duas seleções podem divergir. Sempre limpa supportTarget após a tentativa. Não há débito de mana neste método; a execução e custos específicos pertencem ao cast nativo.

| Método host | SHA-256 corpo |
|---|---|
| FindSupportableTargetGoal.<init> | `139e84de7206272905beae48dff39de41db71b2ab93164dc5c4a91ae7899154d` |
| FindSupportableTargetGoal.start | `f89c848e2aa173c89ab58f27aec9308e7ae5395ea34e05d391e052fa9b33f4b0` |
| FindSupportableTargetGoal.canContinueToUse | `bc63deec10e6577c7fd5872dd9719af640bae137edcd7e1811b4c325892a7dd8` |
| WizardSupportGoal.canUse | `daf0d6e22f5b39a3c77a61d73a04687e1c439a2a17b07797f0d9a3ae57716c8e` |
| WizardSupportGoal.tick | `ab4506f8abe62a3d0a80979f8c56608eba29eb735f6caeace5d824ac5f2e4c6d` |
| WizardSupportGoal.resetAttackTimer | `b81cf3dafe27da8deed16408c659eebdc85818b58a0f2083dce47cae552f8466` |
| WizardSupportGoal.getNextSpellType | `bfacef8ae83c8633516524c28e1ea6f6fec909086a33b767ba648a3dabef2866` |
| WizardSupportGoal.doSpellAction | `087fe125603e445257e31c27795f07baf0ba0faac379359b9f1bc385e6c5a713` |

[Replay exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135). As lacunas históricas deste replay são tratadas nos complementos seguintes.

## Predicado e setter — replay 47897813014

`ClericPetEntity.lambda$registerGoals$1(LivingEntity)Z` (corpo SHA-256 `827b193a13719580f411cbc5df9db9d928845feb608261b9b939ed5a32f9874c`) exige HP×1,6f < maxHP e tipo VILLAGE_ALLIES ou Player. `clericSetGoal(ServerPlayer)V` (`2698af14acc0d764c053b01a05dff2acfd2078d4cbf852165b3e2517152e00f4`) delega setSupportTarget; setter (`09217fdd38cc8512bbb3c2edf810aecbc28b5a80a7bf7aac158548b6c244d18e`) grava campo, getter (`127667cab82349a12c66401673d91d6233d4440cf7181362f1c0dcf85270e872`) lê. Utils.shouldHealEntity(Entity,Entity)Z (`62f126892867ec4bbe2b4f57c2588a9d7079d1f1e64f1f981a47e4ac07b96bb0`) aplica gates de neutralidade/raiva, identidade, tags, aliança, equipe e categoria; não substituir por teste simples de distância. O tick específico do Cleric não prova tick de supportTargetSelector; veja o fechamento negativo de referências e as tags no replay seguinte. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251).

## Fechamento estático do targeting e limite de agendamento — replay 47916229905

`Utils.shouldHealEntity(Entity,Entity)Z` (hash já pinado acima): @0–35 rejeita NeutralMob caster zangado com alvo LivingEntity; @36–42 aceita identidade; @43–64 aceita tipo ALWAYS_HEAL quando caster não Enemy; @65–82 aceita aliança bidirecional; @83–98, se caster tem equipe, retorna teste de aliança do alvo com ela; @99–110, se caster Player, exige alvo Player; @111–145 exige categoria de entidade igual e equivalência de ambos serem Enemy. Não é uma regra de cura universal.

Tags stock host, replace=false:
- `data/irons_spellbooks/tags/entity_type/village_allies.json`: `81cc183230d7c45dd1030f1d96b847f63cf3dffca9b3d1d736ae5f689a61afa5`; iron_golem, villager (duplicado), irons_spellbooks:priest, guardvillagers:guard opcional.
- `data/irons_spellbooks/tags/entity_type/always_heal.json`: `cf3e2b7f8665db17261c272e0089df2b3b56e22320616270f2a4e178133a7b65`; iron_golem, villager, pig, sheep, cow, chicken, wolf, cat, wandering_trader, guardvillagers:guard opcional.

A varredura de bytes em **todas as classes dos três publishers pinados**, não apenas no recorte disassemblado, emitiu `ALSHANEX_51_REFERENCE` para supportTargetSelector somente em ClericPetEntity (SHA já pinado) e PriestEntity do host (`162e4067d0448cb5d4ec4bb6f5818bdefb9e5dcafd29d5eabd2035754970f0a2`), que não é superclasse de ClericPetEntity. Na classe Cleric, registerGoals @95 grava o novo selector e @99 o lê para addGoal; nenhum outro corpo recuperado referencia o campo. `tick()V` (`50ea60b839eafb92fc6722cef3d7d9b3493356c66946aa516f9096936f34ca6f`) @1 delega AbstractTerrestrianSpellCastingPet.tick e trata conversão de zumbi. AbstractSpellCastingPet.customServerAiStep (`489f85ad7998c0575de906152b369b0bac5333bf526d0b5b9e527422dfc3146c`) delega AbstractSpellCastingMob.customServerAiStep (`51ee578b58377d290806a365e90259c1204f83e6e05de766c5e782558ca32195`) que invoca PathfinderMob.customServerAiStep @1. A busca de clericSetGoal também encontrou somente a classe Cleric. Assim, o selector de suporte é criado à parte do goalSelector normal; **não foi localizado consumidor nativo que agende o selector separado** no stack inspecionado. O WizardSupportGoal registrado no goalSelector normal pode consumir supportTarget preenchido; a chamada a clericSetGoal/setSupportTarget não é prova de acionamento automático. O contrato certifica o registro, a lógica condicional e o limite negativo estático, não atividade autônoma, reflexão externa, mixins de outros mods nem ocorrência física de cura. Custos e aplicação das magias são do cast do host. NO_MUTATION.

[Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47916229905/job/146966757200); ALSHANEX_51_NEXT, ALSHANEX_51_REFERENCE e ALSHANEX_51_RESOURCE.
