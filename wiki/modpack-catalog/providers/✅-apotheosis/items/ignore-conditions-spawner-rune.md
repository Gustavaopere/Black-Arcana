# Ignore Conditions Spawner Rune

**✅ Contrato técnico estático — Apotheosis 8.9.0 (condição Apothic Spawners).**

## Identidade e proveniência

Item `apotheosis:ignore_conditions_spawner_rune`, receita `apotheosis:spawner_modifiers/ignore_conditions`, tipo `apothic_spawners:spawner_modifier`, condição mod_loaded apothic_spawners. [JSON oficial](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/recipe/spawner_modifiers/ignore_conditions.json), blob b8b12be9159cd0a782d1970a0ab232c0d0a2c418. Minecraft 1.21.1 / NeoForge / Java 21. JAR Apotheosis-1.21.1-8.9.0.jar SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 (evidência física anterior); modlist declara 8.8.0. Dependência Apothic Spawners 1.4.0 fonte pinada fa52d69e86817a377116b669383703f8b6838f8a, sem nova paridade binária.

## Ativação, targeting e custos

ApothicSpawnerBlock.useItemOn(ItemStack,BlockState,Level,BlockPos,Player,InteractionHand,BlockHitResult):ItemInteractionResult exige ApothSpawnerTile; SpawnerModifier.findMatch prioriza receitas com ingrediente da outra mão e seleciona primeira por ingredientes (não por sucesso). A mão acionada funciona como mainhand da receita. apply percorre StatModifier sem transação; cada sucesso marca tile changed. SET compara identidade Java (==), não equals; ADD soma e clampa, VanillaStat/LevelStat comparam Integer por referência (possível sucesso sem mudança numérica fora do cache), PercentageStat exige diferença >.0001 após escrever. Cliente também chama apply; servidor consome uma runa salvo criativo, dispara advancement, sendBlockUpdated flags3 e hasBeenModified=true. Quartz inversor não consumido (consumes_offhand default false). Falha retorna PASS_TO_DEFAULT_BLOCK_INTERACTION. Sem mana, cast, cooldown próprio ou owner de mobs; alvo bloco clicado. Custom stats persistem em NBT stats por ID/codec; seis vanilla em BaseSpawner; modified persistido. Nenhuma mudança retroativa de mobs gerados.

Obtenção [receita stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/recipe/ignore_conditions_spawner_rune.json), blob 940d1dc7967eff04f44707c06d965c5f49b25834: conduit + 3 #c:ender_pearls + infused_spawner_rune; saída 1. [Receita inversa](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/recipe/spawner_modifiers/_inverse/ignore_conditions.json), blob e07aeecd4b691d607ac2fcbfe119456cff92d597; quartz na outra mão.

## Efeitos, parâmetros e consumidores

SET true; inversão SET false. Ignora checkSpawnRules de SpawnData/SpawnPlacements; PositionCheck DEFAULT ainda exige checkSpawnObstruction e colisão inicial permanece. Eventos, limite próximo, criação e inserção continuam; não garante spawn universal.

SpawnerLogicExt.serverTick em tile estável e ativada; receita não reinicia delay atual. Próximo delay(): min se max<=min, senão min+nextInt(max-min). SpawnCount é tentativas; maxNearby limita classe Java em AABB inflada por spawnRange; req_player_range alimenta isNearPlayer. Colisão, regras/PositionCheck, finalize e inserção permanecem; instabilidade tem ramo anterior independente.

## Autoria, estado e integração

Authority do bloco/receita no servidor; não altera diretamente jogador. SpawnerModifier.apply, StatModifier.apply, SpawnerStat.setValue, SpawnerLogicExt.serverTick são fronteiras observáveis, não hooks homologados. NO_MUTATION / fail-closed.

## Validação e limites

[Fontes, blobs e reprodução](../EVIDENCE-8.9.0-SPAWNER-RUNES.md); [ciclo de geração](../EVIDENCE-8.9.0-ROGUE-SPAWNERS.md). Config/datapacks efetivos e execução não verificados; NOT_VERIFIED / NOT_TESTED.

## Versão declarada 8.8.0 — contrato estático ativo

Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. O registro do item na 8.8.0 foi confirmado; JSONs stock de modificação, inversão quando aplicável e craft coincidem por blob. A modlist mantém Spawners 1.4.0, mesmo consumidor pinado: os parâmetros, consumo e guardas acima valem para a fonte declarada, sujeitos a condição mod_loaded e dados carregados. [Prova específica](../EVIDENCE-8.9.0-SPAWNER-RUNES.md#contrato-da-versão-declarada-880). Sem nova paridade binária ou QA; preservar evidência 8.9.0 como histórica. NO_MUTATION.
