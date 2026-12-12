# Evidência residual — recorte provisório

55 fichas retidas após 255 certificados, sem alterar denominadores ou certificar exclusões. Auditoria exclusivamente estática, leitura de JAR publicado com SHA-256 histórico quando disponível. Três ports com hashes previamente comprovados; Supplementaries 4.1.4 CF 9724360 e Amendments 2.3.5 CF 10047749 identificados em releases NeoForge 1.21.1; hashes dessas duas dependências ainda a calcular. Sem paridade local assumida.

- `candle-holder-arcana.md`
- `double-skull-quanta.md`
- `invader-alexscaves-brainiac.md`
- `invader-alexscaves-caniac.md`
- `invader-alexscaves-corrodent.md`
- `invader-alexscaves-deep-one-knight.md`
- `invader-alexscaves-deep-one-mage.md`
- `invader-alexscaves-deep-one.md`
- `invader-alexscaves-ferrouslime.md`
- `invader-alexscaves-gammaroach.md`
- `invader-alexscaves-gossamer.md`
- `invader-alexscaves-grottoceratops.md`
- `invader-alexscaves-gummy-bear.md`
- `invader-alexscaves-licowitch.md`
- `invader-alexscaves-magnetron.md`
- `invader-alexscaves-teletor.md`
- `invader-alexscaves-tremorsaurus.md`
- `invader-alexscaves-underzealot.md`
- `invader-alexscaves-vallumraptor.md`
- `invader-alexscaves-watcher.md`
- `invader-alexsmobs-bunfungus.md`
- `invader-alexsmobs-cosmaw.md`
- `invader-alexsmobs-crimson-mosquito.md`
- `invader-alexsmobs-dropbear.md`
- `invader-alexsmobs-enderiophage.md`
- `invader-alexsmobs-froststalker.md`
- `invader-alexsmobs-gorilla.md`
- `invader-alexsmobs-grizzly-bear.md`
- `invader-alexsmobs-guster.md`
- `invader-alexsmobs-murmur.md`
- `invader-alexsmobs-rocky-roller.md`
- `invader-alexsmobs-skreecher.md`
- `invader-alexsmobs-straddler.md`
- `invader-alexsmobs-tarantula-hawk.md`
- `invader-alexsmobs-warped-mosco.md`
- `invader-born-in-chaos-v1-bloody-gladfly.md`
- `invader-born-in-chaos-v1-bone-imp.md`
- `invader-born-in-chaos-v1-bonescaller.md`
- `invader-born-in-chaos-v1-dark-vortex.md`
- `invader-born-in-chaos-v1-dire-hound-leader.md`
- `invader-born-in-chaos-v1-door-knight.md`
- `invader-born-in-chaos-v1-dread-hound.md`
- `invader-born-in-chaos-v1-fallen-chaos-knight.md`
- `invader-born-in-chaos-v1-krampus-henchman.md`
- `invader-born-in-chaos-v1-lifestealer.md`
- `invader-born-in-chaos-v1-missionary.md`
- `invader-born-in-chaos-v1-mother-spider.md`
- `invader-born-in-chaos-v1-pumpkin-spirit.md`
- `invader-born-in-chaos-v1-sir-pumpkinhead.md`
- `invader-born-in-chaos-v1-skeleton-thrasher.md`
- `invader-born-in-chaos-v1-supreme-bonescaller.md`
- `invader-born-in-chaos-v1-zombie-bruiser.md`
- `invader-born-in-chaos-v1-zombie-clown.md`
- `invader-born-in-chaos-v1-zombie-lumberjack.md`
- `skull-candle-stats.md`

Os auditores anteriores de Alex's Caves/Mobs/Born in Chaos não incluem todos os builders e consumidores de entidade necessários (runs 36947136917, 36949047824, 36919074090). O workflow residual único usa as mesmas URLs CurseMaven e hashes previamente verificados, limita classes às fichas retidas e registro, guarda saídas javap, sem launch nem alteração de runtime. Falha de extração não é prova de ausência. Completar análise dos consumidores antes de qualquer promoção. NO_MUTATION.

## Atualização 10/12/2026

Inventário histórico acima (55); 12 certificados posteriores, 43 remanescentes (41 invaders, Double Skull Quanta e Skull Candle Stats). Os 41 invaders já possuem os complementos das bases e fronteiras no próprio cartão. Extrator atual exige classes/consumidores identificados nesses cartões, incluindo objetivos internos e procedures Born in Chaos, e EnhancedSkullBlockTile. Sem promover nada até obter e analisar os novos resultados. Para o addon, job exact_addon_inventory verifica SHA-1 da modlist, calcula SHA-256, guarda inventário de classes e recursos e diferenças do source pinado. Não executar JAR nem inferir igualdade antes do resultado.

## Complemento de dependências causais (10/12/2026)

276 certificados, 34 retidas no recorte provisório. Classes ausentes identificadas por referências no javap do run 48635007187, não por inferência do nome. Lista fixa no workflow inclui MobTarget3DGoal, DeepOneReaction e seletores/projéteis, dependências de Licowitch/Dinosaurs/Magnetron, EntityAINearestTarget3D, objetivos de ataque/cuidado e AMConfig/AMTagRegistry, e quatro procedures internas de Born in Chaos (GadflyAttackConditionProcedure, RainPProcedure, DreadHoundMirProcedure, SpidersMotherAtackCodisionProcedure), além do registry de gamerules. Validar os corpos obtidos e as fronteiras antes da promoção; sem repetir análise de contratos já certificados. NO_MUTATION.

## Segundo complemento Alex's Caves (10/12/2026)

Run 48646622395, job Alex's Caves success, artefato 16459236042 e SHA-256 conferido. Ferrouslime certificado; Deep One / Knight / Mage e Magnetron receberam fronteiras adicionais. Próxima extração fixa ACWorldData, AbyssalAltarBlockEntity, SubmarineEntity, BubbledEffect, MultipartEntityMessage e ACMath por referências exatas das classes já disassembled. Reutilizar JAR/hashes e guardas existentes. Não promover sem fechar consumidor relevante. 279 certificados de 803, 31 retidas no recorte provisório de 310; 493 condicionadas sem exclusão definitiva.

## Complemento de projétil Born in Chaos (10/12/2026)

DarkVortexEntity.performRangedAttack(LivingEntity,F)V offset2 referencia StaffofBlindnessProjectileEntity.shoot(LivingEntity,LivingEntity); classe ausente no ZIP 16460329718. Acrescentada a seleção fixa pelo callsite observado, sem afrouxar hash ou gate. Verificar o corpo antes de promover Dark Vortex; nenhum resultado presumido. NO_MUTATION.

## Complemento Staff of Blindness (10/12/2026)

ZIP 16469915676, run 48675051107, classe StaffofBlindnessProjectileEntity verificada. onHitEntity @9 chama StaffofBlindnessKoghdaSnariadPopadaietVSushchnostProcedure.execute(Entity)V; tick @20 chama StaffofBlindnessProgecProcedure.execute(LevelAccessor,DDD)V. Ausentes da extração, selecionadas por callsites exatos. Dark Vortex parcial. Rocky Roller certificado após inspeção de EffectEarthquake no ZIP 16467459860, sem promover hooks/QA.

## Reação do Zombie Clown (10/12/2026)

ZIP 16471256759: Dark Vortex certificado após procedures do projétil; ZombieClownPriRanieniiSushchnostiProcedure.execute(Entity)V @67 referencia STIMULATION, @113 referencia STIMULATINGSURGE no registry BornInChaosV1ModMobEffects. Seleção residual acrescenta registry exato e conjunto delimitado por referências binárias a esses campos ou nomes de implementação correlatos nos pacotes potion/effect/procedures; teto 60, evidência a inspecionar, sem certificar por nomes. Nenhum gate de hash ou autorização de runtime alterado. 295/803 N2, 15 retidas no recorte provisório de 310. NO_MUTATION.

## Aquisição Vallumraptor (10/12/2026)

ZIP 16468193764: VallumraptorEntity.registerGoals @229 refere AnimalLootChestsGoal; $2 deriva de MobTargetItemGoal. Esses produtores alimentam afterSteal/onGetItem e estado relaxed/tame; acrescentados dois nomes exatos ao auditor existente. Contrato de combate documentado; não certificar antes de delimitar aquisição. NO_MUTATION.


## Produtores delegados e efeitos residuais (10/12/2026, UTC 11/12)

ZIP 16472407047: AnimalLootChestsGoal @53 chama ChestThief.isLootable(Container); MobTargetItemGoal construtor @44/@56 instancia $Sorter e $1, @227/@205 (métodos distintos) chama TargetsDroppedItems.onFindTarget/onGetItem. Inclusão dos quatro nomes fixos para fechar Vallumraptor, sem repetir certificados. ZIP 16472466648: Bonescaller e SupremeBonescaller performRangedAttack @2 chamam StaffofMagicArrows2ProjectileEntity.shoot; Missioner @2 chama MissionaryChargeEntity.shoot. Registry BornInChaosV1ModMobEffects contém construtores BlockBreakMobEffect, MagicDepletionMobEffect, StunningStrikeMobEffect e UndeadSummonunMobEffect, associados a referências causais em MotherSpider, DireHoundLeader, DoorKnight, SkeletonThrasher, Bonescaller, SirPumpkinhead e Missioner. Seleção fixa desses seis corpos ausentes; novos consumidores posteriores exigem evidência própria. Guardas SHA-256 inalteradas, nenhuma execução do runtime. Mother Spider e Dire Hound Leader complementados, sem promoção. 296 certificados / 803; recorte provisório 296/310, 14 retidas, 493 condicionadas.


## Complemento Alex’s Mobs (10/12/2026, UTC 11/12)

ZIP 16473151880 SHA-256 conferido, target Alex’s Mobs Continued 2.1.13 hash igual ao manifesto. Crimson Mosquito, Enderiophage e Tarantula Hawk: complementos de dano, estado, projétil/efeito e bury publicados, sem promoção. EntityMungus referenciado por rideTick @241/@290; EffectEnderFlu, EffectDebilitatingSting e EffectMosquitoRepellent referenciados nos construtores de AMEffectRegistry, com campos de efeito usados pelos consumidores. Quatro classes adicionadas ao auditor, sem trocar hash/gates nem executar JAR. Próximo: ler consumidores e fechar contratos sem ampliar arbitrariamente escopo.


## Retomada 11/12/2026 UTC

ZIPs novos 16476022113/16475641422/16475626048 com hashes conferidos. Enderiophage certificado; seletores de Vallumraptor fechados, resta caller de onFeedMixture; Tarantula Hawk efeito Sting fechado, filtros e estado restantes. Nenhum certificado reaberto. 297/803 N2; recorte provisório 297/310. NO_MUTATION.


## Seleção residual pós-299 — 11/12/2026 UTC

299/803 N2, 11 retidas do recorte provisório. ZIP 16475626048: corpos de StaffofMagicArrows2ProjectileEntity e MissionaryChargeEntity obtidos; procedimentos de impacto/tick e BlockBreak/StunningStrike referenciados, não ainda delimitados. Seleção exata estendida pelas seis classes observadas; ACFlyingAnimals por chamada em TremorsaurusMeleeGoal. Busca estática limitada de onFeedMixture e referências de efeitos/score para descobrir consumidores, sem execução e sem alterar hash gates. Fichas Bonescaller, Supreme Bonescaller, Missionary, Door Knight, Skeleton Thrasher, Dire Hound Leader e Mother Spider complementadas, sem promoção.


## Fechamento dos dinossauros (11/12/2026 UTC)

ZIP 16479856762 SHA-256 conferido; PrehistoricMixtureItem é produtor explícito de onFeedMixture, ACFlyingAnimals predicado de classe. Vallumraptor e Tremorsaurus certificados no regular; Ancient permanece condicionado. 301/803, 9 retidas no recorte provisório; resta Licowitch e oito Born in Chaos. NO_MUTATION.


## Complemento final parcial (11/12/2026 UTC)

ZIPs 16480050762 e 16479856762: Dire Hound Leader certificado; Licowitch feitiços e goal crucible, Door Knight/Skeleton Thrasher leitores de score documentados parcialmente. 302/803, 8 retidas no recorte provisório. Próximos: ConversionCrucibleBlockEntity e helpers/annotations de score, cinco outros Born in Chaos. NO_MUTATION.


## Extração complementar delimitada (11/12/2026 UTC)

ConversionCrucibleBlockEntity: callsites de LicowitchUseCrucibleGoal (`setWitchModeDuration`, `rerollWantedItem`, `getWantItem`). BlockSkeletonTrasherProcedure e ZombieswithDoorPriObnovlieniiTaktaSushchnostiProcedure: incluir classes internas observadas no constant pool e `javap -p -v` das classes externas para confirmar vínculo do evento; não executar bytecode. Reutilizar mesmo auditor/hash; sem novas certificações automáticas. 302/803, 8 retidas.


## Continuidade — Bonescallers (11/12/2026 UTC)

304/803 N2, 6 retidas no recorte provisório: Licowitch, Door Knight, Missionary, Mother Spider, Sir Pumpkinhead, Skeleton Thrasher. Mother Spider death/cobweb producer comprovado, consumidor de bloco ainda não. Bonescallers certificados. NO_MUTATION.


## Últimas fronteiras (11/12/2026 UTC)

Missionary: StunningStrike consumer, JAWATTACK hit, weather producer documentados; StunMobEffect/JawattackMobEffect explicitamente referenciados no registry. Mother Spider e Sir Pumpkinhead: produtores COBWEB_COVER/FEL_SOIL_DESTRUCTIBLE; seleção estreita por campos e registry BornInChaosV1ModBlocks para confirmar classes. Não assumir semântica por nome, nem promover fichas enquanto retidas. 304/803, 6 retidas. NO_MUTATION.

## Última fronteira — 11/12/2026 UTC

ZIP 16484463465 (run 48708061079), hash conferido: sete procedures obtidas. Missionary/Mother Spider certificados; Sir Pumpkinhead recebe timer e HOT_FLOOR, resta corpo exato de FelSoilDestructibleObnovlieniieTikaProcedure$1/$2, selecionados por getValue callsites @67/@117. 309/803; 309/310 provisório. NO_MUTATION.

## Fechamento residual

ZIP 16486221686 (run 48710706834), SHA-256 81b30d4afd2bb853701f542a54183e25627aaa5d5a4f46a30819efff5d9dcdd5, contém os dois helpers e confirma fallback −1 sem BlockEntity e leitura de CompoundTag quando presente. Última ficha Sir Pumpkinhead certificada; zero retidas, 310/310 aplicáveis. [Escopo](EVIDENCE-APPLICABILITY-0.2.4.2.md). Gates finais pendentes.
