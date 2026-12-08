# Hunter Watcher

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado.**

## Identidade, comportamento e parâmetros

`net.alshanex.alshanex_familiars.entity.HunterPetEntity.registerGoals()V` registra TargetAttackerOfPlayersGoal prioridade 4 (@13–28), supplier ligado a getSummoner (@20). Separadamente registra NearestAttackableTargetGoal para AbstractSkeleton prioridade 6, boolean false (@35 em diante). Classe SHA-256 `b459dcd0563c5a1571180be2a58bc48e347233554b0a0912076d4aee320ad0c7`; corpo `c5548e13b3bb69cb2968988233cbb30bbbe20f90e66ed3ef04b95c6d068aecee`.

FamiliarsLib 2.1, `net/alshanex/familiarslib/util/familiars/FamiliarGoals$TargetAttackerOfPlayersGoal`, classe SHA-256 `4d63cd115f84864ac4167de5a98b17762da5b61da1fc2598add4ed0979ae325c`. Construtor (AbstractSpellCastingPet,Supplier)V chama TargetGoal(Mob,true), guarda pet/owner, flag TARGET. canUse exige dono resolvido, movimento habilitado, pet não imóvel e canExecuteGoalsInHouse. Consulta LivingEntity em AABB do pet inflada em 15; predicado exige Mob cujo getTarget()==owner. Escolhe list.getFirst, não necessariamente o mais próximo. start chama setTarget e Brain.setMemoryWithExpiry(ATTACK_TARGET,target,200), depois super.start.

| Método | SHA-256 corpo |
|---|---|
| <init> | `83a6848ffb888b01c101cc71b7b6be9985a0cae5b36f02224ea859bc53542b12` |
| canUse()Z | `7581d29bd13cf4252e9ad6d1ccc2050c15cffe618073ecc4dc455f8395fae4a6` |
| lambda$canUse$0(LivingEntity,LivingEntity)Z | `fe3effe64746841668f1db94adb01c76cfb4b9a0288ab3c15e96c2e7f3e55381` |
| start()V | `72d9e5a36293d852b07f8e00f1ae8a9d36d8347a39a7040c43e93546abae51b3` |

## Targeting, custos e integração

AABB inflada em 15 não é esfera. O alvo está mirando o invocador, não necessariamente já causou dano. Memória expira após 200 ticks conforme Brain; duração efetiva depende do motor e prioridades. Sem mana, item ou cooldown explícito. Não é ataque, dano ou cast confirmado. Continuação delegada ao TargetGoal vanilla. Provider/host permanece autoridade; NO_MUTATION, hook mutador não verificado, QA físico não testado, perk não certificado.

## Validação

Publisher CF 9681347 SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; [replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251), ALSHANEX_51_NEXT, classes, métodos e bindings acima. Identidade física instalada não verificada.
