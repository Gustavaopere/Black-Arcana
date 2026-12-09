# Familiar Threat Avoidance

**✅ Contrato técnico estático certificado — produtor Alshanex e consumidor da engine identificados.**

## Identidade e ativação

Publisher 5.1, CF 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; Minecraft 1.21.1, NeoForge, Java 21. Identidade da cópia instalada não demonstrada. [Replay publisher 47972031659 / job 147160212135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47972031659/job/147160212135), ALSHANEX_51_NEXT / EVENT_METADATA / CONFIG.

Quatro variantes do mesmo mecanismo de IA, não quatro casts. Mixins declarados em alshanex_familiars.mixins.json (SHA-256 `d133984f4f5413364f8ea95b0143f5198c0c17e6522db7c4d2d4fae1abcebfe5`), required=true; injeção TAIL em registerGoals. Cada produtor instala AvoidEntityGoal com prioridade 0, velocidade normal 1.0 e próxima 1.2; não há filtro explícito de vínculo/tame, débito ou cooldown no produtor.

| Mixin | Mob que evita | Tipo evitado | Alcance nominal | SHA-256 classe |
|---|---|---|---:|---|
| ScareCreeperMixin | Creeper | MagePetEntity | 6 | 84226ad9cf03bcb071beda6ac84181c8ee73c02b4e6b241d86436d4466765733 |
| ScareEndermanMixin | EnderMan | ArchmagePetEntity | 10 | ddfdf045bfd47806a214f73cbe428e8edc38c660059523b9aa0755dac9c87f7a |
| ScareVexMixin | Vex | SummonerPetEntity | 10 | 9c2f7dc7f59f2c04263bcd7bd4194c9a45f7c63a46c856237fa54d3ff075a863 |
| ScareWitchMixin | Witch | SummonerPetEntity | 10 | eea68af459456438213d573e7d44fa66495860b4d528dbd4c935a4ef23477744 |

## Consumidor e integração

Métodos registerGoals(Lorg/spongepowered/asm/mixin/injection/callback/CallbackInfo;)V, Code SHA-256 comum `34e54e97ac44cf8a126078c8834c79a0525eb0878bebd345458e074b3bbc8b7e` (constantes simbólicas distintas); construtor AvoidEntityGoal @23, GoalSelector.addGoal @26. Não equivale a dano, teleporte, fear status ou imunidade. Seleção, filtros, caminho, continuação e atualização de velocidade foram recuperados do consumidor da engine abaixo. Não inferir execução bem-sucedida ou alcance efetivo apenas pelos argumentos. Distinto de [Enderman Teleport Suppression](enderman-teleport-suppression.md) e [Mage Thunderstrike](mage-thunderstrike.md).

NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Fechamento estático — consumidor AvoidEntityGoal

[Replay da engine 47978802747 / job 147182790653](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47978802747/job/147182790653) SUCCESS. Artefato de desenvolvimento gerado `neoforge-21.1.250.jar`, 22702884 bytes, SHA-256 `17c2f5423c91571c6a06ec45459fa23954f2d2ab0332af9d244fdb09719388e8`; não equivale ao binário transformado em jogo. AvoidEntityGoal classe `f58018429bb21a7bf18a00e7808850d317821e0f5568b6fe1c3eebc740a518b2`. Construtor (PathfinderMob,Class,float,double,double)V `d27418153993b9a7949780221045b00105c9354819def1f73b0431c15a357b1f` vincula predicado sempre true e EntitySelector.NO_CREATIVE_OR_SPECTATOR. Construtor completo `886a99724badf7696d8eb8aaaa9b68ebccb6f11061c758af14c45536853e6928` grava tipo, maxDist, velocidades e navegação; flag MOVE; TargetingConditions.forCombat().range(maxDist).selector(predicados combinados AND) @61–82.

canUse()Z `b3ff97be4987ffccb71186265c4460e0f328cf527c1bc4142d666b684d628fe9`: consulta classe evitada na AABB do mob inflada (R,3,R) @15–47, predicado inicial sempre true, escolhe nearest elegível via Level.getNearestEntity @50–82. Sem alvo, retorna false. Pede DefaultRandomPos.getPosAway(mob,16,7,target.position) @94–112; falha se nulo ou candidato mais perto da ameaça que o mob atual @113–154. Pede pathNav.createPath(x,y,z,0) @155–176, sucesso somente se Path não nulo. R=6 ou 10 conforme produtor. Não é raio fixo de fuga nem garantia de achar destino.

TargetingConditions classe `d79e4b02f442bfc84004ba5d67c93ff51f24ad84bb5ba8cbb4c8bc68b4634d2a`; forCombat `38936ff409ee7eb2800388ff5d77d79d4d4d96d92d716d8d058db049d2aa09c1` usa construtor true. test(LivingEntity,LivingEntity)Z `84c92dffa23ddac7170195c2e3b0a780b9ae0960e8aedc7c46822180a232fc9c`: exclui self, !canBeSeenByAnyone e seletor falso @0–37; com atacante não nulo em combate exige canAttack, canAttackType e não aliado @71–106. Se range>0, exige distância² ≤ max(2,R×V)², V=getVisibilityPercent se flag testInvisible, senão 1 @107–177. Se checkLineOfSight e atacante Mob, exige sensing.hasLineOfSight @178–209. Flags pertencem ao default da engine; Alshanex não chama ignoreLineOfSight nem ignoreInvisibilityTesting. Sem filtro próprio de owner, tame, dano ou cooldown. O contrato delimita os gates explícitos e suas condições, sem afirmar targeting efetivo de mods que alterem esses métodos.

| Método AvoidEntityGoal | Corpo SHA-256 | Comportamento |
|---|---|---|
| start()V | `049331ecec686dba71be4bea7b652213fc6a8d1e41e39826f524a9ca2bb783ff` | moveTo(path,1.0), retorno descartado |
| canContinueToUse()Z | `06c186d3881d715b90f0988687294d57831f5ddbd8c3a5a29b3f24bbb620542b` | !pathNav.isDone(), sem novo teste explícito de distância |
| tick()V | `754a340e3f7d6e201853fc2159b4c41c286b72c891b277ebf7cfc38d789b1d4d` | distância²<49 → speedModifier 1.2, caso contrário 1.0 |
| stop()V | `07cf27ac0ca30e22a781e7ce116f483f448d41e24b7200a6866eae563d71c639` | limpa toAvoid, sem estado próprio persistente |

Velocidades são modificadores da navegação, não blocos/tick. Prioridade 0 e flag MOVE não garantem vitória sobre outros goals. Não há efeito mágico status nem cast, mana ou débito de stack. Autoridade de movimento e seleção na engine; intervenção futura exigiria homologação de boundary. Reproduzir auditor docs/qa/alshanex_51_switcheroo.py --engine-only <artefato gerado> e publisher --verify; consultar ALSHANEX_51_ENGINE, class hashes e bindings. QA física não testada, NO_MUTATION.
