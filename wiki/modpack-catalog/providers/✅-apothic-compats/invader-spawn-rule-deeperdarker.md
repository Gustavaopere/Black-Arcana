# Invader Spawn Rule Deeperdarker

**✅ Contrato técnico estático delimitado**

## Identidade e proveniência

Apothic Compats 0.2.4.2; Minecraft 1.21.1, NeoForge 21.1.250, Java 21; apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; host Apotheosis 8.8.0 @e825cd9dcb9a6fff5e163659812ff32390e343a6. Data map apotheosis:invader_spawn_rules, registry minecraft:dimension_type, chave deeperdarker:otherside, gate mod_loaded deeperdarker, replace false/default. JSON blob 2cd81936ac4f3f316c7680c397beaa969c04c62e. [Matriz](EVIDENCE-DATA-MAPS-0.2.4.2.md). Deeper and Darker 1.4.1, registry alvo confirmado em f7ba235d078411a1165a8cac184adfe0ccc8cebe, blob 2ca3fa2f5a7b1893475064900921cdb7c131334e.

## Ativação, condições e targeting

FinalizeSpawnEvent LOW, não cancelado; nearest player contextual, Monster, NATURAL/CHUNK_GENERATION, cooldown <= gameTime; regra localizada pelo DimensionType. SurfaceType any: true, sem exigência de céu. Constraints e pesos do InvaderRegistry; seleção vazia ou falha basicData.canSpawn encerra. Boss em posição contida x-.5,y,z-.5; verifica distância/despawn, spawn NATURAL e obstrução; autoAggro só habilitado e player não creative.

## Efeitos, parâmetros e custos

Chance por tentativa elegível Haven 0, Frontier .013, Ascent .018, Summit .025, Pinnacle .03; nextFloat <= chance, inclui RNG exatamente zero. Não chance por tick nem garantia. Codec 0..1, todos tiers. Cooldown/cursed/auto_aggro omitidos, defaults host 3600 ticks, false, false, sujeitos a config; cooldown range 0..720000. Sucesso adiciona boss/passengers, cancela spawn original, anuncia e pula augments/elite; end=gameTime+cooldown, max(end,anterior) ao player e jogadores mesmo tier/dimensão no raio horizontal de anúncio. Falha preserva pipeline original. N/A dano/cura, mana, cast, charges próprios.

## Grafo, estado, interoperabilidade

DataMapProvider.gather → Apoth.DataMaps.INVADER_SPAWN_RULES → InvaderSpawnRules.CODEC → ApothMobEvents.finalizeMobSpawns/trySpawnInvader → SurfaceType.test → InvaderRegistry.getRandomItem → Invader.createBoss → canSpawn/addFreshEntityWithPassengers. Attachment INVADER_COOLDOWN long default 0, persistência não zero, copyOnDeath; autoridade host servidor. Candidatos conceituais chance, tier, superfície, cooldown; não duplicar pipeline ou alterar eventos sem hook homologado. [Assinaturas/blobs](EVIDENCE-DATA-MAPS-0.2.4.2.md).

## Validação

JSON/source/host fixados na matriz. Registry alvo confirmado. Sem SHA-256, config, reload, launch, QA. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
