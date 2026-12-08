# Necromancer Undead Chaos

**✅ Contrato técnico estático — Alshanex Familiars 5.1.**

## Identidade, ativação e comportamento

registerGoals prioridade 2, supplier getSummoner, range 10, intervalo 100 chamadas de canUse. canUse exige owner resolvido, casa permitida, incrementa contador e testa >=100; start zera e anima, servidor consulta duas listas em AABB própria inflada 10. Predicado de undead exclui pet/dono e exige EntityTypeTags.UNDEAD, fora de NECROMANCER_BLACKLIST; lista de alvos exclui pet/dono e isAlliedTo. Para cada undead Mob, se IMagicSummon, exige summoner não nulo e distinto de owner e pet; demais Mob prosseguem. selectTarget copia lista, remove próprio Mob, escolhe índice Random.nextInt(size), chama setTarget se não vazia. canContinueToUse=false.

## Custos, limites e integração

Sem custo explícito, não é dano direto, não garante ataque aceito. Conteúdo stock da blacklist demonstrado no fechamento; intervalo de avaliação não equivale a ticks de mundo.

`NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. O provider permanece autoridade.

## Evidência exata

Publisher CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; classe de goal SHA-256 `32efac481af06c588dec4ed5a3fa9df5188ffa264a8b2cca0ec1382b76cb5e15`; classe do pet SHA-256 `7dda952d7bd05bedfc5ea0d27691542f609d82e87618052603d0a5361e6728b8`. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), linhas ALSHANEX_51_NEXT.

| Método JVM | SHA-256 do corpo |
|---|---|
| `NecromancerPetEntity.registerGoals()V` | `0032abad776ef558a50e9162020b11cfc2bd093d42c18f2dec38110229a01cc1` |
| `AlshanexFamiliarGoals$UndeadChaosGoal.<init>(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Ljava/util/function/Supplier;DI)V` | `9d76cadab4bb8cec76b38ec53eb36a7b22c68982e8aeab3b996a926edba301f0` |
| `AlshanexFamiliarGoals$UndeadChaosGoal.canUse()Z` | `50c1ef3f6ec4afb117c593e66b3a9f0a142eb4c4249ec49f1a73d15789d4aaff` |
| `AlshanexFamiliarGoals$UndeadChaosGoal.canContinueToUse()Z` | `42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e` |
| `AlshanexFamiliarGoals$UndeadChaosGoal.start()V` | `9a483539da15fd7243ff3f3a7b9e16d12a31876f9b86e71b404732cc2614f0b5` |
| `AlshanexFamiliarGoals$UndeadChaosGoal.selectTarget(Ljava/util/List;Lnet/minecraft/world/entity/Mob;)V` | `fe593e82d2db3390e401bb2af06abda3941375e8013aaea7c844c48f82324f47` |
| `AlshanexFamiliarGoals$UndeadChaosGoal.lambda$start$1(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/LivingEntity;)Z` | `7dafb7c0f69018676c6ad8d87e3ab4534516a84f3d5cb6f908588913118fa300` |
| `AlshanexFamiliarGoals$UndeadChaosGoal.lambda$start$0(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/LivingEntity;)Z` | `e1e4c9b51cc992ca034e4114ec5497ad62c772b3b95b686b24e1d226406908ed` |

Identidade física instalada não verificada.

## Fechamento estático — publisher 5.1

Recurso `data/alshanex_familiars/tags/entity_type/necromancer_ability_blacklist.json`, SHA-256 `14efe4c676d22af64a1ba9816f8a127a6d56ae62570a0ddd177847f39056a82e`, `replace=false`: `minecraft:wither`, `#c:bosses` e IDs opcionais `cataclysm:ancient_remnant`, `ancient_ancient_remnant`, `modern_remnant`, `aptrgangr`, `maledictus`, `wadjet`, `kobolediator` (todos namespace cataclysm, required=false). A tag efetiva pode mudar por datapack. O contador de 100 mede chamadas de canUse que alcançam a atualização; não converter para cooldown de parede. Efeito é redirecionamento de target, não dano causado pelo familiar nem garantia de ataque subsequente; integração deve distinguir target solicitado de hit aceito.

[Replay SHA-exato 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success. Reproduzir com `python3 docs/qa/alshanex_51_switcheroo.py --alshanex <publisher-5.1.jar> --irons <publisher-3.16.4.jar> --familiarslib <publisher-2.1.jar> --verify`; consultar `ALSHANEX_51_NEXT`, `ALSHANEX_51_RESOURCE` e `ALSHANEX_51_EVENT_METADATA`. Versão Minecraft 1.21.1, NeoForge, Java 21; modlist declarada, hash físico instalado não demonstrado. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
