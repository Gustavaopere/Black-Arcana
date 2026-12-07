# Dragon Warrior Protective Swap

**Alshanex Familiars 5.1 · contrato técnico estático certificado.**

## Identidade, ativação e comportamento

registerGoals prioridade 1, supplier getSummoner, limiar melee 4 blocos, cooldown 10 ×20=200 ticks. canUse rejeita cooldown positivo, sentado, morto, cama, movimento desabilitado, casa e dono ausente. Pesquisa AbstractSpellCastingPet em AABB expandida 24; rejeita self, mortos, sentados e AbstractMeleeSpellCastingPet; exige UUID do summoner igual. Percorre lista, escolhe primeiro com atacante vivo, lastHurtByMobTimestamp+60 >= tickCount e distância <=4; exclui dono e familiares do mesmo dono. start exige ally e atacante, ServerLevel; performSwap salva posições e rotações, teleporta ambos para posições trocadas e ajusta yaw/headYaw, sem teste de colisão/retorno explícito. start grava cooldown, atribui atacante vivo como alvo do Dragon Warrior, limpa referências. canContinueToUse=false. tickCooldown reduz positivo em 1, mas seu consumidor ainda não foi demonstrado.

## Custos, limites e integração

Falta localizar chamada tickCooldown; não converter valor armazenado em intervalo efetivo. Sem mana/consumo explícitos; não atribuir kill por setTarget. WorldEffectPolicy futuro não pode assumir segurança da troca.

`NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. O provider permanece autoridade.

## Evidência exata

Publisher CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; classe de goal SHA-256 `44c11a6fde7f1daa80fa7737d100021e5951a30c6426642c52e574998444d364`; classe do pet SHA-256 `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), linhas ALSHANEX_51_NEXT.

| Método JVM | SHA-256 do corpo |
|---|---|
| `DragonWarriorPetEntity.registerGoals()V` | `17bc66c09f24df7f2287e48fd80b577afa52b134ec9c688ca0899828d7f2ea91` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.<init>(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Ljava/util/function/Supplier;DI)V` | `6d7ac01746324c76a67396e3aa52732e13e2ec02b49ef3a5abafde9f3a26907d` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.canUse()Z` | `f0c0a0cb10eb7aeeceb34749572f579f0e4a303df2f81e5bb998718bf3498a99` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.isValidAllyToProtect(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;)Z` | `711ec79c2588881b21dc73061e17bbfc0b4d3280bebf8fda3a60ee03cfaee71c` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.findMeleeAttacker(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;)Lnet/minecraft/world/entity/LivingEntity;` | `e7c709dc569426d228bf9a475a10e3c1ea035f67e70ca0716882394a911c59cb` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.canContinueToUse()Z` | `42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.start()V` | `aab4a12ec611c7fb0e04140a730a87808bc397574c3886355babaa0fd23c31ce` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.performSwap(Lnet/minecraft/server/level/ServerLevel;)V` | `1c8d5f6f0f52ba33138f4fc332fbc2b1e21924c40efd20da3b962cf84fd24bb1` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.spawnTeleportParticles(Lnet/minecraft/server/level/ServerLevel;Lnet/minecraft/world/phys/Vec3;)V` | `500c9b426e7daebbc0107d710b58b023f0c39b8ca98c8c6dcd582ba6935c07e5` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.tick()V` | `149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.tickCooldown()V` | `a7da2ea4791031c0b173f247cecc34932aa17f6cbabc178011fdcb851e162d4f` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.isOnCooldown()Z` | `10418f07b1e58b82c4eaa2de26e5f871e644b1f8627353580bd89cd297168ca6` |
| `AlshanexFamiliarGoals$ProtectiveSwapGoal.getRemainingCooldown()I` | `55c3aec14ab0022b0eee6c40b7da6cc9e9eefbc1127e154a35a5ad79427fd854` |

Identidade física instalada não verificada.

## Cooldown sem consumidor no stack stock — replay 47897813014

A busca de referência literal tickCooldown em todas as classes dos três arquivos pinados em ALSHANEX_51_REFERENCE encontrou somente AlshanexFamiliarGoals$ProtectiveSwapGoal.class (SHA-256 44c11a6fde7f1daa80fa7737d100021e5951a30c6426642c52e574998444d364). O método existe, mas não há chamada simbólica externa observada; o próprio goal.tick()V é vazio. Não confundir cooldown de respiração de DragonWarriorPetEntity.tick com este timer. start grava cooldownTimer=200; canUse rejeita >0. No percurso nativo observado, uma instância que gravou o timer não dispõe de decremento agendado demonstrado: não declarar ciclo de 10 segundos; nova instância reinicia o timer pelo construtor. Código externo/reflexão não investigados nem pressupostos. Ponto candidato: decisão de alvo, teleporte e estado cooldown; NO_MUTATION. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251) (saída ALSHANEX_51_NEXT/RESOURCE/REFERENCE/EVENT_METADATA). Contrato estático concluído com limitação funcional explícita.
