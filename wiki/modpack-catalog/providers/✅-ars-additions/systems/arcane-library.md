# Arcane Library

## 1. Identidade e proveniência

Estrutura de exploração `ars_additions:arcane_library` (structure, structure_set, template_pool e processor_list homônimos). Ars Additions 21.3.0, Minecraft 1.21.1 / NeoForge / Java 21; `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 histórico `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 publisher `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`. [Proveniência oficial da tag e limites](../RELEASE-PROVENANCE-21.3.0.md). Fonte fixada `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`. Contrato estático da fonte oficial da release com evidência NBT; candidato a PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, publicação canônica pendente. Não afirmar equivalência de bytecode ou QA.

## 2. Ativação e condições

[Structure set](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/structure_set/arcane_library.json): `arcane_library_enabled`. O consumidor [ConfigCondition.test(IContext)](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/datagen/conditions/ConfigCondition.java) consulta `CommonConfig.COMMON.config.get(configPath).get()`; [CommonConfig](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/setup/config/CommonConfig.java) define a chave true por padrão. A condição controla o structure set, não prova existência de uma estrutura em uma seed. [Structure](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/structure/arcane_library.json) é jigsaw na etapa surface_structures; [biome tag](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/tags/worldgen/biome/has_structure/arcane_library.json) contém ars_nouveau:archwood_forest.

## 3. Efeitos

Geração de encontro e aquisição de conteúdo mágico: [loot](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/loot_table/chests/arcane_library.json) tem dois pools com um roll cada, sem bonus rolls: 1–4 codex_entry e 1–8 de um dos quatro pods (bombegranate/frostaya/bastion/mendosteen). Não implica um número fixo de baús. Spawn override MONSTER em bounding_box full inclui Wilden Guardian/Stalker/Hunter. Processadores condicionais preparam runas carregadas, Nexus sem cobrança de Source e Source Jars. Não é cast do jogador.

## 4. Parâmetros e fórmulas

Random spread spacing 50 chunks; separation 25; salt 41285528; weight 1. Jigsaw size 1, max_distance_from_center 80, start height 0 projetada em WORLD_SURFACE, terrain_adaptation beard_thin, use_expansion_hack false. Três spawns de Wilden, cada weight 5 e min/maxCount 5/10; isso define o pool, não garante o número de mobs simultâneos.

[Processor JSON](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/generated/resources/data/ars_additions/worldgen/processor_list/arcane_library.json) contém 308 regras: 12 Rune, 8 Warp Nexus e 288 Source Jar. Rune: unpowered -> powered, probability 1, NBT charged=1, temporary=0, uuid de ANFakePlayer; Nexus: lower/upper requires_source=false, lower recebe stack nexus_warp_scroll x1; Source Jar: [gerador](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/datagen/worldgen/ProcessorDatagen.java) usa max((fill-1)*1000,0), enumerando estados de entrada/saída. Não presumir distribuição uniforme de fill, pois regras são avaliadas pelo consumidor vanilla, não RNG equiprovável.

## 5. Grafo técnico

CommonConfig -> ConfigCondition -> structure_set -> structure -> [pool](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/template_pool/arcane_library.json) -> template arcane_library.nbt (peso 1, rigid) -> RuleProcessor/AppendStatic -> blockstate/NBT. Loot table -> item host/addon. Identidade do template no pin: blob Git a2d2be7d120456e657439403e7f649a8163661c1. Consumers host de Warp Nexus e Source Jar: [Warp and Nexus](warp-and-nexus.md), [Ender Source](ender-source.md) apenas para distinguir storage addon de jar comum Ars.

## 6. Autoria e persistência

Worldgen/datapacks controlam placement; NBT gerado de runa usa fake player do host, não um caster RPG; tile lower armazena item e flag de Source em blockstate. Dano/cura/tempo de conjuração/cooldown/mana próprios: N/A. Contagens NBT cruas na seção de inspeção direta abaixo.

## 7. Interoperabilidade

Eixos: condição de geração, biomas, pesos, pools de loot, Source pré-carregado, Nexus sem cobrança e atribuição de runas. Não converter geração de mundo em crédito de cast, Mastery ou autorização para ignorar WorldEffectPolicy. Sem API mutadora homologada.
## 8. Validação

Reproduzir a leitura dos links imutáveis e comparar com os recursos/classes correspondentes no JAR publisher hash-matched; esta sessão leu os arquivos da tag e os metadados oficiais do asset, não baixou o JAR. Os templates relevantes foram recuperados diretamente pelo commit, descomprimidos e parseados com CRC/tamanho gzip conferidos; estado efetivamente gerado e compatibilidade final de datapacks não foram testados. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`. Sem novo certificado no ledger.

## Complemento causal e prova dos recursos da release

### NBT do template — inspeção direta

[Template de origem](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/structure/arcane_library.nbt), blob a2d2be7d120456e657439403e7f649a8163661c1: 69×40×101, DataVersion=3465, 271743 entradas em blocks, 484 estados na palette. 53 entradas de bloco têm nbt.LootTable=ars_additions:chests/arcane_library; não são 53 stacks, nem prova de que todos sobrevivem ao placement. Há 79 runas (59 powered=true, 20 false, todas facing=up/floor=true), 7 Source Jars comuns (fill=0), 2 Ender Source Jars, 2 metades de um Warp Nexus com requires_source=true, 4 metades de scribes_table, 2 imbuement_chambers, 1 storage_lectern, 69 Magelight Lanterns (todas level=0). Uma entidade item_frame. Os estados crus antecedem DFU e processadores: o template antigo não contém waterlogged no Nexus; o processor atual enumera estados completos. Não inferir que cada regra se aplica ou que as 20 runas são efetivamente carregadas após placement sem teste. O contrato estático é a intenção exata de geração + dados crus, não o resultado de uma seed. [Tabela de 25 templates e método](../WORLDGEN.md#inspeção-direta-dos-25-templates-nbt--2026-12-13).

### Loot adicional — consumidor host

[Global loot modifier](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/loot_modifiers/arcane_library.json) e [lista NeoForge](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/neoforge/loot_modifiers/global_loot_modifiers.json) adicionam `ars_nouveau:dungeon_loot` condicionado ao ID exato da loot table; replace=false. Common 8 rolls × chance 0.8; uncommon 4 × 0.5; rare 2 × 0.2. Host 5.13.1 [DungeonLootEnhancerModifier.doApply](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/api/loot/DungeonLootEnhancerModifier.java) anexa os stacks retornados por [DungeonLootTables.getRandomRoll](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/api/loot/DungeonLootTables.java). Cada tentativa usa Random estático do host e comparação nextDouble() <= chance; em sucesso seleciona uniformemente um supplier do pool correspondente (pool vazio devolve ItemStack.EMPTY). Se Config.SPAWN_TOMES estiver true, há um segundo loop de rare rolls/chance para CASTER_TOMES. Valores esperados de tentativas aceitas (não quantidade garantida de itens): 6.4 common, 2 uncommon, 0.4 rare, e 0.4 tomes condicionais. Outros addons/datapacks podem modificar pools/lista. Codex e Imbued Parchment entram no BASIC_LOOT; o fornecedor de RitualTablet em UNCOMMON_LOOT é substituído pelo addon no ServerStarted, excluindo RitualChunkLoading quando ritual_enabled=false (não reproduz explicitamente o filtro host RITUAL_LOOT_BLACKLIST nesse lambda). Ver [proveniência](../RELEASE-PROVENANCE-21.3.0.md).
