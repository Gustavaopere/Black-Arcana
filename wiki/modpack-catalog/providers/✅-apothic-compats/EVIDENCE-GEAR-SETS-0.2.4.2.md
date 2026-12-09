# Gear sets de compatibilidade — seleção, aplicação e autoridade

Apothic Compats 0.2.4.2, source [0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4](https://github.com/ianm1647/apothic-compats/tree/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4); host Apotheosis 8.8.0 [e825cd9dcb9a6fff5e163659812ff32390e343a6](https://github.com/Shadows-of-Fire/Apotheosis/tree/e825cd9dcb9a6fff5e163659812ff32390e343a6), Placebo 9.9.2 [d0ca04e61ff805461fbc957e38f3f3741e18cdae](https://github.com/Shadows-of-Fire/Placebo/tree/d0ca04e61ff805461fbc957e38f3f3741e18cdae). Modlist pinada [ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md): Minecraft 1.21.1, NeoForge 21.1.250, Ars Nouveau 5.14.0. SHA-1 de release do addon 46d3699a4af63531fe84c69fdd2623fbe71fbc75; não há equivalência binária ou QA física inferida.

## Decisão de escopo

Gear set tem ID dinâmico independente, peso, tags de seleção e composição de equipamento que alteram o resultado de geração de invader. Uma ficha por perfil, não uma por slot, stack, tag, item-base de terceiros ou callback. A ficha descreve a seleção e aplicação do conjunto, não certifica as habilidades dos itens de Ars/terceiros. O universo de 53 recursos da árvore está identificado; esta etapa fecha somente os três perfis Ars, sem presumir os outros 50.

## Consumidores e parâmetros compartilhados

- Placebo `systems/gear/GearSet.java` (blob b6f4ce440999250123d6fa82dd2a37147190c0a1): CODEC exige weight inteiro não negativo, tags, quality opcional >=0 (default 0); listas dos seis slots são opcionais (default vazia). SetPredicate usa tag literal quando começa com #, senão ID exato. Não converte o nome da pasta em restrição de tier. apply(LivingEntity) percorre MAINHAND, OFFHAND, FEET, LEGS, CHEST, HEAD, sorteia uma entrada ponderada em cada lista com RNG da entidade; sem resultado, não escreve o slot. BODY não suportado por getPotentials. Não é set bonus passivo nem cast.
- `systems/gear/GearSetRegistry.java` (9812b2779a0093053c95c4c449ef947116410f99): registry gear_sets, codec placebo:gear_set; getRandomSet(RandomSource,float,List<SetPredicate>) usa OR entre predicados. Sem predicados ou sem perfis correspondentes (neste último caso loga erro), recorre ao registry completo; se houver candidatos mas nenhum peso efetivo positivo, retorna null. Não assumir que tag impõe bloqueio absoluto.
- `reload/WeightedDynamicRegistry.java` (e50696ff55afaa03c5594108b69c694b5b2de99a): peso efetivo do gear set = max(0, weight + (int)(luck*quality)), truncamento Java em direção a zero, diferente de Math.round de TieredWeights no Apotheosis. Probabilidade condicional em sorteio ponderado é peso efetivo / soma dos pesos positivos da população elegível; não há probabilidade absoluta independente do pool.
- `json/WeightedItemStack.java` (7ff93b134274715d793e881a277b0531e6956ebc): CODEC stack, weight, drop_chance default -1; apply(LivingEntity,EquipmentSlot) grava cópia da stack; só escreve chance de drop quando >=0 e alvo Mob. Peso do slot não é peso do gear set nem chance de drop.
- Apotheosis `mobs/util/BasicBossData.java` (35186df00f9012f3cda32b8d241516594e671d82): applyGearSet(Mob,GenContext) procura valid_gear_sets para ctx.tier, retorna null se ausente/vazio; senão chama GearSetRegistry.getRandomSet(ctx.rand,ctx.luck,sets) e aplica o perfil quando encontrado. Predicados e tag de tier não substituem constraints do invader.
- `mobs/types/Invader.java` (6f46c81c3a3fb517702fb5af2f69f34f5abd2f50): initBoss(Mob,GenContext,LootRarity) aplica efeitos e modifiers por raridade antes do set. Se não houver set, cria loot item aleatório e escolhe slot pela categoria. Se há set sem item de categoria válida, registra erro. Escolhe slot garantido dentre seis slots, tenta novamente se vazio/NONE, com contador 50 e break quando tries-- <=0; no slot garantido fixa dropChance=2F e chama modifyBossItem; outros itens podem receber encantamentos por enchantChance/secondary. Portanto gear set não garante que todos os itens dropem ou sejam afixados. Marca apoth.boss e apoth.boss.rarity; invader e item host retêm estado, não o addon.
- `mobs/ApothMobEvents.java` (576ba6bdf49e67dfabd974f01d5e33113eb32e97): FinalizeSpawnEvent, contexto jogador, NATURAL/CHUNK_GENERATION e Monster, cooldown, chance e superfície por dimensão, seleção do invader, spawn conditions, criação e checagens finais; só após sucesso cancela spawn original e atribui cooldown. Conjunto sozinho não invoca entidade. Outros consumidores host podem solicitar gear set via registry; não inventar hook mutador.
- Ars Nouveau 5.14.0 [ItemsRegistry.java](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/setup/registry/ItemsRegistry.java) blob 2461ddae2e29b0bc88e49ada365bee77fd2c0e9b registra as 12 peças light/medium/heavy e enchanters_sword/shield; [LibItemNames.java](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/lib/LibItemNames.java) blob d5723f848439c98910b3f51c61b769dd5b2df63c confirma os IDs literais. Comportamento dos itens é autoridade Ars, não constitui novos objetos deste addon.

Reprodução: git show dos paths citados nas revisões dos respectivos repositórios; comparar blobs do Git, JSONs gerados e assinaturas. Não reproduz source ou assets proprietários. Sem mutação, sem igualdade JAR/source, sem teste de datapack/config efetivo ou QA física. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Cobertura de gear sets — lote 4 a 13

10 JSONs lidos na revisão exata e blobs confrontados à árvore; 6 condicionados por dependência não localizada na modlist, 2 com targets declarados e identidade de item ainda pendente, 2 gate a reconciliar. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be, revisão ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd. Ausência inferida exclusivamente da tabela declarada de JARs, não de inspeção do mod loader em execução. Não contar registros dormentes como conteúdo ativo; manter futura partição do escopo explícita.

| Recurso gear_sets | Blob | Ficha | Estado |
|---|---|---|---|
| `ascent/ae2/certus.json` | `b3b8e09bd8ca5f633c8c16323f372d09001818fc` | [gear-set-ascent-ae2-certus.md](gear-set-ascent-ae2-certus.md) | ⚠️ condicionado |
| `ascent/ae2/fluix.json` | `594e7d4c7646e6bcff5843f3816b0ceff180c859` | [gear-set-ascent-ae2-fluix.md](gear-set-ascent-ae2-fluix.md) | ⚠️ condicionado |
| `ascent/aether/zanite.json` | `f0c0a2752369f7ca65e91e60277c49aa3c70e2c4` | [gear-set-ascent-aether-zanite.md](gear-set-ascent-aether-zanite.md) | ⚠️ condicionado |
| `ascent/cataclysm/black_steel.json` | `4ba4a684a149661dce55f7a2d2ce0f6712e5ac04` | [gear-set-ascent-cataclysm-black-steel.md](gear-set-ascent-cataclysm-black-steel.md) | ⚠️ parcial |
| `ascent/deeperdarker/resonarium.json` | `af01124c27f9a4d22988051c9b09e9b9b19dd098` | [gear-set-ascent-deeperdarker-resonarium.md](gear-set-ascent-deeperdarker-resonarium.md) | ⚠️ parcial |
| `ascent/eternal_starlight/aethersent.json` | `bfa8ee02a048adccd8396ba76bee111ae19379ee` | [gear-set-ascent-eternal-starlight-aethersent.md](gear-set-ascent-eternal-starlight-aethersent.md) | ⚠️ condicionado |
| `ascent/eternal_starlight/malarite.json` | `2dccfb092c70ab6f6ff74a9e6283129cec37c93b` | [gear-set-ascent-eternal-starlight-malarite.md](gear-set-ascent-eternal-starlight-malarite.md) | ⚠️ condicionado |
| `ascent/mekanism/bronze.json` | `8274e8a36e57785a67abe5ce2a90c07156f37361` | [gear-set-ascent-mekanism-bronze.md](gear-set-ascent-mekanism-bronze.md) | ⚠️ gate a reconciliar |
| `ascent/mekanism/osmium.json` | `59158a8a40b55dc8144920844d34cc3f5895affe` | [gear-set-ascent-mekanism-osmium.md](gear-set-ascent-mekanism-osmium.md) | ⚠️ gate a reconciliar |
| `ascent/ranged/eternal_starlight/aethersent.json` | `be55714a6e1607eb49e8c7cd4065a8a3994685b1` | [gear-set-ascent-ranged-eternal-starlight-aethersent.md](gear-set-ascent-ranged-eternal-starlight-aethersent.md) | ⚠️ condicionado |

## Cobertura — lote 14 a 23

Modlist ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd, blob 5886f09c5e89dc556f402de26edd017e20c705be; busca literal de nome/JAR também não localizou Mekanism Tools (gate mecanismtools). Não afirmar metadata/loader física. {"condicionado":10,"parcial":0,"gate a reconciliar":0}; 0 falhas.

| Recurso gear_sets | Blob | Ficha | Estado |
|---|---|---|---|
| `ascent/undergarden/froststeel.json` | `cf7aa727321c4031fc74fca350ebdd8de99bbe07` | [gear-set-ascent-undergarden-froststeel.md](gear-set-ascent-undergarden-froststeel.md) | ⚠️ condicionado |
| `frontier/ae2/quartz.json` | `3a5bcb2b27555286d66ebdf30b8df2bcab27ea1c` | [gear-set-frontier-ae2-quartz.md](gear-set-frontier-ae2-quartz.md) | ⚠️ condicionado |
| `frontier/aether/holystone.json` | `c3806eac12e7fe21a551029eef7ad967c097dda9` | [gear-set-frontier-aether-holystone.md](gear-set-frontier-aether-holystone.md) | ⚠️ condicionado |
| `frontier/aether/skyroot.json` | `f3153dde93e4b0e8430eaf9693acbd31cb93fde1` | [gear-set-frontier-aether-skyroot.md](gear-set-frontier-aether-skyroot.md) | ⚠️ condicionado |
| `frontier/eternal_starlight/amaramber.json` | `266648366202fb50d9b6643e723f31192fda573b` | [gear-set-frontier-eternal-starlight-amaramber.md](gear-set-frontier-eternal-starlight-amaramber.md) | ⚠️ condicionado |
| `frontier/mekanism/lapis.json` | `ab4973c4ac017801415d88518317114b6933da0a` | [gear-set-frontier-mekanism-lapis.md](gear-set-frontier-mekanism-lapis.md) | ⚠️ condicionado |
| `frontier/ranged/aether/skyroot.json` | `1db7f9774cf4ae82c0a6d628a9ed2d7b4ac5f7cc` | [gear-set-frontier-ranged-aether-skyroot.md](gear-set-frontier-ranged-aether-skyroot.md) | ⚠️ condicionado |
| `frontier/the_bumblezone/bee.json` | `699e2ef33883b076fa96af362eaf88b68fe58616` | [gear-set-frontier-the-bumblezone-bee.md](gear-set-frontier-the-bumblezone-bee.md) | ⚠️ condicionado |
| `frontier/undergarden/ancient.json` | `2d5c07aa4b91b5134269890cdd59f4a7a6e5be6a` | [gear-set-frontier-undergarden-ancient.md](gear-set-frontier-undergarden-ancient.md) | ⚠️ condicionado |
| `frontier/undergarden/cloggrum.json` | `eb7b79edb91856f54fbd264378bed7764626cc8a` | [gear-set-frontier-undergarden-cloggrum.md](gear-set-frontier-undergarden-cloggrum.md) | ⚠️ condicionado |

## Cobertura — lote 24 a 33

{"condicionado":10,"parcial":0,"gate a reconciliar":0}; blobs confrontados com árvore pinada; modlist e limites conforme lote anterior.

| Recurso gear_sets | Blob | Ficha | Estado |
|---|---|---|---|
| `pinnacle/aether/boss_crate.json` | `86607102b09f1a2851753bc9ee9b7adb5c6edcd3` | [gear-set-pinnacle-aether-boss-crate.md](gear-set-pinnacle-aether-boss-crate.md) | ⚠️ condicionado |
| `pinnacle/aether/neptune.json` | `0e27bfbab4a0b45bdcf0ce14ddff0b0236732ed2` | [gear-set-pinnacle-aether-neptune.md](gear-set-pinnacle-aether-neptune.md) | ⚠️ condicionado |
| `pinnacle/aether/obsidian.json` | `443cf5b9af746d4f977f821f481e72e55c483969` | [gear-set-pinnacle-aether-obsidian.md](gear-set-pinnacle-aether-obsidian.md) | ⚠️ condicionado |
| `pinnacle/aether/phoenix.json` | `1a5b36f90ccb669212f45d8b8818750ce1a60bad` | [gear-set-pinnacle-aether-phoenix.md](gear-set-pinnacle-aether-phoenix.md) | ⚠️ condicionado |
| `pinnacle/aether/valkyrie.json` | `3eaea3a6ff7bad5b44d21e73a12d187c355cc821` | [gear-set-pinnacle-aether-valkyrie.md](gear-set-pinnacle-aether-valkyrie.md) | ⚠️ condicionado |
| `pinnacle/allthemodium/allthemodium.json` | `0d6972d30265effee2548b36ebd1f36e112783bd` | [gear-set-pinnacle-allthemodium-allthemodium.md](gear-set-pinnacle-allthemodium-allthemodium.md) | ⚠️ condicionado |
| `pinnacle/allthemodium/unobtainium.json` | `e66904c85eacf40526449cc02d4bab6bf53b786d` | [gear-set-pinnacle-allthemodium-unobtainium.md](gear-set-pinnacle-allthemodium-unobtainium.md) | ⚠️ condicionado |
| `pinnacle/allthemodium/vibranium.json` | `38e18c8e9c4d8f3dfbcafbca65b1e717c2d72417` | [gear-set-pinnacle-allthemodium-vibranium.md](gear-set-pinnacle-allthemodium-vibranium.md) | ⚠️ condicionado |
| `pinnacle/deep_aether/stormforged.json` | `eeb114ca74962294cc2e1391f1c83dd61dde0ac5` | [gear-set-pinnacle-deep-aether-stormforged.md](gear-set-pinnacle-deep-aether-stormforged.md) | ⚠️ condicionado |
| `pinnacle/deep_aether/stratus.json` | `b91395edb8097c80dbec761d822a4016146a4607` | [gear-set-pinnacle-deep-aether-stratus.md](gear-set-pinnacle-deep-aether-stratus.md) | ⚠️ condicionado |

## Cobertura — lote 34 a 43

{"condicionado":10,"parcial":0,"gate a reconciliar":0}; blobs confrontados com árvore pinada; modlist e limites conforme lote anterior.

| Recurso gear_sets | Blob | Ficha | Estado |
|---|---|---|---|
| `pinnacle/eternal_starlight/flowglaze.json` | `b60a9d84ab008f77e45dc296cdc2b59e72e38a23` | [gear-set-pinnacle-eternal-starlight-flowglaze.md](gear-set-pinnacle-eternal-starlight-flowglaze.md) | ⚠️ condicionado |
| `pinnacle/eternal_starlight/starfire.json` | `1aafa09591621cf85424d4759f7e4e808acb6fd5` | [gear-set-pinnacle-eternal-starlight-starfire.md](gear-set-pinnacle-eternal-starlight-starfire.md) | ⚠️ condicionado |
| `pinnacle/eternal_starlight/starlit_diamond.json` | `b3b2fb5fb5b34fa7e1aaab37f277de6dd8f18203` | [gear-set-pinnacle-eternal-starlight-starlit-diamond.md](gear-set-pinnacle-eternal-starlight-starlit-diamond.md) | ⚠️ condicionado |
| `pinnacle/mekanism/refined_glowstone.json` | `7d417e79d1eed0c3cb2c3c8ded1926ee7cba89ab` | [gear-set-pinnacle-mekanism-refined-glowstone.md](gear-set-pinnacle-mekanism-refined-glowstone.md) | ⚠️ condicionado |
| `pinnacle/mekanism/refined_obsidian.json` | `757da6c6a2a43d0fbed939e379f59a9deb03334d` | [gear-set-pinnacle-mekanism-refined-obsidian.md](gear-set-pinnacle-mekanism-refined-obsidian.md) | ⚠️ condicionado |
| `pinnacle/ranged/aether/phoenix.json` | `dfc04c769921c9b7087915eb90f625438f1702c1` | [gear-set-pinnacle-ranged-aether-phoenix.md](gear-set-pinnacle-ranged-aether-phoenix.md) | ⚠️ condicionado |
| `pinnacle/ranged/deep_aether/stormforged.json` | `5c400021e3ddf192f2741342d0752129355e9b58` | [gear-set-pinnacle-ranged-deep-aether-stormforged.md](gear-set-pinnacle-ranged-deep-aether-stormforged.md) | ⚠️ condicionado |
| `pinnacle/ranged/eternal_starlight/flowglaze.json` | `90e4eb6d8d4ce3a7cbe3b25ffa5123d20f084819` | [gear-set-pinnacle-ranged-eternal-starlight-flowglaze.md](gear-set-pinnacle-ranged-eternal-starlight-flowglaze.md) | ⚠️ condicionado |
| `pinnacle/ranged/eternal_starlight/starfire.json` | `f5161305f88da82330c79e6bb286eb4e387a3871` | [gear-set-pinnacle-ranged-eternal-starlight-starfire.md](gear-set-pinnacle-ranged-eternal-starlight-starfire.md) | ⚠️ condicionado |
| `summit/aether/gravitite.json` | `5dc7ecba46267d7ade4b5a1e19879f712a694855` | [gear-set-summit-aether-gravitite.md](gear-set-summit-aether-gravitite.md) | ⚠️ condicionado |

## Cobertura — lote 44 a 53

{"condicionado":9,"parcial":1,"gate a reconciliar":0}; blobs confrontados com árvore pinada; modlist e limites conforme lote anterior. 53/53 recursos com fichas, três certificados Ars, três parciais com targets declarados e demais condicionados ou gates ainda a reconciliar. Cobertura de recursos não equivale a fechamento integral do provider.

| Recurso gear_sets | Blob | Ficha | Estado |
|---|---|---|---|
| `summit/deep_aether/skyjade.json` | `560c9c93a76a32dab22d20371b8b14f9d362b42a` | [gear-set-summit-deep-aether-skyjade.md](gear-set-summit-deep-aether-skyjade.md) | ⚠️ condicionado |
| `summit/deeperdarker/warden.json` | `4b90fd03b75e8d7ce0110fd10f6d49ac9cc787dd` | [gear-set-summit-deeperdarker-warden.md](gear-set-summit-deeperdarker-warden.md) | ⚠️ parcial |
| `summit/eternal_starlight/deepsilver.json` | `e4746941a21981edf4823b74ab6327ea45792e78` | [gear-set-summit-eternal-starlight-deepsilver.md](gear-set-summit-eternal-starlight-deepsilver.md) | ⚠️ condicionado |
| `summit/eternal_starlight/glacite.json` | `c299958dc271d85474c84e0c14911a433de19e90` | [gear-set-summit-eternal-starlight-glacite.md](gear-set-summit-eternal-starlight-glacite.md) | ⚠️ condicionado |
| `summit/eternal_starlight/petal.json` | `c1042b055bb7b566ab07354bbe1fe0c3b3754e19` | [gear-set-summit-eternal-starlight-petal.md](gear-set-summit-eternal-starlight-petal.md) | ⚠️ condicionado |
| `summit/eternal_starlight/thermal.json` | `7264625bfff187877cf203c9d1a15c5a80075fcf` | [gear-set-summit-eternal-starlight-thermal.md](gear-set-summit-eternal-starlight-thermal.md) | ⚠️ condicionado |
| `summit/mekanism/steel.json` | `b19594ec7a54852f88bea1aa8833e1fa7351960f` | [gear-set-summit-mekanism-steel.md](gear-set-summit-mekanism-steel.md) | ⚠️ condicionado |
| `summit/ranged/eternal_starlight/petal.json` | `01cf93ea33b8fcc9db48a370bbe6434831b2cd93` | [gear-set-summit-ranged-eternal-starlight-petal.md](gear-set-summit-ranged-eternal-starlight-petal.md) | ⚠️ condicionado |
| `summit/undergarden/forgotten.json` | `5555caf88c95764d24f21bb25ef784a735c4ea1c` | [gear-set-summit-undergarden-forgotten.md](gear-set-summit-undergarden-forgotten.md) | ⚠️ condicionado |
| `summit/undergarden/utherium.json` | `707cc18a8c3c1adb019cb6e4eb9c5b4725523ac6` | [gear-set-summit-undergarden-utherium.md](gear-set-summit-undergarden-utherium.md) | ⚠️ condicionado |

## Fechamento dos targets declarados

Cataclysm 3.33 source `lender544/new1.20.1@025834103d897b723de7e56b890313949606bb98`, gradle.properties blob 0cfe39fb4a5e431e441c499e1a138b5498da89a8; ModItems blob bd09b758f1e217a52a42b5207330655822cdf624; 5/5 IDs black steel registrados. Deeper and Darker 1.4.1 tag v1.4.1 `KyaniteMods/DeeperAndDarker@f7ba235d078411a1165a8cac184adfe0ccc8cebe`, gradle.properties blob 12cad901295b7355495dc9ff119016dd56d8d197; DDItems blob a085e2f5d4ea77a961f272d6258fc825ef6c89fd; 8/8 IDs Resonarium e 8/8 Warden. Todos os 6 gear sets de targets declarados certificados no escopo de fonte; 47 condicionados por targets não localizados, incluindo os dois gates Mekanism Tools reconciliados. Nenhuma promoção de universo geral, mutação, configuração ou QA físico.
