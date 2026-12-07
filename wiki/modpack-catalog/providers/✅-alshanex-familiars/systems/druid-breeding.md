# Druid Breeding

**✅ Contrato técnico estático — Alshanex Familiars 5.1.**

## Identidade, ativação e comportamento

registerGoals prioridade 8; MOVE/LOOK. canUse rejeita alvo já guardado, movimento desabilitado ou casa proibida; busca Animal em AABB própria expandida 10, predicado canFallInLove, !isPanicking, !isBaby, age==0, tipo fora de DRUID_CANNOT_BREED; min por distanceTo. canContinueToUse exige alvo vivo, canFallInLove, casa permitida. start solicita navegação speed 1. tick, se distância <2, ajusta olhar 10/10 e verifica canFallInLove e age==0 antes de setInLove; fora dessa distância repete navegação. stop limpa referência. Não cria filhote diretamente, efeito depende da reprodução vanilla.

## Custos, limites e integração

Sem mana, comida do inventário ou cooldown explícito. Tag stock e argumento Player resolvidos no fechamento abaixo. Não inferir autoria do filhote, XP ou Mastery.

`NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. O provider permanece autoridade.

## Evidência exata

Publisher CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; classe de goal SHA-256 `fb1b32897f87ecb143467813cdbf26cbf8fcd8ba755181668237bea84eb2cd23`; classe do pet SHA-256 `b2b5135d86b37abe7450286685c1ed2020f5a30f47e34cd603e20b4971e12302`. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), linhas ALSHANEX_51_NEXT.

| Método JVM | SHA-256 do corpo |
|---|---|
| `DruidPetEntity.registerGoals()V` | `f17a38318473f4d6f4e39fde668dc5693bb8e12f7cc2f1a718eac2e17bd40f2e` |
| `AlshanexFamiliarGoals$CustomBreedGoal.<init>(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;)V` | `9f1a57dcbdbb733971214952219b6cc20419be07b9fbc92226d0c1f1b4124a00` |
| `AlshanexFamiliarGoals$CustomBreedGoal.canUse()Z` | `4ea7209a7ce5456fc95dce3a86e56af811a1775ab0a38b64c9ea803c21e32320` |
| `AlshanexFamiliarGoals$CustomBreedGoal.canContinueToUse()Z` | `e093c49beb315ffb6e3c177fd33063150d8a55b95458e330a250e4920d9eac8a` |
| `AlshanexFamiliarGoals$CustomBreedGoal.start()V` | `a939c4031c0c805edd1ca324fa7065901ed75c4246767d94f88cd3203faf1660` |
| `AlshanexFamiliarGoals$CustomBreedGoal.tick()V` | `98a1aed28d595383a05a8d949e1b3b7589a455c5237a40bd4230c9b2b2477b95` |
| `AlshanexFamiliarGoals$CustomBreedGoal.stop()V` | `d81642081cd1e942ed477ea5bcf174db938ab2164866f2b8cc8fe36a2d3328b6` |
| `AlshanexFamiliarGoals$CustomBreedGoal.lambda$canUse$0(Lnet/minecraft/world/entity/animal/Animal;)Z` | `f9e178ca10393493aefae22a05a53e1b64ddf03b797bd3bb07e3a93674093fcd` |

Identidade física instalada não verificada.

## Fechamento estático — publisher 5.1

Recurso `data/alshanex_familiars/tags/entity_type/druid_cannot_breed.json`, SHA-256 `8e3500850dc06738085bc32a28367a66884b415b04cad6ad3e2e9e9d2e75cd6a`, `replace=false`, `values=[]`: não há exclusões stock nessa tag, mas datapacks podem adicionar. `CustomBreedGoal.tick()V` @65–70 carrega o Animal, @69 `aconst_null`, @70 `Animal.setInLove(Player)`; o argumento Player é explicitamente null, não owner nem caster. O provider solicita estado de reprodução, sem criar filhote diretamente; resultado e cooldown vanilla permanecem autoridade do Animal. Não creditar experiência ou Mastery a um jogador por presunção.

[Replay SHA-exato 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success. Reproduzir com `python3 docs/qa/alshanex_51_switcheroo.py --alshanex <publisher-5.1.jar> --irons <publisher-3.16.4.jar> --familiarslib <publisher-2.1.jar> --verify`; consultar `ALSHANEX_51_NEXT`, `ALSHANEX_51_RESOURCE` e `ALSHANEX_51_EVENT_METADATA`. Versão Minecraft 1.21.1, NeoForge, Java 21; modlist declarada, hash físico instalado não demonstrado. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
