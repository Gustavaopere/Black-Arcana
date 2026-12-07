# Mage Charged Support

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `MagePetEntity.registerGoals()V`, class SHA-256 `c034d3e9df52dc483daf17df2ff32cc881252549dc7a3be0c1f4daadf17fb4a1`, code SHA-256 `b438afa897be097ffa7d14dfe0d6736b5392f1ffb986f54ffb0d5773503da7d4`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@10–50 registra FamiliarGoals$ApplyRandomEffectGoal(AbstractSpellCastingPet,Supplier,List,int) prioridade 2, supplier via invokedynamic, lista unitária MobEffectInstance(CHARGED,200,1,false,false), argumento final 600. Efeito Iron's; não interpretar 600 como cadência real até verificar canUse/tick. Faltam supplier resolvido, filtros, lado, refresh, custos e comportamento do efeito no host; não atribuir dano elétrico ao tick.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.

## Consumidor do goal — replay 47891099803

Binding @20 de registerGoals aponta AbstractSpellCastingPet.getSummoner. ApplyRandomEffectGoal.canUse()Z (`ebee8610f3b1f08f7dd796b643eaf7a67f0be1d4910c28b931bae3f812233622`) exige não stunned, alvo resolvido, canExecuteGoalsInHouse e distância horizontal²≤400; incrementa contador apenas após gates, retorna true se >=interval=600. start()V (`3b77bb10ec3e30680f5d705ee8b4d604b21472aee3a6d3d209de2d702ff552be`) zera, anima, resolve supplier, sorteia índice com ThreadLocalRandom.nextInt(size) e chama addEffect diretamente com instância da lista, sem cópia explícita ou verificação do boolean; lista unitária CHARGED. canContinueToUse repete gate e canUse. 600 avaliações elegíveis não é 600 ticks garantidos. Sem débito explícito. Falta factory registrada do CHARGED e seus modificadores/consumidores, além de comportamento host de atualização da instância. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135).

## Factory CHARGED — replay 47897813014

`MobEffectRegistry.<clinit>` @100–111 registra CHARGED, binding @103 para lambda$static$5, corpo SHA-256 `c53b4acb43d57db44b90db04731d567e5e9b348750024f32f9a51d2b56f40fab`: ChargeEffect BENEFICIAL, cor 3311322; ATTACK_DAMAGE, MOVEMENT_SPEED, LIGHTNING_SPELL_POWER recebem ADD_MULTIPLIED_TOTAL, base double 0,05000000074505806, id irons_spellbooks:mobeffect_charged. Não inferir escala final do amplificador 1 ou refresh sem consumidor. A classe real chama-se ChargeEffect, sem d. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251).
