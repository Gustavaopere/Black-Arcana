# Acolyte 1.0.3 — contratos estáticos SHA-exatos (`encounters/`)

## 1. Identidade do artefato e cadeia de evidência

| Campo | Valor verificado |
|---|---|
| Artefato físico | `acolyte-1.0.3.jar`, mod ID `acolyte`, versão runtime `1.0.3` |
| Tamanho | **621837 bytes** |
| SHA-1 | `ad0abc821f3f8a6573ac19a50970fc1bc46b4275` |
| SHA-256 | `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256` |
| ZIP | 469 entradas (359 arquivos, 110 diretórios); 93 classfiles |
| TOML embarcado | `modId="acolyte"`, `version="1.0.3"`, NeoForge `[21.1.205,)`, Minecraft `[1.21,1.21.1]` |
| Publisher | CurseForge `1534642 / 8098233`; Modrinth `S1u5j9dB / r0BSsxdc` |

O diretório autorizado por `MODS_PATH.txt` é `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods`. O JAR físico lido ali tem os **mesmos** tamanho, SHA-1 e SHA-256 do publisher documentado em [BINARY-CONTRACTS-1.0.3.md](BINARY-CONTRACTS-1.0.3.md): a igualdade publisher↔instalado está provada por hash exato como **evidência suplementar**. O gate canônico de escopo permanece `installed_artifact_identity=NOT_VERIFIED` por desenho — este dossiê não altera o manifesto, validadores ou CI. A leitura é somente-leitura; nenhum JAR, config, save ou launcher foi alterado.

Comandos reproduzíveis (JDK 21.0.12, Windows):

```powershell
Get-FileHash -Algorithm SHA1   'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
Get-FileHash -Algorithm SHA256 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
& 'C:\Program Files\Java\jdk-21.0.12\bin\jar.exe' tf '<JAR autorizado>'
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath '<JAR autorizado>' -p -s -c -constants <classe>
py -3 scratch\acolyte-103-evidence\verify_encounters.py
```

Os dumps e o relatório usados nesta auditoria ficam em `scratch/acolyte-103-evidence/` (fora do repositório): `javap_encounters.txt`, `javap_config.txt`, `verify_encounters.py`, `verify_encounters.json`. O catálogo não publica disassembly, NBTs nem implementação; registra apenas classe, método, descritor, PC, caminho, contagem e constante necessários ao contrato.

## 2. Recorte e universo deste dossiê

Este dossiê cobre **12 objetos independentes** da família `encounters/`, em ordem alfabética: `castles`, `chest-loot`, `demon-spawn-markers`, `demon-spawning`, `demon-template-pools`, `horn-merchant-spawning`, `human-spawning`, `lieutenant-castle`, `tavern-spawn-markers`, `towers`, `village-taverns`, `watchtowers`.

Com os 15 objetos de `config/` + `economy/` já integrados, o recorte certificado passa a **27 de 74 fichas observadas**; as **47 restantes** mantêm o estado anterior. Este lote **não** fecha o universo integral de Acolyte (`provider_universe_closed=false`). Os 12 objetos são superfícies de worldgen, spawn, marcadores e loot; nenhum registra `AbstractSpell` próprio. As 31 referências explícitas a magias do host permanecem em [EXACT-1.0.3-HOST-SPELL-REFERENCES.md](EXACT-1.0.3-HOST-SPELL-REFERENCES.md) sob autoridade do Iron's.

Verificação cruzada: **90 recursos citados**, **0 ausentes**, 28 NBTs lidos por parser próprio, 10 structure sets e 10 tags de bioma. O inventário do JAR contém 28 NBTs no total; os três caminhos `data/acolyte/structure/watchtower/demon_{archer,warrior,mage}.nbt` referenciados pelos pools auxiliares **não existem** no artefato. Isso mantém `reachability=NOT_VERIFIED` para `demon_*` pools.

## 3. Recursos verificados no JAR SHA-exato

### 3.1. Structure sets e tags

| Recurso | Placement | Entradas | Parâmetros |
|---|---|---|---|
| `data/acolyte/worldgen/structure_set/acacia_watchtower.json` | `minecraft:random_spread` | acolyte:watchtower/acacia_watchtower@1 | spacing=70, separation=40, salt=512847639 |
| `data/acolyte/worldgen/structure_set/birch_watchtower.json` | `minecraft:random_spread` | acolyte:watchtower/birch_watchtower@1 | spacing=70, separation=40, salt=723849561 |
| `data/acolyte/worldgen/structure_set/castle.json` | `minecraft:random_spread` | acolyte:castle/castle_0@1, acolyte:castle/castle_1@1, acolyte:castle/castle_2@1 | spacing=85, separation=50, salt=947261038 |
| `data/acolyte/worldgen/structure_set/dark_oak_watchtower.json` | `minecraft:random_spread` | acolyte:watchtower/dark_oak_watchtower@1 | spacing=70, separation=40, salt=619283745 |
| `data/acolyte/worldgen/structure_set/jungle_watchtower.json` | `minecraft:random_spread` | acolyte:watchtower/jungle_watchtower@1 | spacing=70, separation=40, salt=408572916 |
| `data/acolyte/worldgen/structure_set/lieutenant_castle.json` | `minecraft:concentric_rings` | acolyte:lieutenant_castle/lieutenant_castle@1 | salt=612748391, distance=64, spread=40, count=10 |
| `data/acolyte/worldgen/structure_set/mangrove_watchtower.json` | `minecraft:random_spread` | acolyte:watchtower/mangrove_watchtower@1 | spacing=70, separation=40, salt=304918527 |
| `data/acolyte/worldgen/structure_set/oak_watchtower.json` | `minecraft:random_spread` | acolyte:watchtower/oak_watchtower@1 | spacing=70, separation=40, salt=947382615 |
| `data/acolyte/worldgen/structure_set/spruce_watchtower.json` | `minecraft:random_spread` | acolyte:watchtower/spruce_watchtower@1 | spacing=70, separation=40, salt=836472910 |
| `data/acolyte/worldgen/structure_set/tower.json` | `minecraft:random_spread` | acolyte:tower/tower_0@1, acolyte:tower/tower_1@1 | spacing=60, separation=35, salt=183650294 |

Todas as configurações de estrutura usam `minecraft:jigsaw`, etapa `surface_structures`, jigsaw size **1**, altura inicial absoluta **0** projetada em `WORLD_SURFACE_WG`, `spawn_overrides` vazio e expansion hack desativado. Os start pools declaram `minecraft:single_pool_element`, peso **1**, projeção `rigid`, processadores `minecraft:empty` e fallback `minecraft:empty`. Distância máxima do centro: castelo/Lieutenant **80**, torre/watchtower **16** blocos.

| Tag | Declaração | Valores |
|---|---|---|
| `data/acolyte/tags/worldgen/biome/has_acacia_watchtower.json` | `replace=default(true)` | `minecraft:savanna`, `minecraft:savanna_plateau`, `minecraft:windswept_savanna` |
| `data/acolyte/tags/worldgen/biome/has_birch_watchtower.json` | `replace=default(true)` | `minecraft:birch_forest`, `minecraft:old_growth_birch_forest` |
| `data/acolyte/tags/worldgen/biome/has_castle.json` | `replace=False` | `#minecraft:is_forest`, `#minecraft:is_hill`, `#minecraft:is_taiga`, `minecraft:snowy_plains`, `#c:is_plains`, `minecraft:savanna`, `minecraft:savanna_plateau`, `minecraft:windswept_savanna`, `minecraft:meadow` |
| `data/acolyte/tags/worldgen/biome/has_dark_oak_watchtower.json` | `replace=default(true)` | `minecraft:dark_forest` |
| `data/acolyte/tags/worldgen/biome/has_jungle_watchtower.json` | `replace=default(true)` | `minecraft:jungle`, `minecraft:sparse_jungle`, `minecraft:bamboo_jungle` |
| `data/acolyte/tags/worldgen/biome/has_lieutenant_castle.json` | `replace=False` | `#minecraft:is_forest`, `#minecraft:is_hill`, `#minecraft:is_taiga`, `minecraft:snowy_plains`, `#c:is_plains`, `minecraft:savanna`, `minecraft:savanna_plateau`, `minecraft:windswept_savanna`, `minecraft:meadow` |
| `data/acolyte/tags/worldgen/biome/has_mangrove_watchtower.json` | `replace=default(true)` | `minecraft:mangrove_swamp`, `minecraft:swamp` |
| `data/acolyte/tags/worldgen/biome/has_oak_watchtower.json` | `replace=default(true)` | `minecraft:plains`, `minecraft:sunflower_plains`, `minecraft:forest`, `minecraft:flower_forest` |
| `data/acolyte/tags/worldgen/biome/has_spruce_watchtower.json` | `replace=default(true)` | `minecraft:taiga`, `minecraft:snowy_taiga`, `minecraft:snowy_plains`, `minecraft:old_growth_pine_taiga`, `minecraft:old_growth_spruce_taiga`, `minecraft:grove`, `minecraft:snowy_slopes` |
| `data/acolyte/tags/worldgen/biome/has_tower.json` | `replace=False` | `#minecraft:is_forest`, `#minecraft:is_hill`, `#minecraft:is_taiga`, `minecraft:snowy_plains`, `#c:is_plains` |

### 3.2. Marcadores em NBT

As contagens abaixo vêm de leitura NBT direta (tags `spawnCount` e `hasSpawned` dentro de `acolyte:demon_spawn_marker_be` / `acolyte:tavern_spawn_marker_be`). "Tentativas" soma apenas marcadores com `hasSpawned=0`.

| Template NBT | Tentativas | Marcadores |
|---|---|---|
| `data/acolyte/structure/castle/castle_0.nbt` | 4 | acolyte:demon_spawn_marker_be ×2, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/castle/castle_1.nbt` | 5 | acolyte:demon_spawn_marker_be ×2, spawnCount=1, hasSpawned=0; acolyte:demon_spawn_marker_be ×1, spawnCount=1, hasSpawned=1; acolyte:demon_spawn_marker_be ×1, spawnCount=3, hasSpawned=0 |
| `data/acolyte/structure/castle/castle_2.nbt` | 5 | acolyte:demon_spawn_marker_be ×1, spawnCount=1, hasSpawned=1; acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0; acolyte:demon_spawn_marker_be ×1, spawnCount=3, hasSpawned=0 |
| `data/acolyte/structure/lieutnant_castle/lieutnant_castle.nbt` | 6 | acolyte:demon_spawn_marker_be ×2, spawnCount=1, hasSpawned=0; acolyte:demon_spawn_marker_be ×1, spawnCount=4, hasSpawned=0 |
| `data/acolyte/structure/tavern/houses/tavern_desert.nbt` | 0 | acolyte:tavern_spawn_marker_be ×4, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/houses/tavern_plains.nbt` | 0 | acolyte:tavern_spawn_marker_be ×1, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/houses/tavern_savanna.nbt` | 0 | acolyte:tavern_spawn_marker_be ×1, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/houses/tavern_snowy.nbt` | 0 | acolyte:tavern_spawn_marker_be ×1, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/houses/tavern_taiga.nbt` | 0 | acolyte:tavern_spawn_marker_be ×1, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/tavern_desert.nbt` | 0 | acolyte:tavern_spawn_marker_be ×4, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/tavern_plains.nbt` | 0 | acolyte:tavern_spawn_marker_be ×1, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/tavern_savanna.nbt` | 0 | acolyte:tavern_spawn_marker_be ×1, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/tavern_snowy.nbt` | 0 | acolyte:tavern_spawn_marker_be ×1, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tavern/tavern_taiga.nbt` | 0 | acolyte:tavern_spawn_marker_be ×1, campos spawnCount/hasSpawned ausentes (ticker recorrente) |
| `data/acolyte/structure/tower/tower_0.nbt` | 4 | acolyte:demon_spawn_marker_be ×2, spawnCount=1, hasSpawned=0; acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/tower/tower_1.nbt` | 4 | acolyte:demon_spawn_marker_be ×2, spawnCount=1, hasSpawned=0; acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/watchtower/acacia_watchtower.nbt` | 2 | acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/watchtower/birch_watchtower.nbt` | 2 | acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/watchtower/dark_oak_watchtower.nbt` | 2 | acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/watchtower/jungle_watchtower.nbt` | 2 | acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/watchtower/mangrove_watchtower.nbt` | 2 | acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/watchtower/oak_watchtower.nbt` | 2 | acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |
| `data/acolyte/structure/watchtower/spruce_watchtower.nbt` | 2 | acolyte:demon_spawn_marker_be ×1, spawnCount=2, hasSpawned=0 |

### 3.3. Loot tables de container

Quinze tabelas `data/acolyte/loot_table/chests/*.json` foram confirmadas. Os parâmetros abaixo são **construídos** nas pools; não são garantia por container.

| Tabela | Parâmetros de aquisição |
|---|---|
| `castle/castle_loot` | poor ink 0–2 (chance 0,5); curios 1 (0,2); 5–9 comuns + 1 equipamento |
| `castle/castle_loot_magic` | essence 2×2–5; scroll 1–2 (quality 0,1–0,4); poor ink 2–3 (0,3); curios 1 (0,4) |
| `castle/castle_loot_magic_rare` | essence 1×4–10; scroll 1–2 (0,3–0,8); rune vazia 0,4; focuses 1–2 (0,5); curios 0,4; decent ink 2–3 |
| `generic/beetroot` | 2–5 rolagens: beetroot peso 7/2–8, soup peso 4, vazio peso 5 |
| `generic/consumables` | 4–8 comida/municao/carvao/iluminacao; vazio peso 10 |
| `generic/prison` | 2–6 comuns; 1 de ferro 3 / esmeralda 2 / espada 2 / scroll 0–0,4 / curios |
| `tower/tower_loot` | poor ink 0–1 (0,3); 4–7 comuns + 1 equipamento |
| `tower/tower_loot_magic` | scroll 1–2 (0–0,6 / 0,4); poor ink 0–2; curios 0–1 (0,25); essence peso 6 / 2–6 |
| `watchtower/<material>_watchtower` (7) | essence peso 5 / 1–3; scroll 1–2 (0–0,5 / 0,25); poor ink 0–2; curios 1 (0,2); 7 comuns + arco/besta/luneta 3/2/1 |

Todas as entradas de scroll usam `irons_spellbooks:scroll` com `irons_spellbooks:randomize_spell`; `quality` é intervalo publicado ao randomizador, não nível fixo. `poor ink`, `decent ink`, `basic curios` e `all focuses` delegam a tabelas `irons_spellbooks:magic_items/*`. `arcane essence` e `blank rune` são itens do host. Quatro tabelas `data/acolyte/loot_table/entities/demon_{archer,mage,warrior}.json` e `entities/lieutenant.json` também contêm referências mágicas, mas **não** pertencem ao recorte de 15 tabelas de container desta ficha.

## 4. Bytecode verificado

| Classe / método | Alcance | Fato material |
|---|---|---|
| `DemonSpawnMarkerBlockEntity.tick(Level,BlockPos,BlockState,BlockEntity)` | PCs 0–251 | gamerule `allowDemonStructureSpawning`, `spawnCount`, `hasSpawned`, selecao 1/1/1, `MobSpawnType.STRUCTURE` |
| `DemonSpawnMarkerBlockEntity.findValidSpawnPos(ServerLevel,BlockPos)` | PCs 0–105 | offsets X/Z −1..1, ate 3 blocos acima, apoio nao ar, fallback no bloco acima |
| `DemonSpawnMarkerBlockEntity.saveAdditional` / `loadAdditional` | PCs 0–26 / 0–39 | gravacao de `spawnCount`/`hasSpawned`; carga com `Math.max(1, ...)` e sem teto superior |
| `TavernSpawnMarkerBlockEntity.tick(Level,BlockPos,BlockState,BlockEntity)` | PCs 0–145 | fase 100 ticks @8–49, gamerule @56–70, `nextFloat()<=0.4` @71–87, cap @88–122, spawn @123–145 |
| `TavernSpawnMarkerBlockEntity.findValidSpawnPos(ServerLevel,BlockPos)` | PCs 0–201 | 20 tentativas, offsets −5..4, Y +3..−3, apoio solido, pés/cabeca nao solidos |
| `HornMerchantSpawner.tick(ServerLevel,boolean,boolean)` | PCs 0–74 | delay inicial 24000; reagendamento 24000–35999; gate `nextInt(100)<=15` = 16/100 |
| `HornMerchantSpawner.spawnMerchantNearPlayer(ServerLevel)` | PCs 0–165 | offset X/Z 24–39 com sinal independente, heightmap, world border, ar, `EVENT`, despawn 48000 |
| `ModCommonSetup.onLevelTick(LevelTickEvent.Post)` | PCs 0–53 | somente `ServerLevel` Overworld; instancia estatica `HORN_SPAWNER`; `tick(level,true,true)` |
| `ModCommonSetup.spawnPlacements(RegisterSpawnPlacementsEvent)` | PCs 0–162 | seis registros `ON_GROUND` / `MOTION_BLOCKING_NO_LEAVES` / `Operation.OR` (3 demon + 3 human) |
| `ModUtils.checkDemonSpawnRules(...)` | PCs 0–86 | gamerule natural, `NO_DEFAULT_MONSTERS`, nao `PEACEFUL`, escuridao, `Monster.checkMobSpawnRules` |
| `ModUtils.checkHumanSpawnRules(...)` | PCs 0–111 | gamerule natural, `NO_DEFAULT_MONSTERS`, nao `PEACEFUL`, `Mob.checkMobSpawnRules`, AABB inflado 300 sem `HumanEntity` |
| `DemonSpawner.spawnRandom(ServerLevel,BlockPos)` | PCs 0–163 | `nextInt(3)` 1/1/1, `moveTo`, `STRUCTURE`, `addFreshEntity`, retorna entidade ou null |
| `HumanSpawner.spawnRandom(ServerLevel,BlockPos)` | PCs 0–163 | `nextInt(3)` 1/1/1, `moveTo`, `STRUCTURE`, `addFreshEntity`, retorna entidade ou null |
| `ModVillageAddition.addNewVillageBuilding(ServerStartingEvent)` | PCs 0–264 | chamadas `addTavern` @85, 129, 173, 217 e 261 |
| `ModVillageAddition.addTavern(...)` | PCs 0–196 | ramos `streets` @120–137, `houses` @140–158, `both` @161–193, `disabled` retorna @196 |
| `ModVillageAddition.addBuildingToPool(Registry,Registry,ResourceLocation,String,int)` | PCs 0–118 | acesso a `templates` @60, copia de `rawTemplates` @81, substituicao @115; pool ausente retorna @28 |

`javap -v` confirma `BootstrapMethods #0 → checkDemonSpawnRules`, `#1 → checkHumanSpawnRules`, além de `@SubscribeEvent` e `@EventBusSubscriber` nos métodos de evento. `META-INF/accesstransformer.cfg` declara exposição de `StructureTemplatePool.templates` e publica/remove `final` de `rawTemplates`; a aplicação efetiva do AT no pack montado permanece `NOT_VERIFIED`.

## 5. Limites, autoridade e validação

A cadeia causal para em `minecraft:jigsaw`, spawn placements vanilla/NeoForge, `MobSpawnType`, tabelas de loot e APIs do Iron's. Acolyte controla seleção de variante, agendamento, contagens e parâmetros de aquisição; Iron's mantém spells, scrolls, runas, tintas, itens e efeitos dos produtos; Black Arcana mantém runtime próprio e `WorldEffectPolicy`. Nenhuma superfície deste recorte concede magia própria, aplica dano ou registra hook mutador homologado.

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`. Conflito de licença (ARR nos publishers vs. MIT no TOML) permanece registrado sem inferir permissão de redistribuição. Geração efetiva, spawn em jogo, loot real, preservação de marcadores, reload, datapacks, multiplayer e proteção continuam `NOT_TESTED`. Nenhuma Stage, hook, adapter, runtime ou implementação na `main` foi promovida.

## 6. Apêndice — SHA-256 dos recursos citados

| Recurso | SHA-256 |
|---|---|
| `data/acolyte/loot_table/chests/castle/castle_loot.json` | `95a27f2ecf03a9c28857029d6c520631b0ac5fa6e4d6f038131ab842535e0633` |
| `data/acolyte/loot_table/chests/castle/castle_loot_magic.json` | `42d414c2d19028f44aacbad21215c5d504cc2b9271acdeba68399c3b83d5861f` |
| `data/acolyte/loot_table/chests/castle/castle_loot_magic_rare.json` | `cd12aa5c5eb39e9b4683cac88e11c66d420e987cbb7c1fdb0af10736e080b13a` |
| `data/acolyte/loot_table/chests/generic/beetroot.json` | `b23fb4c6a67ecc2193f476e2b60a4196273f7108ca252246ae7b36c55174b106` |
| `data/acolyte/loot_table/chests/generic/consumables.json` | `092e58b0077005ab4df96b461d275d2ddf4b2b6add57808fbeaa88f1cea75816` |
| `data/acolyte/loot_table/chests/generic/prison.json` | `a837268a195b82c8a7965385c2e2baa6bc4150f6ca9aff22e185b0f78289bcb0` |
| `data/acolyte/loot_table/chests/tower/tower_loot.json` | `1317d2d3693ed6ebca6694662894bbc3474d0abf5d8ef1a358c2868aada22b5b` |
| `data/acolyte/loot_table/chests/tower/tower_loot_magic.json` | `402da882ffd6b34ffdc6d3ec6725a366cc435d743e9539c1023109230bc45b69` |
| `data/acolyte/loot_table/chests/watchtower/acacia_watchtower.json` | `330f5718763a13208557d51b2a213c5d001ff045cbee0ec7a99ee178aa4f0d2a` |
| `data/acolyte/loot_table/chests/watchtower/birch_watchtower.json` | `7ec9746589003cd36466ecc76ca46a782e4dff9b19fd81a1130c7577bb50bce2` |
| `data/acolyte/loot_table/chests/watchtower/dark_oak_watchtower.json` | `96122d65189fa93af3e410dfa12af256281b0c3cbfc22068f70d19cf76eaa66c` |
| `data/acolyte/loot_table/chests/watchtower/jungle_watchtower.json` | `36df0354cb091243db97abf3bace75559b4d7f903e10b175dfdaf91b2eae42f4` |
| `data/acolyte/loot_table/chests/watchtower/mangrove_watchtower.json` | `4b327a78d0a7b0126f3a88b1f87b27943b9320a3d20ccc52e2a8051631dfe9a6` |
| `data/acolyte/loot_table/chests/watchtower/oak_watchtower.json` | `940ad68f392d795a8b4f47b1c747138cbc61b0db25fb33e293e9740e9ca4a451` |
| `data/acolyte/loot_table/chests/watchtower/spruce_watchtower.json` | `7e8bf1e14f535bcfd7235693f83ba67f1ad6b1bbb3042b0668913aabc654f5e6` |
| `data/acolyte/neoforge/biome_modifier/demon_archer_spawns.json` | `e40c98ae6cf6c6877b526ec5fa18b364f6b429dce6046c9a3a73c117709c75dd` |
| `data/acolyte/neoforge/biome_modifier/demon_mage_spawns.json` | `618380e5314fd583cd0385dae218e9ddf1cd0839e5bef0548748080825a3244d` |
| `data/acolyte/neoforge/biome_modifier/demon_warrior_spawns.json` | `a93db4115e790ce1158fcd4cfd5c306a392283daa2a41f68d20f7f142fd738fd` |
| `data/acolyte/neoforge/biome_modifier/human_archer_spawns.json` | `19fa8b2f2958d6ff1954d23e6b52b5cbae5b6ec6a07b867b91aae6b99eef010a` |
| `data/acolyte/neoforge/biome_modifier/human_mage_spawns.json` | `29791ff1446a8a0e8faa58db027796e556453f43ac843ece0dddb3e7e93d93dc` |
| `data/acolyte/neoforge/biome_modifier/human_warrior_spawns.json` | `5f98af50b994b5bc757e1a5e7709dce4d7782c4604f120acffead9774bf9041b` |
| `data/acolyte/structure/castle/castle_0.nbt` | `1c3f9a127aeab0b9ff708cb33a5971de2a3d2811c63ada896d71e552c30bea08` |
| `data/acolyte/structure/castle/castle_1.nbt` | `6c8c43e6d483676ab0b032900f1fc8c0d75c520321e67b1e25614abab9e795e4` |
| `data/acolyte/structure/castle/castle_2.nbt` | `275a63bd1ef0f3fd59426d975be50bc738e6662aba8c14898e3e0df2a7aed205` |
| `data/acolyte/structure/lieutnant_castle/lieutnant_castle.nbt` | `79f5bc3a0731e78bcd8738a577d711c0c7b1fd0e27c43512b397985348e4a660` |
| `data/acolyte/structure/streets/desert_tavern_01.nbt` | `6e3f1fe041b0aca89dace38383fe7cdcd1c198a203f3c6c02f34dc2e3b771282` |
| `data/acolyte/structure/streets/plains_tavern_01.nbt` | `3c0c664e3082f8984b0c56e1d013b79b7e62c4b5487e66469e2a08dbbc57238b` |
| `data/acolyte/structure/streets/savanna_tavern_01.nbt` | `73cfae8360577a9b6530499b95a45d41b9acfbd2410197ee904eb19c54234f7d` |
| `data/acolyte/structure/streets/snowy_tavern_01.nbt` | `582f0c270dc211a21b4e8a28345395388530b0ad1a14695b4c34d915b47d6536` |
| `data/acolyte/structure/streets/taiga_tavern_01.nbt` | `94f9c35c7529e5d4edef2b1416b2ca475ce9a34221453b9bf472f09711be74ed` |
| `data/acolyte/structure/tavern/houses/tavern_desert.nbt` | `b623ebf1014d71b14003a4c40c796846c8880b4021a7d189de2406a964c48010` |
| `data/acolyte/structure/tavern/houses/tavern_plains.nbt` | `65526a798384404b3e8cc16c2a8b4e7ce1c1a0b95adb39599ade7ce24ac3fe5c` |
| `data/acolyte/structure/tavern/houses/tavern_savanna.nbt` | `ef929f24c7b4436eba4a2ba3b10dd34a111dc4d83913575b7f5ebcda70fa9e44` |
| `data/acolyte/structure/tavern/houses/tavern_snowy.nbt` | `9efbbe4409d4ed484118ac2d10ac4f0c3a0dab15f6a50a04b95bbc5e7f131922` |
| `data/acolyte/structure/tavern/houses/tavern_taiga.nbt` | `9191f74942e2bea97f115458b6548c001a2bdfc6ee78e263d613b4697a5328a5` |
| `data/acolyte/structure/tavern/tavern_desert.nbt` | `e6b2cd21399dd0b7791f0bc67c3a451413757d36b58c1132b41ab9ef8eb7b6ee` |
| `data/acolyte/structure/tavern/tavern_plains.nbt` | `2a2fd0ff5ceb12469ea5d014f14ec62a0d49ff5b58b66e49a543bf96aefca914` |
| `data/acolyte/structure/tavern/tavern_savanna.nbt` | `2adf7b2b60a42443760552b84ac050df0c6ac20a897eada2ff20f1885d7f85fe` |
| `data/acolyte/structure/tavern/tavern_snowy.nbt` | `dc26df464b006198e054b0c4067636965727249ab17d5144c128d890ef623432` |
| `data/acolyte/structure/tavern/tavern_taiga.nbt` | `a7ff42fac5e3279c3bfa664a946ee4af030aa997e2c1c6329fce95708b234265` |
| `data/acolyte/structure/tower/tower_0.nbt` | `eb84b5a0b75b3258fb6a451e5c5c829d2660eb39e24c40b8009b1f56abc8b7a4` |
| `data/acolyte/structure/tower/tower_1.nbt` | `80ca2cc4f7afa7713f6f23791ef43a0cb9ff8a60734aedb2f38b2d27728bf5a5` |
| `data/acolyte/structure/watchtower/acacia_watchtower.nbt` | `1613be29a8c7f86a4b989f6a42fef741fbf8e8e603e0b90f78cb8a2bea5365bb` |
| `data/acolyte/structure/watchtower/birch_watchtower.nbt` | `23403ef03a8103b379c7ac4036b55aeeaa066d7f4023351f6f9a904e007ae483` |
| `data/acolyte/structure/watchtower/dark_oak_watchtower.nbt` | `cb70d58f6bfcbbef80913a5cea63b1481754ee8a6e064620d09197f2b9457041` |
| `data/acolyte/structure/watchtower/jungle_watchtower.nbt` | `31a1948ce123001c08d4e2f509e862fff6bf082f5ba9ef4242eae34829d58f95` |
| `data/acolyte/structure/watchtower/mangrove_watchtower.nbt` | `5caad7c5c5c58f0b8f726717a280dc3a4a37a331990e234ab498fe7ffc823f66` |
| `data/acolyte/structure/watchtower/oak_watchtower.nbt` | `7e2ef4b624d8a98c956f3822fe4ef315d17746b44bf9b1ed7dbda4910b4938cd` |
| `data/acolyte/structure/watchtower/spruce_watchtower.nbt` | `ff4e0a7fda8e94e27c355a49cfe3298f64f59fb59a8699c4bb74af3b1e1b0fba` |
| `data/acolyte/tags/worldgen/biome/has_castle.json` | `67165a87a8d09fa3582e7f89e1c7bb2e2f24723b776c29b483b884feb90cb43f` |
| `data/acolyte/tags/worldgen/biome/has_lieutenant_castle.json` | `67165a87a8d09fa3582e7f89e1c7bb2e2f24723b776c29b483b884feb90cb43f` |
| `data/acolyte/tags/worldgen/biome/has_tower.json` | `8de9db816e44fee65f6677355504b08d26c340a92e30fe66b77fb10d1636ae4f` |
| `data/acolyte/worldgen/structure/castle/castle_0.json` | `3013dc3b91d9ee1ec4a27b75df2175469ad2abdd3f2d4a7bffe697835e0a429c` |
| `data/acolyte/worldgen/structure/castle/castle_1.json` | `315a5250778c1688a56b227abb0dbb95680761cfd19ec1053df61962a75a5c80` |
| `data/acolyte/worldgen/structure/castle/castle_2.json` | `2118a31f8214f9be26adb15bb40babcefdbf5df8c9ed0a3dc49030d92c3e5704` |
| `data/acolyte/worldgen/structure/lieutenant_castle/lieutenant_castle.json` | `ca7874bffc61926b7415da16cd258c0dff3946d090fb42311aaab4342c529496` |
| `data/acolyte/worldgen/structure/tower/tower_0.json` | `4760a1f47ccb89785f1d0978ec6fd57569b6c163b2b88f9698ddb62109e8b3c1` |
| `data/acolyte/worldgen/structure/tower/tower_1.json` | `67005830d94b7846874c44851b46685ead5beb7dc78acf928fc5657f0a45543f` |
| `data/acolyte/worldgen/structure/watchtower/acacia_watchtower.json` | `f39555a602359d780550f33c35b14bcc7195a091d9b08d4a26635b05a4639e62` |
| `data/acolyte/worldgen/structure/watchtower/birch_watchtower.json` | `71812217f2ca378cb16b4bd42bc0c99b55153684a35f93c09f6518d9a9ac9b2d` |
| `data/acolyte/worldgen/structure/watchtower/dark_oak_watchtower.json` | `cc2d015182be99c3ad178ff1c9f36cffd24a8b2a5aea051d018e91e342aa6980` |
| `data/acolyte/worldgen/structure/watchtower/jungle_watchtower.json` | `1896e9cb3559fdbf693f8b92e5beca14191424aa4250500f183f4173089a17e7` |
| `data/acolyte/worldgen/structure/watchtower/mangrove_watchtower.json` | `f56f6a24c6b30929f5f2889e3ae0d4044cb9fcc4ec5330d1ac7d0fd30bfbd984` |
| `data/acolyte/worldgen/structure/watchtower/oak_watchtower.json` | `2ec4ff6d0f8482615a6e4cc0dd5c166bcfe84781506cb81493ede0d8d93c9caa` |
| `data/acolyte/worldgen/structure/watchtower/spruce_watchtower.json` | `a3b4cf6cbf626d6ab2b03760d02a68930a5a84c7713e07aabc23ecf82588c3ab` |
| `data/acolyte/worldgen/structure_set/castle.json` | `7c316a8e7e04bc0f4a4cad88248c9d8b7b73902484d3100a06e30855c2daf9be` |
| `data/acolyte/worldgen/structure_set/lieutenant_castle.json` | `f1aa9b7e1e3c9b9c83340079e24111932924d726e48652fb9fbebbd9bef2e34d` |
| `data/acolyte/worldgen/structure_set/tower.json` | `ddee6e8a22f680ed456aabe8f4d0f1a96bcd8c76378a5de10189c1f5f99c4046` |
| `data/acolyte/worldgen/template_pool/castle/castle_0.json` | `ec30fd0174c14cd2cb748a720596ef624c5371931b7895a9f1ce7626abd5aa42` |
| `data/acolyte/worldgen/template_pool/castle/castle_1.json` | `ad4c363ea3163c9c772eb4af16765e0e4ace6e7b3cec0ffbf9b5a1280fff2bfa` |
| `data/acolyte/worldgen/template_pool/castle/castle_2.json` | `7fe4deb3dc3e9154f88c5d9dc4acfd52174b14a5fc584d3dec8d8759945fb90a` |
| `data/acolyte/worldgen/template_pool/demon_archer.json` | `805795e04b6c2e56f46dbc0908801cd228e0618da494826950e9dedcda0fca8a` |
| `data/acolyte/worldgen/template_pool/demon_mage.json` | `7b5a563964923b7bb7a8e9a13833ca6d973668fd18e4ea59ce5ace7c648d8902` |
| `data/acolyte/worldgen/template_pool/demon_random.json` | `5c843e263ebdbb00ca1248b406e606bc60d158efadc9fec1e206f741144ff8db` |
| `data/acolyte/worldgen/template_pool/demon_warrior.json` | `5f786f90ccfd030e83fbec203653778d7467d213123bf6f8a2e61c8d7e0f2393` |
| `data/acolyte/worldgen/template_pool/lieutenant_castle/lieutenant_castle.json` | `77f4492c515d5c06d73f75d513c23dee7b63e2432f7f965288a1e69e8b81555b` |
| `data/acolyte/worldgen/template_pool/tower/tower_0.json` | `327151293c7b6701f1dad6e31c676d700a719bbff6f1fe5ddd5b102bc6018783` |
| `data/acolyte/worldgen/template_pool/tower/tower_1.json` | `ff63d392ffcdb456c4816904bba9291c92a698f54cff5cb3ae33a8d93d0e21f1` |
| `data/acolyte/worldgen/template_pool/village/desert/tavern.json` | `95ce0de4f759d933d6960109110eaa959d0f065108ba9fdda2785f3eb7d456fa` |
| `data/acolyte/worldgen/template_pool/village/plains/tavern.json` | `ab8d7889fcadb12aa79706c2b063ae387f67a8b7500ba66682943e89c4ca9338` |
| `data/acolyte/worldgen/template_pool/village/savanna/tavern.json` | `01dc4ce46b4632ebfcaafb63949382b4a08863f44980131a7e38da42c26ff072` |
| `data/acolyte/worldgen/template_pool/village/snowy/tavern.json` | `0e68836fa655e368f61554107dbc78dbf28afbf10e557b0aec982c14481d4467` |
| `data/acolyte/worldgen/template_pool/village/taiga/tavern.json` | `60bb35c6bacf73eac5a869f7f69b1e52ae726917329e1368cd668f71d5cf5a68` |
| `data/acolyte/worldgen/template_pool/watchtower/acacia_watchtower.json` | `b80d003ff8703ee855edcfd8eaeb7bfade5bfe3c8b05e8c6da7a1c9d08a259c0` |
| `data/acolyte/worldgen/template_pool/watchtower/birch_watchtower.json` | `deb80a879016ecf7eeb38b5ca52a416313716c5cfb9b8c461c644c93f99c9683` |
| `data/acolyte/worldgen/template_pool/watchtower/dark_oak_watchtower.json` | `4787fbc5bb4ac7c76073f06dfe33ba0f87ae85e4944b98c58777096849069a4a` |
| `data/acolyte/worldgen/template_pool/watchtower/jungle_watchtower.json` | `ba56dfdc603b510716d00dc15f069b28270d2ce6a7ed3ff7ea4914dea350657c` |
| `data/acolyte/worldgen/template_pool/watchtower/mangrove_watchtower.json` | `90cfe2617138a278b23c1141585a84366c001d182d8c8dd7cc1c848f7380ec2a` |
| `data/acolyte/worldgen/template_pool/watchtower/oak_watchtower.json` | `0007ebe36e0af9af57866c74cf4d2f352d5da73908f6ed94380ce2a77446755c` |
| `data/acolyte/worldgen/template_pool/watchtower/spruce_watchtower.json` | `f76b07f5003c7f62f959fadf69a8f86a83a09d91f627700d7dd611b636b8d9d6` |
