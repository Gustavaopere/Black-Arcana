# Familiar Threat Avoidance

**⚠️ Contrato parcial — produtor comprovado; consumidor vanilla pendente.**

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

Métodos registerGoals(Lorg/spongepowered/asm/mixin/injection/callback/CallbackInfo;)V, Code SHA-256 comum `34e54e97ac44cf8a126078c8834c79a0525eb0878bebd345458e074b3bbc8b7e` (constantes simbólicas distintas); construtor AvoidEntityGoal @23, GoalSelector.addGoal @26. Não equivale a dano, teleporte, fear status ou imunidade. Seleção, filtros efetivos, caminho, continuação e atualização de velocidade dependem do consumidor vanilla. Replay delimitado de AvoidEntityGoal e TargetingConditions adicionado ao auditor existente. Não inferir execução bem-sucedida ou alcance efetivo apenas pelos argumentos. Distinto de [Enderman Teleport Suppression](enderman-teleport-suppression.md) e [Mage Thunderstrike](mage-thunderstrike.md).

NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
