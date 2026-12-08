# Illusionist Decoy

**Alshanex Familiars 5.1 · contrato técnico estático certificado.**

## Identidade, ativação e comportamento

registerGoals prioridade 2, intervalo 200 chamadas de canUse. canUse incrementa contador e exige >=200, HP <= máximo/2, canExecuteGoalsInHouse. canContinueToUse=false. start zera contador, anima, retorna no cliente; servidor solicita TRUE_INVISIBILITY e DAMAGE_RESISTANCE por 100 ticks, amp 0 e 5 respectivamente, flags false/false/true. Cria IllusionistDecoy(Level,pet), moveTo posição e yaw do pet e solicita addFreshEntity; boolean descartado.

## Custos, limites e integração

Não há mana/consumível explícito. Ciclo de vida, alvo e dano recuperados abaixo. Atributos do registro e consumidor de visibilidade do Iron’s vinculados abaixo. Não declarar invulnerabilidade absoluta nem duplicar efeito com passiva do dono.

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

## Consumidor IllusionistDecoy — replay 47891099803 / job 146881264135

`tick()V` (SHA-256 `45a3444ef0e87b3e90f5255b18326f6a6c4147c6941aef964b427113bc7bba00`): no servidor a cada age%10, se owner resolvido, consulta Mob em AABB inflada 10, exclui owner e AbstractSpellCastingPet e seta target para decoy. Descarta após age>200; incrementa age. Owner cache e UUID resolvido pelo ServerLevel; persistência Age, Owner, HatColor. `hurt(DamageSource,F)Z` (SHA-256 `0ea3b3fd728e4a77e284737cc06788e734094078cdff14e87e22fea838b14d85`): no servidor e owner resolvido, consulta entidades em raio 4, exclui owner e outros IllusionistDecoy, exige distância²<16 e LOS desde ponto obtido por raycast vertical 2, Fluid.NONE. Dano solicitado = (1−distância²/16)×10×((owner.maxHP−owner.HP)/2), sem clamp observado, zero se HP cheio; DamageSources.applyDamage com fonte FIREBALL e owner do decoy. Se SPELL_GREIFING, cria Explosion radius 2, fire=true, DESTROY; publica ExplosionEvent.Start e somente se não cancelado explode/finalize(false). O dano direto precede este gate de explosão. Partículas/som e discard; delega retorno a super.hurt. Não garantir dano final, kill ou aprovação de spawn. [Replay exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135). Registro de atributos confirmado no complemento abaixo; NO_MUTATION.

## Identidade registrada e consumidor compartilhado

`EntityRegistry.<clinit>()V` (corpo SHA-256 `c15ffc8df41bdfb8f12ef20d1225563cb5857f2b3132e6043437339a1123e1a3`), @251–261: registra `decoy` e guarda `DECOY`. `IllusionistDecoy.<init>(Level,LivingEntity)` (corpo `41f90539778c2485c2275bef7a230314b74ad9806db5fd173a23c5b05afe27f4`) resolve esse EntityType, delega ao construtor `(EntityType,Level)` (corpo `e39417111a3aecf7dc0fd474c052606fbaa85158ededeb303a19b349851c0367`), que chama `LivingEntity.<init>`, e seta owner. O efeito TRUE_INVISIBILITY solicitado sobre o pet utiliza o mesmo consumidor Iron’s 3.16.4 documentado em [Invisibility Curio](../items/invisibility-curio.md) e [Illusionist Owner Invisibility](illusionist-owner-invisibility.md); não é invisibilidade absoluta nem efeito sobre o clone. Evidência de registry/construtor: [replay exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135). Atributos básicos comprovados no complemento abaixo.

## Factory e ligação dos atributos — replay 47897813014

`EntityRegistry.lambda$static$14()` corpo SHA-256 `dec26eeb1d6c7533235e4907a2c379153044ac15694c1b9ee83dfefb388055ac`: MISC, sized(0,6f,0,6f), clientTrackingRange(64). `CommonSetup.onAttributeCreate` corpo `f0aefc308a712dec1cea4cb11a5548ba4e9644471fb1b6051c825a6c0b5ec4cb` @272–288 vincula DECOY a AbstractSpellCastingPet.prepareAttributes. Valores do método da biblioteca comprovados no complemento abaixo; tracking não é alcance de ataque. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251).

## Atributos do clone — replay 47916229905

FamiliarsLib 2.1, `AbstractSpellCastingPet.prepareAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;` classe SHA-256 `cd6e50db1ec21d2f519336d89a644ddefefa2c45eb5f0386c02b9f7a44eebc57`, corpo `30f557e6dff73635591140fbd1c6982539ab55450c2758897d386e00880aefae`. Parte de LivingEntity.createLivingAttributes e adiciona ATTACK_DAMAGE=3 (@3–9), ATTACK_KNOCKBACK=0 (@12–16), MAX_HEALTH=50 (@19–25), FOLLOW_RANGE=24 (@28–34), MOVEMENT_SPEED=0,25 (@37–43). São bases do registro, não valores vivos nem a fórmula de dano da explosão. O vínculo DECOY em CommonSetup está comprovado acima. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47916229905/job/146966757200). Sem hook mutador ou QA físico; contrato estático limitado às mecânicas nativas documentadas.
