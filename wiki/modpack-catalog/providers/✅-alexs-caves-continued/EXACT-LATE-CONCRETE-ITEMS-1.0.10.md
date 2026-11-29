# Late concrete item families — descoberta 1.0.10

**STATIC_DISCOVERY_ONLY / NO_MUTATION / NOT_CERTIFIED / NOT_TESTED.** Base main `9eeb5db432e5c9c552e8866214d34ec9fd20da73`, modlist sibling #19, publisher `alexscaves-1.0.10-neoforge+1.21.1.jar`, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`, 75.279.314 bytes. Novo replay pendente. Não há dump da instalação nem confirmação de runtime.

## Roster de classes físicas selecionadas

- `server/item/SackOfSatingItem`
- `server/item/SeekingArrowItem`
- `server/item/SharpenedCandyCaneItem`
- `server/item/SodaBottleRocketItem`
- `server/item/SubmarineItem`
- `server/item/SweetishFishBucketItem`
- `server/item/tooltip/SackOfSatingTooltip`

## Factories diretas previamente seladas

| ID | Owner | Factory | Code SHA-256 |
|---|---|---|---|
| `alexscaves:purple_soda_bottle_rocket` | `SodaBottleRocketItem` | `ACItemRegistry.lambda$static$191` | `4dc589cd486b67dc65677e0388911cb53182ffdfb49ca2459bf226a07bb96d72` |
| `alexscaves:sack_of_sating` | `SackOfSatingItem` | `ACItemRegistry.lambda$static$183` | `9dcd9c444f05df03a91cce7f516726bc079f55db87d018ef5a704b5d83365d9b` |
| `alexscaves:seeking_arrow` | `SeekingArrowItem` | `ACItemRegistry.lambda$static$18` | `f8ce2e07f40753612f56ebe56edb49e12174a8c1042dbf16864db018597cf438` |
| `alexscaves:sharpened_candy_cane` | `SharpenedCandyCaneItem` | `ACItemRegistry.lambda$static$172` | `8566af6220458047a5bcd4b371172601c61fac9f8574338bf463d0220a9469f1` |
| `alexscaves:submarine` | `SubmarineItem` | `ACItemRegistry.lambda$static$98` | `230455d831544af1585d3aa7b09b67eae3496a0ea6e124691121a4427c13f618` |
| `alexscaves:sweetish_fish_blue_bucket` | `SweetishFishBucketItem` | `ACItemRegistry.lambda$static$151` | `2cf146833c4613f3c6038bd925527e834d419dad1399b796fa484062d7341773` |
| `alexscaves:sweetish_fish_green_bucket` | `SweetishFishBucketItem` | `ACItemRegistry.lambda$static$150` | `a90039a60a0bc10b2d11d2ccc0faa534b6c9e1bc6dc48daf9f42f409fae8a3d1` |
| `alexscaves:sweetish_fish_pink_bucket` | `SweetishFishBucketItem` | `ACItemRegistry.lambda$static$153` | `b679636ea7c47b3b75cebed47103963c4c5088e28c3e89d1d572e5bbea20c813` |
| `alexscaves:sweetish_fish_red_bucket` | `SweetishFishBucketItem` | `ACItemRegistry.lambda$static$149` | `ef1b8448d9d33e5c71ab2d445960e3321419a7113df99662978c5bb17b49dfe2` |
| `alexscaves:sweetish_fish_yellow_bucket` | `SweetishFishBucketItem` | `ACItemRegistry.lambda$static$152` | `55645415c36c0551bd0e31b7bafcc45d52cdd5d7ecd1107c5ed0e48e936b6d79` |

[Registro](systems/item-registry.md). Owners sem factory direta nessa tabela são helpers/abstrações ou consumidores que requerem reconciliação separada. Não presumir que um owner equivale a um novo objeto ou raiz semântica. Itens de arremesso existentes podem já ter fichas; nenhuma duplicação automática.

## Recorte e validação

[Probe](../../../../docs/qa/alexscaves_1010_late_concrete_items_probe.py) fixa o artefato e roster de 1555 classfiles, Code das factories, todos os corpos próprios das classes selecionadas, censo tipado e janelas de consumidores, JSONs por filename. [Workflow](../../../../.github/workflows/alexscaves-1010-late-concrete-items.yml) exige dois replays idênticos. O relatório distingue owners abstratos/interfaces e helpers; consumidores e recursos indiretos podem escapar do recorte, sem fechar universo. Não copia implementação de terceiros.

SackOfSatingItem e tooltip: custos alimentares, inventário, estado e sincronização; SeekingArrowItem: construção, targeting e entidade downstream; SharpenedCandyCaneItem: ataques, atributos e custos; SodaBottleRocketItem: ativação, projétil e movimento; SubmarineItem: posicionamento, spawn, autoria e lifecycle; SweetishFishBucketItem: cinco factories, variante, bucket data, spawn e consumidores.

Sem novas fichas ou certificados, sem alteração dos índices compartilhados e sem Stage promotion nesta proposta; integração somente após CI e consolidação com a PR #1233.

## Resultado observado

Run 45794089694/job 139820167569, HEAD `27c5bbc7780abbb2efe9bf2c4db615be5d0e7b3c`, 42 declarações (32 próprias e 10 factories), 11 owners tipados, 35 JSON, 8 checks e dois replays de 425337 bytes SHA-256 `aa6b3b052b975590f56dd2fa62773fe907346495093ef1842b0405de17b585a2`. [CI](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45794089694/job/139820167569). Dez fichas parciais, incluindo cinco variantes de Sweetish Fish; tooltip de SackOfSating reconciliado como componente, não raiz. Cada ficha fixa métodos e parâmetros; nenhuma certificação.

- [Sack Of Sating](items/sack-of-sating.md)
- [Seeking Arrow](items/seeking-arrow.md)
- [Sharpened Candy Cane](items/sharpened-candy-cane.md)
- [Purple Soda Bottle Rocket](items/purple-soda-bottle-rocket.md)
- [Submarine](items/submarine.md)
- [Sweetish Fish Red Bucket](items/sweetish-fish-red-bucket.md)
- [Sweetish Fish Green Bucket](items/sweetish-fish-green-bucket.md)
- [Sweetish Fish Blue Bucket](items/sweetish-fish-blue-bucket.md)
- [Sweetish Fish Yellow Bucket](items/sweetish-fish-yellow-bucket.md)
- [Sweetish Fish Pink Bucket](items/sweetish-fish-pink-bucket.md)

## Continuação delimitada — alimentação e transporte pendentes

Base main `e0a65eb6de8164260702ef1076e22b1fda2e7b8d`, #1272 merged com 80/80 checks. O relatório original permanece selado. Modo opcional `--remaining-output` no mesmo auditor/workflow seleciona os quatro tipos de entidade dos oito baldes pendentes por field/handle de registry, fronteiras nativas de captura/soltura, persistência e variante, factories de item/suppliers de fluido e recursos por ID; reutilizar a engine distribuída comprovada nas fichas Gossamer e Radgill. Para Sack of Sating, seleciona os campos de tags e bridges ACCompat pertinentes; para Serene Salad, consumidores de estado de montaria/domesticação/relaxamento dos três callbacks específicos já identificados no censo de Primordial Soup. Coleta ainda não executada; não presumir métodos ou dispatch pela seleção. Saída suplementar tem replay e orçamento próprios. Seething Stew é o único novo candidato deste checkpoint por reuso causal comprovado dos relatórios anteriores. Sem novo workflow, gameplay, hook ou alteração de universo. NO_MUTATION / NOT_TESTED.

## Resultado do replay suplementar — 29/11/2026

[Run 46260761526/job 141339665935](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46260761526/job/141339665935), HEAD `2762f03dcb7642a25b8ac03a8dd5c6d1b9479b3b`: job específico success, dois relatórios de 1.015.471 bytes SHA-256 `1089efda576c05ba885a838739ce6ba5d3ac761b0509536a6488c28cac6427e7`; relatório histórico 425.337 bytes e seu digest passaram. 13 owners projetados, 120 registros de método distintos e 28 recursos decodificados. Modlist sibling `95115406c2b8ec3b87b4e67a3be75dd474d31ca9` confirma #001 21.1.250 e #019 1.0.10. CI geral falhou no índice global: 643/2497 arredonda para 25.8%, não 25.7%; corrigido junto ao novo checkpoint com a fórmula do gerador. Sem relaxar gate.

Quatro novos candidatos: [Sea Pig Bucket](items/sea-pig-bucket.md), [Serene Salad](items/serene-salad.md), [Trilocaris Bucket](items/trilocaris-bucket.md), [Tripodfish Bucket](items/tripodfish-bucket.md), além de Seething Stew. Para água, reuso do contrato distribuído 21.1.250 de Gossamer: supplier WATER comprovado, captura e fallback eager, soltura/dispenser, custos e persistência. Trilocaris escreve BUCKET_ENTITY_DATA por default save e o callback de load recebe CUSTOM_DATA; não presumir round-trip de componentes ou perda física. Para salad, os callbacks de Atlatitan (montaria temporária), Tremorsaurus (tentativas de tame) e Vallumraptor (tame condicionado a relaxamento) foram reconciliados com seus estados e NBT.

**Pendências causais delimitadas:** Sack of Sating tem leitura/gravação CUSTOM_DATA, FOOD e tags comprovadas; a chamada returnsBowl usa lambda$returnsBowl$3, ainda não projetada nesta saída. Os cinco Sweetish Fish usam captura com PURPLE_SODA_BUCKET, fonte própria, FishBucketTag e override de cor após load; falta o corpo de PurpleSodaFluidType para avaliar vaporização e o switch map de captura com GummyColors.fromOrdinal. Não certificar por nome ou transpor comportamento de água/ácido. A próxima coleta precisa apenas desses poucos corpos, não repetir a análise inteira dos baldes. Seeking Arrow e demais objetos continuam parciais. 172/184, 69/81 itens, 397/2497 globais na branch, 12 pendentes; NO_MUTATION / NOT_TESTED; CI final e merge obrigatórios.

## Replay final da projeção tail — 29/11/2026

[Run 46261925016/job 141343319988](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46261925016/job/141343319988), HEAD `56523940e2be904c762be6b952c5d93d19f00411`: job e steps success; tail de 129.184 bytes, SHA-256 `63e71736d615e2ed13cba837f3935eebeacaedbf78b628809b6d7702749c1ccb` idêntico nos dois replays (cmp), report.json 425.337 bytes e remaining.json 1.015.471 bytes com os selos anteriores reproduzidos. Artifact 15310238423 contém os três relatórios. Nenhum novo auditor. Modlist #001/#019 confirmada em 95115406c2b8ec3b87b4e67a3be75dd474d31ca9.

Cinco fichas individuais de transporte Purple Soda candidatas: [blue](items/sweetish-fish-blue-bucket.md), [green](items/sweetish-fish-green-bucket.md), [pink](items/sweetish-fish-pink-bucket.md), [red](items/sweetish-fish-red-bucket.md), [yellow](items/sweetish-fish-yellow-bucket.md). O switch map, ordinal clamp, captura PURPLE_SODA_BUCKET, CUSTOM_DATA/FishBucketTag, override de cor após load e vaporização ultraWarm com pedido de AIR estão fechados no escopo estático; a engine genérica 21.1.250 foi reutilizada, não o ramo WATER. Sack of Sating recebe a prova de returnsBowl e das tags físicas e mantém parcial somente pela fronteira de clique/slot/dispatch e settlement. 177/184 observados, 74/81 itens, 402/2497 globais candidatos, sete parciais; zero novos objetos/raízes. Próximo: Sack of Sating (somente fronteira restante), Seeking Arrow, Sharpened Candy Cane, Spelunkie, Submarine, Unrefined Waste, Waste Drum. CI final e merge obrigatórios, sem QA física ou mutação.

## Continuidade das sete fichas parciais — 29/11/2026

A [prova distribuída existente](EXACT-FOOD-STATUS-SETTLEMENT-21.1.250.md) já demonstra FoodData.eat/add, Player.addItem/drop e settlement alimentar; [dispatcher](systems/ticking-item.md) comprova caminho estático de inventário. Três fichas aprofundadas sem reabrir certificados. Complemento --remaining-only no auditor existente seleciona lacunas dos sete itens, sem mudança de universo (177/184, 74/81 itens, 402/2497 globais candidatos). Falha documental X-Ray [run 46263091784](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46263091784) exigiu frase canônica "177/184 contratos estáticos entre fichas observadas"; corrigida sem editar teste. [CI geral 46263091468](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46263091468): verify success; companion smoke falhou na resolução Maven Central de Gson 2.10.1 (HTTP 429), não falha funcional demonstrada do runtime. Reexecutar gates no novo HEAD. Sem nova certificação ou QA física.

## Resultado e reconciliação — 29/11/2026

[Prova complementar distribuída](EXACT-FOOD-STATUS-SETTLEMENT-21.1.250.md), run 46264111457/job 141350103530 success, 1842358 bytes SHA 42f123241f2552d1cdbcbebdb56bd61e603c4263cea1863a671bb4665c93d5e5, replays idênticos e selo antigo preservado. Quatro contratos estáticos candidatos e três fichas aprofundadas. Main 7070f766a02fc21d9f08bd555898e3ee00c80172 incorpora #1274, dez contratos e dez fichas Apprentice; todos os 402 certificados canônicos e dez adições anteriores desta branch preservados. Global candidato 416/2507, 181/184 observados, 78/81 itens. Nenhuma mudança de universo local. Próximos Spelunkie, Submarine, Waste Drum; apenas lacunas residuais. CI final e merge obrigatórios. NO_MUTATION.
