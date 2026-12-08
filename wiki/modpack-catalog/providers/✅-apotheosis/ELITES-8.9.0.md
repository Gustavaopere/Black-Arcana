# Apotheosis 8.9.0 — Elites e equipamentos Pinnacle

## Proveniência

[Apotheosis 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/7dd7cec26830074f1745529eb8f1f533092733d0), [diff](https://github.com/Shadows-of-Fire/Apotheosis/compare/e825cd9dcb9a6fff5e163659812ff32390e343a6...7dd7cec26830074f1745529eb8f1f533092733d0), JAR previamente observado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`; [identidade](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). 4/4 JSONs recuperados na release, blobs idênticos aos da [prova histórica](ELITES-8.8.0.md). Elite, EliteRegistry, BasicBossData, SupportingEntity, SpawnCondition, ApothMobEvents e AffixData não alterados no diff. Placebo 9.9.4 mantém GearSet, GearSetRegistry, WeightedItemStack e RandomAttributeModifier; AA 2.11.0 mantém arrow damage e potion Wither; mudanças de sync/atributos e caps descritas em [GEMS-CORE-8.9.0.md](GEMS-CORE-8.9.0.md). O ramo solar de AdventureEvents permanece. Invader muda fallback de cursed quando rules nulo, não altera Elite. Modlist publicada ainda 8.8.0. Sem releitura binária.

| Perfil | Blob atual = histórico |
|---|---|
| [craig](elites/craig.md) | `23fb1ca67a491f97be1c7a4f292c50f28b34bc01` |
| [honeyed_archer](elites/honeyed_archer.md) | `4002ecd4e8a1b6aa0ce73c5bb3770da9b62d0913` |
| [undead_knight](elites/undead_knight.md) | `679c0c7df4d6e51b2885449129942f604512f071` |
| [withering_archer](elites/withering_archer.md) | `748c4428087a9f363675f07564196500f1cf9535` |

## Delta material: gear sets Pinnacle

Os nove recursos abaixo foram recuperados da revisão fixada em src/generated/resources/data/apotheosis/gear_sets/pinnacle/. Os outros recursos dos tiers Frontier, Ascent e Summit do dossiê anterior não mudam. Tags são predicados de seleção de GearSet, não tags vanilla; peso efetivo max(0,w+(int)(luck*q)). Não confundir com arredondamento do peso de Elite. Seleção por slot ponderada, não garantir uma opção nem uso ativo de cada item.

| Caminho relativo | Blob atual | Tag | Weight/quality | Condição | Mão principal (peso) |
|---|---|---|---|---|---|
| enchanted_netherite | d7692213714bd8cc3c232af15d824bfd46de1c13 | pinnacle_melee | 100/5 | nenhuma | espada Sharpness 15 (10), Looting 15 (5); machado Sharpness 15 (10), Efficiency 15 (3); picareta e pá, cada: Fortune 15 (10), Efficiency 15 (5), Unbreaking 15 (3) |
| apothic/enchanted_netherite | 7db9baaacb4b1dbdc047532c758d7282c794fd64 | pinnacle_melee | 40/5 | apothic_enchanting | espada Scavenger 10 (6), machado Scavenger 10 (4), picareta Boon of the Earth 10 (6) |
| spawners/enchanted_netherite | 1f37df80bcc4e70d588244f9ca7abc99e57e9766 | pinnacle_melee | 20/5 | apothic_spawners | espada Capturing 10 (6), machado Capturing 10 (4) |
| enchanted_yeti | d1b96db6d4e5e9281ba8a802818e85868af90af2 | pinnacle_melee | 35/5 | twilightforest | opções netherite como acima, mais giant sword Sharpness 15 (4), glass sword Sharpness 15 (2), giant pickaxe Fortune 15 (4) |
| apothic/enchanted_yeti | d83ff71d57151f7dcb74b236f41b5b69a36e9e13 | pinnacle_melee | 14/5 | twilightforest + apothic_enchanting | opções AE netherite, mais giant sword Scavenger 10 (4), giant pickaxe Boon 10 (4) |
| spawners/enchanted_yeti | 9c5c81858a29880317e631d09ff023c49d2b88b9 | pinnacle_melee | 7/5 | twilightforest + apothic_spawners | opções Capturing netherite, mais giant sword Capturing 10 (4) |
| ranged/enchanted_netherite | 364c3128ac4438df88851e1e18be9f786bd48f62 | pinnacle_ranged | 100/5 | nenhuma | bow Power 15 (10); crossbow Power 15 (8), Piercing 15 (8), Unbreaking 15 (3) |
| ranged/apothic/enchanted_netherite | 346c5bcf687e9a2d13a5629b58f068dd4184937f | pinnacle_ranged | 40/5 | apothic_enchanting | crossbow Crescendo 10 (10) |
| ranged/enchanted_yeti | 673170655dfb21ec2f2819e28166bdfe8083f6b3 | pinnacle_ranged | 35/5 | twilightforest | triple/ender/seeker/ice bow Power 15 (2 cada) |

Todos os sets usam armadura netherite ou Yeti conforme nome e preservam durability_bonus 0.8 nos stacks buffados. Armadura: botas Protection 10/Feather Falling 15/Thorns 15 pesos 10/4/2; chest Protection 10/Thorns 15 pesos 10/3, variantes AE acrescentam Icy Thorns 15 peso 4; helmet Protection 10/Respiration 15/Thorns 15 pesos 10/3/2; leggings Protection 10/Thorns 15 pesos 10/3. Mão secundária melee vanilla/spawners escudo (peso 10, sem bônus de durabilidade declarado); AE Shield Bash 15 ou Reflective Defenses 15 (5 cada, durability_bonus 0.8); Yeti usa knightmetal_shield. Ranged não declara offhands. As opções são valores iniciais, antes da etapa de encantamento adicional/afixo do perfil. Não equivalem a dano garantido. Para luck=0 e presença de AE e Spawners mas ausência de Twilight, pesos melee 100/40/20, ranged 100/40; não extrapolar à configuração efetivamente carregada. No set ranged base bow:crossbow=10:19; com o set AE a chance total depende da escolha do set. Twilight não consta na modlist consultada; manter componentes condicionais, sem certificar a IA externa.

## Consumidores externos novos no pool

[AE 1.6.4, fonte fixada](https://github.com/Shadows-of-Fire/Apothic-Enchanting/tree/3df39de4a564941b5b8856745467682ae8974e16). Os seis JSONs em src/generated/resources/data/apothic_enchanting/enchantment foram recuperados: boon_of_the_earth e76f7a124c2d1dbff083ba0cda5d1d5b1e617b10; crescendo_of_bolts 39b0de830f1a3b173e345fb82821e046eade9a5f; icy_thorns e25a815179d632ebea719c6b4248523a0d6ec54c; reflective_defenses 541067acc851c9c6151d91c117744742a9b32e04; scavenger 1c58cd18b4a7c61add1c07663091e2ef1092c6ed; shield_bash 1f4486168437546c8505966c087785e0291afd2b.

- Scavenger: ApothEnchEvents.drops LOW exige source.entity Player no servidor; calcula chance 0.025*L via EXTRA_LOOT_ROLL, rola <= e invoca loot table adicional. Mob Elite não satisfaz esse gate como killer; item recuperado pelo jogador pode fazê-lo.
- BoonComponent.provideBenefits: BlockDropsEvent exige breaker e ferramenta não vazia, primeiro tag compatível de cada componente; chance 0.015*L deepslate ou 0.01*L stone/netherrack. Usa loot table e contexto ferramenta/posição/bloco, encerra primeira correspondência. Cabra equipada não ganha IA de mineração.
- Reflective Defenses: ApothEnchEvents.block LOWEST, shield em uso, highestLevel, chance 0.15+0.10*(L−1), ratio 0.15*L; exige directEntity LivingEntity para hurt indirectMagic(user,user) e solicita desgaste 10. Não confundir com defesa passiva de escudo no slot. L=15 implica chance nominal 1.55 e ratio 2.25, sem clamp explícito nesse listener. Shield Bash: efeito minecraft:damage +3.5*L e post_attack damage_item clamp(20−2*(L−1),1,1024), slot mainhand, não escudo passivamente equipado na mão secundária.
- Icy Thorns: minecraft:post_attack, enchanted victim, affected attacker; chance 0.5*L, Slowness min_duration 10/max_duration 20, min_amplifier 0/max_amplifier clamp(2*L,1,4). Não confundir com dano de gelo. Valor efetivo depende do nível consultado, não cap de mesa.
- CrescendoHooks.prepareCrescendoShots é chamado no retorno true de tryLoadProjectiles servidor, guarda int do valor CRESCENDO e cópia dos projectiles; reloadFromCrescendoCharge é injetado no retorno ordinal 0 de CrossbowItem.use para Player em ServerLevel; restaura carga, decrementa/removendo componentes no último, markGeneratedArrows torna AbstractArrow CREATIVE_ONLY quando contador existe. Não inferir uso ativo por esqueleto, nem duplicar projéteis manualmente.
- Apothic Spawners 1.4.0: [fonte fixada](https://github.com/Shadows-of-Fire/Apothic-Spawners/tree/fa52d69e86817a377116b669383703f8b6838f8a), gradle.properties confirma versão. Capturing JSON d51d9efad944d6a39210a2d2e48991bd7283cc53; ASEvents.java 7cfed268d959b4717419fdb47af025e05a93f064. handleCapturing(LivingDropsEvent) exige killer LivingEntity, highestLevel na arma, vítima fora de BLACKLISTED_FROM_SPAWNERS; rand.nextFloat()<L*ASConfig.capturingDropChance, default .005, faixa .001–1; exige spawn egg existente, adiciona ItemEntity aos drops. L=10 nominal 5% no default, não exige Player, não garantir morte ou drop em outro contexto. A release física anterior consta no dossiê de drift; não declarar equivalência binária do commit.

Níveis declarados acima dos max_level do JSON de encantamento são componentes iniciais observados do gear set; não presumir clamp de mesa no caminho do consumidor. Este dossiê certifica o perfil de transformação, a seleção e a fronteira de efeitos do equipamento, não toda IA nativa ou catálogo integral dos mods terceiros. Sem hooks mutadores, NO_MUTATION / NOT_VERIFIED / NOT_TESTED, grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY.
