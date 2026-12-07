# Cleric Support

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `ClericPetEntity.registerGoals()V`, class SHA-256 `34199d69981a9ab9ebb27a85da0b5762bbb16bf6a02cdf6bce93eec00e467b67`, code SHA-256 `6170c4ae835cf69e274ebd67c0bccca290ee8af50ecdb32be90e4bf6651b2775`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@4–14 obtém listas CLERIC_HEALING_SPELLS e CLERIC_BUFFING_SPELLS; @19–44 registra WizardSupportGoal prioridade 2, speed 1,25, argumentos de intervalo 100 e 180, setSpells com duas listas. @48–49 registra ataque na prioridade 2 em separado. @86–119 cria supportTargetSelector, FindSupportableTargetGoal prioridade 0, argumento boolean true e predicado via invokedynamic. Consumidores e fórmula recuperados abaixo; faltam o corpo do predicado do Cleric e a ligação completa do selector à rotina de tick. Não tratar como cura de valor fixo nem dois casts por tick.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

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

[Replay exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135). Pendentes: predicado do Cleric, Utils.shouldHealEntity, lifecycle de suporte no pet. Não promover ainda.

## Predicado e setter — replay 47897813014

`ClericPetEntity.lambda$registerGoals$1(LivingEntity)Z` (corpo SHA-256 `827b193a13719580f411cbc5df9db9d928845feb608261b9b939ed5a32f9874c`) exige HP×1,6f < maxHP e tipo VILLAGE_ALLIES ou Player. `clericSetGoal(ServerPlayer)V` (`2698af14acc0d764c053b01a05dff2acfd2078d4cbf852165b3e2517152e00f4`) delega setSupportTarget; setter (`09217fdd38cc8512bbb3c2edf810aecbc28b5a80a7bf7aac158548b6c244d18e`) grava campo, getter (`127667cab82349a12c66401673d91d6233d4440cf7181362f1c0dcf85270e872`) lê. Utils.shouldHealEntity(Entity,Entity)Z (`62f126892867ec4bbe2b4f57c2588a9d7079d1f1e64f1f981a47e4ac07b96bb0`) aplica gates de neutralidade/raiva, identidade, tags, aliança, equipe e categoria; não substituir por teste simples de distância. O tick específico do Cleric não prova tick de supportTargetSelector; falta consumidor herdado e recursos dessas tags. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251).
