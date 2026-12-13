# Ruined Warp Portals

## 1. Identidade e proveniência

Família `ars_additions:ruined_portal` e `ars_additions:ruined_portal_large`, um structure_set compartilhado, dois IDs de structure e pool, variantes com comportamento comum de exploração/portal. Ars Additions 21.3.0, Minecraft 1.21.1 / NeoForge / Java 21; `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 histórico `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 publisher `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`. [Proveniência oficial da tag e limites](../RELEASE-PROVENANCE-21.3.0.md). Fonte fixada `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`. Estado parcial até registro/certificação; não afirmar equivalência de bytecode ou QA.

## 2. Ativação e condições

[Set](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/structure_set/ruined_portal.json): `ruined_warp_portals_enabled`. O consumidor [ConfigCondition.test(IContext)](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/datagen/conditions/ConfigCondition.java) consulta `CommonConfig.COMMON.config.get(configPath).get()`; [CommonConfig](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/setup/config/CommonConfig.java) define a chave true por padrão. A condição controla o structure set, não prova existência de uma estrutura em uma seed. [Small structure](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/structure/ruined_portal.json) usa seis tags vanilla [biomas](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/tags/worldgen/biome/has_structure/ruined_portal.json): ruined_portal_standard, swamp, mountain, jungle, desert, ocean; [large](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/structure/ruined_portal_large.json) usa [archwood_forest](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/tags/worldgen/biome/has_structure/ruined_portal_large.json). Ambas jigsaw surface_structures, sem spawn_override. Tag [ruined_portals](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/generated/resources/data/ars_additions/tags/worldgen/structure/ruined_portals.json) contém ambos IDs.

## 3. Efeitos

[Chest loot](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/loot_table/chests/ruined_portal.json): três pools de um roll: Exploration Warp Scroll x1 com function ars_additions:exploration_scroll (search_radius 100, skip_existing_chunks true, campo tag); 4–64 Sourcestone; 1–4 Codex Entry. [Contrato existente do Scroll](../items/exploration-warp-scroll.md) prova divergência codec structure vs tag, lookup e criação de portal; não duplicar esses objetos. [ModEvents.isPlayerInStructure(ServerTickEvent.Post)](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/event/ModEvents.java) verifica a cada 20 ticks os ServerPlayers e getStructureWithPieceAt no blockPosition com tag ruined_portals; aciona FIND_RUINED_PORTAL quando válido. CREATE_RUINED_PORTAL pertence ao fluxo do item, não outro cast.

## 4. Parâmetros e fórmulas

Random spread spacing 40 chunks, separation 15, salt 30981980, exclusion_zone 10 chunks do set minecraft:ruined_portals; dois IDs weight 1 cada. Jigsaw size 1, max_distance_from_center 80, height 0 projetado em WORLD_SURFACE_WG, beard_thin, sem expansion hack.

[Small pool](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/template_pool/ruined_portal.json): 4 verticais com processor peso 150 cada, 4 verticais sem processor peso 1 cada, 4 horizontais sem processor peso 50 cada; total 804. [Large pool](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/template_pool/ruined_portal_large.json): 8 entradas com processor peso 150 e 8 sem processor peso 1; total 1208. São 16 templates distintos (8 small/8 large), não 28 ou 16 casts. [Processor](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/processor_list/ruined_portal.json): ignora air/structure_void, block_rot integrity 0.7 em Sourcestone, block_age mossiness 0.5, rule de chance 0.25 para gilded_sourcestone_large_bricks; composição final depende dos processadores vanilla.

## 5. Grafo técnico

CommonConfig -> ConfigCondition -> set -> dois structure/pool -> template/processor -> chest loot -> ExplorationScrollFunction.run -> dado do item e LocateUtil (cadeia existente). ModEvents -> Triggers.FIND_RUINED_PORTAL (PlayerTrigger). [Triggers](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/common/advancement/Triggers.java) registra os IDs find_ruined_portal e create_ruined_portal. NBT dos templates não decodificado nesta sessão.

## 6. Autoria e persistência

Worldgen/loot e o jogador portador do scroll têm authorities distintas. Estrutura gerada não é caster, não gera XP de perk automaticamente. Advancements e componentes do scroll pertencem ao provider/host. Mana, cooldown, hitbox de magia e dano próprios: N/A.

## 7. Interoperabilidade

Eixos: peso/separation, elegibilidade de bioma, aquisição, discovery trigger e validação de portal. Preservar tag de ambas as variantes e não confundir estrutura encontrada com autorização de teleporte/force-load. Sem hook mutador homologado.
## 8. Validação

Reproduzir a leitura dos links imutáveis e comparar com os recursos/classes correspondentes no JAR publisher hash-matched; esta sessão leu os arquivos da tag e os metadados oficiais do asset, não baixou o JAR. A presença dos templates foi confirmada pela árvore Git; conteúdo NBT comprimido, estado efetivamente gerado e compatibilidade final de datapacks não foram testados. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`. Sem novo certificado no ledger.
