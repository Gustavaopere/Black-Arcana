# Nexus Tower

## 1. Identidade e proveniência

Estrutura `ars_additions:nexus_tower` (structure, structure_set, template_pool e processor_list). Ars Additions 21.3.0, Minecraft 1.21.1 / NeoForge / Java 21; `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 histórico `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 publisher `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`. [Proveniência oficial da tag e limites](../RELEASE-PROVENANCE-21.3.0.md). Fonte fixada `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`. Contrato estático da fonte oficial da release com evidência NBT; candidato a PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, publicação canônica pendente. Não afirmar equivalência de bytecode ou QA.

## 2. Ativação e condições

[Structure set](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/structure_set/nexus_tower.json) usa `nexus_tower_enabled`. O consumidor [ConfigCondition.test(IContext)](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/datagen/conditions/ConfigCondition.java) consulta `CommonConfig.COMMON.config.get(configPath).get()`; [CommonConfig](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/setup/config/CommonConfig.java) define a chave true por padrão. A condição controla o structure set, não prova existência de uma estrutura em uma seed. [Structure](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/structure/nexus_tower.json) usa biomes [tag](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/tags/worldgen/biome/has_structure/nexus_tower.json) = #ars_additions:has_structure/ruined_portal + #minecraft:has_structure/end_city. Não há spawn_overrides próprios.

## 3. Efeitos

Encontro de exploração com infraestrutura Warp Nexus pré-configurável e loot de codex/pods. [Loot](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/loot_table/chests/nexus_tower.json) tem um roll de 1–4 codex_entry e outro de 1–8 de um dos quatro pods host; random_sequence ars_additions:chests/warp_nexus. Não confundir estrutura com cast/teleporte; o player usa a infraestrutura existente.

## 4. Parâmetros e fórmulas

Random spread spacing 80 chunks, separation 20, salt 72147935, weight 1. Jigsaw surface_structures, size 1, max_distance_from_center 80, height 0 projetada em WORLD_SURFACE_WG, beard_thin, use_expansion_hack false. [Pool](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/worldgen/template_pool/nexus_tower.json): 4 cores com variante normal peso 30 cada e _empty peso 150 cada; total 720. Pesos relativos 120/720 normal e 600/720 empty, não probabilidade absoluta de gerar torre.

[Processor JSON](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/generated/resources/data/ars_additions/worldgen/processor_list/nexus_tower.json) contém 33 regras: 13 substituições de material (0.5 para mossy/cracked stone e cracked sourcestone, 0.1 para stone/andesite/tuff/cobblestone, 0.2 para as demais substituições listadas no gerador), 8 regras Nexus e 12 scribes_table. [ProcessorDatagen](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/datagen/worldgen/ProcessorDatagen.java) define Nexus lower/upper requires_source=false; lower recebe nexus_warp_scroll x1. Para scribes block HEAD, regras de probabilidade 0.5 por estado/helper (Eru cinza, Rozeta rosa, Pug verde) gravam itemStack Starbuncle Charm com dados host; probabilidades não somadas como se fossem independentes. setupSourceJars está comentado para esta estrutura.

## 5. Grafo técnico

CommonConfig -> ConfigCondition -> set -> structure -> rigid pool -> 8 templates Git -> processor_list -> blockstate/NBT. [Warp and Nexus](warp-and-nexus.md) documenta consumidor de requires_source e inventário. NBT cru decodificado (seção abaixo); não atribuir quantidade de Starbuncles após processamento.

## 6. Autoria e estado

A infraestrutura pertence à estrutura, addon e host; NBT guarda charm/scroll no tile, não owner RPG. Dano, cura, mana e cooldown próprios: N/A; custo de uso do Nexus depende do consumidor e flag real.

## 7. Interoperabilidade

Eixos: distribuição, variantes, aquisição, estado pré-configurado do Nexus e helpers. Não reproduzir itens ou teleporte pela própria geração; sem mutação, sem derivar direito a free Source para outros sistemas.
## 8. Validação

Reproduzir a leitura dos links imutáveis e comparar com os recursos/classes correspondentes no JAR publisher hash-matched; esta sessão leu os arquivos da tag e os metadados oficiais do asset, não baixou o JAR. Os templates relevantes foram recuperados diretamente pelo commit, descomprimidos e parseados com CRC/tamanho gzip conferidos; estado efetivamente gerado e compatibilidade final de datapacks não foram testados. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`. Sem novo certificado no ledger.

## Complemento causal e prova dos recursos da release

### NBT dos oito templates — inspeção direta

Todos: DataVersion=3465, dimensões 20×48×19, 17947 entradas de blocks. Cada variante preenchida tem 98 estados de palette, um block entry com nbt.LootTable=ars_additions:chests/nexus_tower, uma painting e um armor_stand, 2 metades de scribes_table, 1 Source Jar comum fill=0, 2 metades Nexus requires_source=true e 27 Magelight Lanterns level=15 (10 archwood, 15 sourcestone, 2 soul). Cada variante _empty tem 63 estados de palette, zero loot table e zero entidade em entities, 2 metades Nexus requires_source=true e 23 lanternas level=15 (8 archwood,15 sourcestone); não contém scribes_table ou Source Jar. Fonte: [templates](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/structure/nexus_tower/), [tabela de hashes](../WORLDGEN.md#inspeção-direta-dos-25-templates-nbt--2026-12-13). A ausência de waterlogged na propriedade antiga Nexus e DataVersion=3465 exigem distinguir NBT cru de estado após DFU/processadores. Não presumir que nenhuma torre vazia tem Nexus, nem afirmar helper gerado em toda torre.

### Loot adicional — consumidor host

[Global loot modifier](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/ars_additions/loot_modifiers/nexus_tower.json) e [lista NeoForge](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/neoforge/loot_modifiers/global_loot_modifiers.json) adicionam `ars_nouveau:dungeon_loot` condicionado ao ID exato da loot table; replace=false. Common 8 rolls × chance 0.8; uncommon 4 × 0.5; rare 1 × 0.2. Host 5.13.1 [DungeonLootEnhancerModifier.doApply](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/api/loot/DungeonLootEnhancerModifier.java) anexa os stacks retornados por [DungeonLootTables.getRandomRoll](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/api/loot/DungeonLootTables.java). Cada tentativa usa Random estático do host e comparação nextDouble() <= chance; em sucesso seleciona uniformemente um supplier do pool correspondente (pool vazio devolve ItemStack.EMPTY). Se Config.SPAWN_TOMES estiver true, há um segundo loop de rare rolls/chance para CASTER_TOMES. Valores esperados de tentativas aceitas (não quantidade garantida de itens): 6.4 common, 2 uncommon, 0.2 rare, e 0.2 tomes condicionais. Outros addons/datapacks podem modificar pools/lista. Codex e Imbued Parchment entram no BASIC_LOOT; o fornecedor de RitualTablet em UNCOMMON_LOOT é substituído pelo addon no ServerStarted, excluindo RitualChunkLoading quando ritual_enabled=false (não reproduz explicitamente o filtro host RITUAL_LOOT_BLACKLIST nesse lambda). Ver [proveniência](../RELEASE-PROVENANCE-21.3.0.md).
