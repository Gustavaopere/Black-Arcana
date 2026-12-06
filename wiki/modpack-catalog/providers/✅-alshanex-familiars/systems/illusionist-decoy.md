# Illusionist Decoy

**Alshanex Familiars 5.1 · contrato técnico parcial.**

## Identidade, ativação e comportamento

registerGoals prioridade 2, intervalo 200 chamadas de canUse. canUse incrementa contador e exige >=200, HP <= máximo/2, canExecuteGoalsInHouse. canContinueToUse=false. start zera contador, anima, retorna no cliente; servidor solicita TRUE_INVISIBILITY e DAMAGE_RESISTANCE por 100 ticks, amp 0 e 5 respectivamente, flags false/false/true. Cria IllusionistDecoy(Level,pet), moveTo posição e yaw do pet e solicita addFreshEntity; boolean descartado.

## Custos, limites e integração

Não há mana/consumível explícito. Falta ciclo de vida, alvo, atributos, dano e descarte de IllusionistDecoy, mais consumidor de visibilidade do Iron’s. Não declarar invulnerabilidade absoluta nem duplicar efeito com passiva do dono.

`NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. O provider permanece autoridade.

## Evidência exata

Publisher CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; classe de goal SHA-256 `bd5144c21f068b5d85ca559e12c688ad87cb5cfd1597e48ebdacd3c0a545636b`; classe do pet SHA-256 `203cf5a066ebbb3c95eccc2d5ce1f7607e13dbdb9e36d8d583d325d5ea4f0c2e`. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), linhas ALSHANEX_51_NEXT.

| Método JVM | SHA-256 do corpo |
|---|---|
| `IllusionistPetEntity.registerGoals()V` | `47b78521ac070fcb4560c422f929baa05b962fa730cee1bba6b7734b72f64222` |
| `AlshanexFamiliarGoals$DecoyGoal.<init>(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;I)V` | `918a4ef8364361d9f63857ebb64a9f3b726e244b0d57d580446876856a2153f3` |
| `AlshanexFamiliarGoals$DecoyGoal.canUse()Z` | `990ee205742a7770cb623549397693d86ba514c656cc30411c083c395509b3a0` |
| `AlshanexFamiliarGoals$DecoyGoal.canContinueToUse()Z` | `42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e` |
| `AlshanexFamiliarGoals$DecoyGoal.start()V` | `5d028ce4467024477eba03192448060a24adb6ae4e7d492f739a6d4b1ef7249f` |

Identidade física instalada não verificada.
