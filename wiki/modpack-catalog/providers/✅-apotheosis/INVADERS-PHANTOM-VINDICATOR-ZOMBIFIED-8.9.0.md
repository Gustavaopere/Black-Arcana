# Invaders — Phantom, Vindicator e Zombified Piglin (8.9.0)

Três JSONs stock 8.9.0 relidos na [release oficial](https://github.com/Shadows-of-Fire/Apotheosis/tree/7dd7cec26830074f1745529eb8f1f533092733d0), invariantes por blob entre releases conforme [inventário diferencial](INVADERS-8.9.0.md): the_end/phantom c6dc71c13a540196460f7a87745cf5ec65799e6c; overworld/vindicator d550c460df9527551210f2b23c75f57397275f7f; the_nether/zombified_piglin be03b59590b56ff7c63d815b9bb0f9b6dab8a744. Invader.java 0ec3e90b6d59db937c62139c388231cecf41ea66, createBoss/initBoss. [Identidade física prévia](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md); modlist 333c985699cd54cf0a7b622ff4d531f144507d73 e dossiê #030 ea82780c430d257ca4f9e331d5ddd4e491516f2c ainda declaram 8.8.0. Não inferir versão efetivamente instalada.

Host decompilado por terceiro, Minecraft 1.21.1, não fonte oficial Mojang nem JAR físico; revisão 414d16968de22d168f6b636a9e8d1f80401161d7. [Patches NeoForge](https://github.com/neoforged/NeoForge/tree/327897179428559b4dd7fd29ef3f9f83aa40452f), nomes Mojmap. [Geração/loot](INVADERS-RANGED-8.9.0.md), [melee/gear](INVADERS-MELEE-CASTERS-8.9.0.md), [atributos](ROYALTY-8.9.0.md), [Pinnacle](ELITES-8.9.0.md).

| Fonte | Blob |
|---|---|
| [entity/mob/PhantomEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/PhantomEntity.java) | e2f006b17124a831e2f30471338cd1d3f9e92cfc |
| [entity/mob/FlyingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/FlyingEntity.java) | 82b1e2d1098a97013355e705178982f4ce43630c |
| [entity/attribute/DefaultAttributeRegistry.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/DefaultAttributeRegistry.java) | df877733fe34b569aedbf3d3197da07c6ce11f47 |
| [entity/data/DataTracker.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/data/DataTracker.java) | df01fa0aa45025000ab890d1fbfe1efab110822d |
| [entity/mob/VindicatorEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/VindicatorEntity.java) | b55d465597f7c860d265825a6e5647f3abd9c7f0 |
| [entity/mob/IllagerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/IllagerEntity.java) | 9cafdc95afbdbfd2e10ebbe670fcddb00495e315 |
| [entity/ai/goal/ActiveTargetGoal.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/ai/goal/ActiveTargetGoal.java) | f16f0c2c2a9ffd2840d76b8a3011c47f20b50cef |
| [entity/mob/ZombifiedPiglinEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/ZombifiedPiglinEntity.java) | 0411b4ef821a66dd1d5cd2190a731ffbd3b4f2ea |
| [entity/mob/ZombieEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/ZombieEntity.java) | 8293c016b5a3a0eca7b060c0f53dfbc523c8055c |
| [entity/mob/Angerable.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/Angerable.java) | 663ccd38066317b4e5e15ef779583d3914cdc735 |
| [entity/mob/MobEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/MobEntity.java) | f139ac5281d9d07518d9374bab88022f2276ccb1 |
| NeoForge Zombie.java.patch | 01af2edaa6779ffc5014ac060cf477effedfc0e8 |
| NeoForge SynchedEntityData.java.patch | 2e15f885e1da1a6c4c8fe8d650be573b059b7d62 |

Outras fontes pinadas relidas: EntityAttributes.java, HostileEntity.java, LivingEntity.java, Goal.java, TargetPredicate.java e Mob.java.patch. Reprodução: git rev-parse REV:PATH, comparar JSONs, reler os métodos citados nas fichas e confrontar patches. Diretório monster da revisão NeoForge não contém Phantom, Vindicator ou ZombifiedPiglin patches individuais; Mob.java modifica setTarget via LivingChangeTargetEvent; SynchedEntityData muda logging de defineId, não gate de set. Sem novo hash de JAR, QA física, configuração/datapack carregado, mixins concorrentes ou paridade binária nova.

- [Phantom The End](invaders/phantom-the-end.md): Swoop, dano vivo, tamanho rastreado e controle de voo.
- [Vindicator Overworld](invaders/vindicator-overworld.md): Melee, targeting por classe, Johnny e raid.
- [Zombified Piglin The Nether](invaders/zombified-piglin-the-nether.md): Melee, raiva, propagação, conversão e persistência.

Tabelas individuais stock por raridade preservadas. Fire Resistance solicitada, gear e loot delimitados nos dossiês comuns. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Fail-closed.
