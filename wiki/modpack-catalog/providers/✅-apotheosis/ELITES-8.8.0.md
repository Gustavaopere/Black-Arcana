# Apotheosis 8.8.0 — Elites stock

**⚠️ Contrato compartilhado parcial.** Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. [Modlist #030](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/main/PROJECT-INSTRUCTIONS/modlist/modlist.md) blob 333c985699cd54cf0a7b622ff4d531f144507d73 mantém 8.8.0 e #034 AA 2.10.1. Fonte pinada e825cd9dcb9a6fff5e163659812ff32390e343a6; sem releitura física.

## Universo

Árvore Git recursiva não truncada e EliteProvider.generate: quatro perfis stock, quatro JSONs. Montarias, passageiros e suporte são componentes, não novos objetos. Recorte 128→132, 119 certificados, 13 parciais; não fecha provider. Invaders ainda fora do recorte.

| Perfil | Recurso | SHA-1 blob |
|---|---|---|
| [Craig](elites/craig.md) | [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/overworld/craig.json) | `23fb1ca67a491f97be1c7a4f292c50f28b34bc01` |
| [Honeyed Archer](elites/honeyed_archer.md) | [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/overworld/honeyed_archer.json) | `4002ecd4e8a1b6aa0ce73c5bb3770da9b62d0913` |
| [Undead Knight](elites/undead_knight.md) | [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/overworld/undead_knight.json) | `679c0c7df4d6e51b2885449129942f604512f071` |
| [Withering Archer](elites/withering_archer.md) | [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/the_nether/withering_archer.json) | `748c4428087a9f363675f07564196500f1cf9535` |

## Cadeia causal

ApothMobEvents.finalizeMobSpawns(FinalizeSpawnEvent):void LOW retorna se cancelado, spawn cancelado ou sem jogador próximo (raio -1). Invader bem-sucedido interrompe; Augmentations precede Elite. trySpawnElite(FinalizeSpawnEvent,Mob,GenContext,Player):boolean sorteia com EliteRegistry.getRandomItem(GenContext,Entity), Constraints.eval e IEntityMatch; set vazio/null aceita todos. Após seleção, BasicBossData.canSpawn testa condições; falha não re-sorteia. Sucesso exige nextFloat <= chance; grava ID string apoth.miniboss e UUID apoth.miniboss.player. finalize default false cancela evento de finalização; não confundir com cancelamento do spawn. SpawnCondition.checkAll usa AND; NEEDS_SURFACE exige y >= height(MOTION_BLOCKING_NO_LEAVES,x,z).

delayedEliteMobs(EntityJoinLevelEvent):void LOWEST, servidor, Mob; requer ambas chaves, busca UUID e fallback jogador próximo (-1); sem jogador/perfil não transforma, exceções registradas. Elite.transformMiniboss(ServerLevelAccessor,Mob,GenContext):void carrega passageiros NBT, posiciona, solicita inserção e startRiding(mob,true); initElite, readAdditionalSaveData, montaria e suporte. Não verifica retorno de inserção/montagem. Elite.initElite(Mob,GenContext):void altera apoth.miniboss para boolean true, não remove PLAYER_KEY; rola efeitos <= chance com duração Integer.MAX_VALUE (6000 para Creeper), aplica RandomAttributeModifier com ID derivado do registry e índice; nome, gear set, AffixData.applyTo, encantamento secundário dos demais slots não vazios com nextFloat < enchantChance, vida ajustada ao máximo, bonus loot. BasicBossData.applyGearSet sorteia por RNG/luck e tier; createMount posiciona centro X/Z do bloco e chama startRiding antes da inserção. SupportingEntity.create(Level,double,double,double):Mob cria, load NBT, offsets default zero. Suporte em mob.x+0.5, mob.y, mob.z+0.5. Sem cast ativo, mana ou cooldown próprio; UUID é contexto, não owner de dano comprovado.

## Evidências

| Fonte | Blob SHA-1 |
|---|---|
| [mobs/types/Elite.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/types/Elite.java) | `d78d5a47304854c3b4509fb11ff63304deac2bb8` |
| [mobs/registries/EliteRegistry.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/registries/EliteRegistry.java) | `713cd155387016e6434c65ca84c6647f76d826c0` |
| [data/EliteProvider.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/data/EliteProvider.java) | `d11675bb7d17c20ab98022c4af424b0564364861` |
| [mobs/ApothMobEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/ApothMobEvents.java) | `576ba6bdf49e67dfabd974f01d5e33113eb32e97` |
| [mobs/util/BasicBossData.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/util/BasicBossData.java) | `35186df00f9012f3cda32b8d241516594e671d82` |
| [mobs/util/SpawnCondition.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/util/SpawnCondition.java) | `745a0d35662775b3e8b9597119556d09e87ee07b` |
| [mobs/util/SurfaceType.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/util/SurfaceType.java) | `01c4bbb4ed06d3a99173359ae3c420edf1b3d96d` |
| [mobs/util/SupportingEntity.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/util/SupportingEntity.java) | `70ee7862f80ec39247652de9053c702370f0d37c` |

Reprodução: recuperar revisão e blobs, confrontar EliteProvider.generate com JSONs, seguir finalizeMobSpawns→trySpawnElite→delayedEliteMobs→transformMiniboss/initElite. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; NO_MUTATION; NOT_VERIFIED; NOT_TESTED. Consumidores host, Placebo e AA ainda pendentes; sem certificar nenhum perfil.
