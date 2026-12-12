# Alex's Mobs Continued — 2.1.13 / 2.3.0

**Checkpoint 11/12/2026 — fechamento técnico:** 159/159 contratos N2 do universo relevante do publisher 2.1.13, conforme [disposição registral e causal](INTERACTION-DISPOSITION-2.1.13.md#fechamento-integral-do-escopo-n2--11122026). [Índice](INDEX.md). Estado físico atual, mutadores e QA não verificados. Merge final condicionado à CI deste HEAD.

Status: `159/159 STATIC_TECHNICAL_CATALOG_ONLY / MODLIST 2.1.13 / HISTORICAL PHYSICAL 2.3.0 / PROVIDER UNIVERSE CLOSED / NO_MUTATION`

**Histórico da branch (07/12/2026):** 81 fichas observadas, 76 certificados primários 2.1.13; 5 parciais. Sea Bear fechado com calendário, spawn e targeting SHA-exatos. Cosmaw, Leafcutter Ant Pupa e Rain Frog fechados com CI 47979244081; gate índice e CI geral do HEAD anterior aprovados. Skunk Spray e Terrapin fechados; Rain Frog aprofundado e whitespace corrigido. Bison Fur Boots, Fly e Sugar Glider fechados com CI 47973045177 e recursos SHA-exatos. Denominador 80→81: Leafcutter Ant Pupa, alteração de dois blocos e inicialização de colônia confirmada em javap histórico SHA-exato. As ações sonoras Bear Dust/Maraca exibem GameEvent.ITEM_INTERACT_START, som, cooldown3 e stat, sem efeito de combate/magia próprio no corpo use; não criar cast individual apenas por som. Fish Oil é produtor de Oiled, não novo efeito. Rainbow Jelly/RainbowUtil, Pigshoes e ovos de Emu/Cockroach ficam candidatos de revisão de consumidores, sem promoção automática de cosmética ou spawning vanilla. Void Worm Beak certificado por reconciliação da factory do bloco e do registro do tipo, com contrato completo do tick e recipe/loot. Denominador 73→80: Blue Jay, Cosmaw, Mantis Shrimp, Mungus, Spectre, Sugar Glider e Terrapin, raízes mecânicas nativas observadas (alerta, resgate, golpe/trabalho, bioma, tração, buff, giro ofensivo); sem certificação automática de componentes. Denominador 70→73: Void Worm Beak (armadilha redstone), Fly (conversão Nether) e Rain Frog (alteração climática) identificados por censo registral e corpo causal SHA-exato; não são apenas candidatos de nome. Quatro pendências anteriores aprofundadas por artefatos existentes. Fechados Falconry Glove e Spiked Turtle Shell (inclui retaliação e buff aquático). Fechados Mimicube e Rock Shell Chestplate. Fechados Ghostly Pickaxe, Shark Tooth Arrow e Banana Slug Slime com evidência exata. Censo registral SHA-exato revelou Frontiersman Cap (certificado), Bison Fur Boots, Spiked Turtle Shell e Sea Bear (parciais); oito pendências anteriores receberam evidência causal adicional. O denominador permanece observado, não universo fechado. Denominador 63→66 por Shark Tooth Arrow, Banana Slug Slime e Skunk Spray, identificados no artefato histórico exato; Tarantula Hawk Elytra certificada. Certificado adicional Rocky Roller; seis fichas parciais aprofundadas por evidência SHA-exata. Fechamento de Enderiophage Rocket, incluindo componente de explosão stock do host, após coleta SHA-exata. As três raízes sobrenaturais estritas são métrica independente. [Índice](INDEX.md) · [Evidência e continuidade](ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). Universo aberto, NO_MUTATION.

## Identidade registrada na modlist atual do sibling

Publisher 2.1.13 matched to physical modlist historically and reconfirmed as the **documented selected JAR** in [modlist do sibling @55d8baa](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md) (commit `55d8baa166cc3660f529f912d7a735623ab40a32`):

- physical row: **#21**;
- JAR: `alexsmobs-2.1.13-neoforge+1.21.1.jar`;
- mod id: `alexsmobs`;
- runtime: `2.1.13`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `50ddafdf3d12b33331e4eecb4ab514ae451baadd`;
- required dependency in the pack: CodxLib 1.6.0+.

Alex's Mobs Continued is cross-domain for the magic catalog: the sibling classifies it as a mobs/exploration provider, but the exact installed artifact exposes one deliberate transmutation action, one Void Worm summoning action and one dimensional-portal action.

## Provência atual e contrato estático (17/11/2026)

A [modlist do sibling @55d8baa](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md) foi localizada e reconsultada: `PROJECT-INSTRUCTIONS/modlist/Mobs/✅-alexs-mobs-continued v2.1.13.md`, JAR `alexsmobs-2.1.13-neoforge+1.21.1.jar`, posição #21, mod ID `alexsmobs`, runtime 2.1.13 e SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`. Isso reconfirma o **estado documentado da modlist atual no GitHub**; não é inspeção presencial do diretório de mods ou teste físico do pack. A versão upstream 2.3.0 foi documentada como lançada e, na auditoria física de 2026-11-29, foi **encontrada instalada** no diretório autorizado; a divergência em relação à modlist 2.1.13 está registrada abaixo.

O índice individual [INDEX.md](INDEX.md) registra **3/3 contratos técnicos estáticos certificados** no recorte semântico observado; o universo integral do provider continua em aberto. A [ficha Dimensional Carver](actions/dimensional-carver-passage.md) tem prova estática da ativação, do portal e da fila de teleporte. A disponibilidade normal ainda depende do Void Worm; o universo integral do mod e as configurações físicas atuais não estão homologados. A auditoria adicional [TransmutationData/NBT/display](../../../../docs/qa/alexsmobs-213-transmutation-data-handoff.md) certifica somente referências estáticas e seus limites, **não** valida perks, hooks ou QA física. `NO_MUTATION` até prova de boundary real.

## Exact publisher-artifact closure

NON-MERGE evidence PR **#511** audits the exact publisher artifact and hard-gates it against the physical pack fingerprint.

Final audit checkpoint used by this catalog:

- audit HEAD: `59cb7ffaba397a84f64d047be4b51096e5a392e7`;
- exact-artifact run: `36949047824` — **SUCCESS**;
- evidence artifact: `11202548934`;
- evidence digest: `sha256:e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d`;
- CurseForge project/file: `1635121 / 8856498`;
- publisher SHA-1: `50ddafdf3d12b33331e4eecb4ab514ae451baadd`;
- publisher SHA-256: `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`;
- bytes: `27,452,738`.

The publisher SHA-1 matches both the historical audit and the current sibling `main@55d8baa` modlist **record**. Actual client/server runtime and compatibility are still `NOT_TESTED`.

The exact artifact contains **5,584 archive entries / 1,270 classes / 4,314 non-class resources / 638 provider-data paths**, including **45 item classes, 27 block classes, 12 tile/block-entity classes and 22 message classes**. Exhaustive signature inspection finds **26 item classes** and **11 block classes** with relevant interaction surfaces.

See [`EXACT-2.1.13-ARTIFACT-AUDIT.md`](EXACT-2.1.13-ARTIFACT-AUDIT.md).

## Semantic-magic result — 3 supernatural roots

Three provider-owned roots satisfy the semantic definition of a deliberate magical/supernatural player action:

1. **Transmutation Table — Item Transmutation** — `COUNTED_EXACT`;
2. **Mysterious Worm — Void Worm Summoning** — `CONDITIONAL`;
3. **Dimensional Carver — Void Portal / Dimensional Passage** — `CONDITIONAL`.

Object-level cards:

- aggregate: [`actions/SUPERNATURAL-ACTION-CARDS.md`](actions/SUPERNATURAL-ACTION-CARDS.md);
- [Transmutation Table — Item Transmutation](actions/item-transmutation.md);
- [Mysterious Worm — Void Worm Summoning](actions/void-worm-summoning.md);
- [Dimensional Carver — Void Portal / Dimensional Passage](actions/dimensional-carver-passage.md).

Individual-card checkpoint: [`INDIVIDUAL-ACTION-CARDS-CHECKPOINT.md`](INDIVIDUAL-ACTION-CARDS-CHECKPOINT.md).

## Why only one is strict

### Transmutation Table

The exact block/menu/server path is directly player-driven: the player inserts an item, selects one of three provider-generated possibilities, pays the configured XP-level cost, the server replaces the input with the selected output and the provider records/rerolls the transmutation state. The exact provider recipe crafts the Transmutation Table from normal reachable ingredients including a Farseer Arm.

This is one parameterized **Item Transmutation** identity. Individual input items, three displayed candidates, rarity tables, XP cost, rerolls and output items are parameters rather than additional spells.

### Void Worm Summoning

`alexsmobs:mysterious_worm` is produced by the exact Capsid recipe from `alexsmobs:mosquito_larva`, and Capsid itself is present in exact Enderiophage loot. However, the exact runtime checks `AMConfig.voidWormSummonable` and `AMConfig.voidWormSpawnDimensions` before spawning the Void Worm after the dropped Mysterious Worm crosses the provider depth condition.

The deployed effective values are not captured in current project evidence. Therefore the summon identity is cataloged but remains **`CONDITIONAL` / +0 strict**.

### Dimensional Carver

The exact item use/channel path creates `EntityVoidPortal`, assigns its attachment/destination/dimension/lifespan and consumes owner durability. This is one dimensional-traversal identity.

The exact crafting recipe requires `alexsmobs:void_worm_eye` and `alexsmobs:void_worm_mandible`, and the exact provider loot surface supplies those only from the Void Worm. Because current normal Void Worm reachability is config-conditioned as above, Dimensional Carver acquisition is also **`CONDITIONAL` / +0 strict** until the deployed summon gate is closed.

## Capsid is not a separate magic denominator

The exact artifact contains **4 Capsid transformation recipes**:

- cod -> Cosmic Cod;
- music disc -> Music Disc Daze;
- mosquito larva -> Mysterious Worm;
- Dimensional Carver -> Shattered Dimensional Carver.

Capsid accepts items and its block entity automatically advances `CapsidRecipe` processing over time. Under the catalog metric this is provider processing/crafting infrastructure, not four player-selected spell identities. It contributes **+0 independent semantic objects**.

## Exact interaction-surface disposition

All 26 item interaction classes and 11 block interaction classes are dispositioned in [`INTERACTION-DISPOSITION-2.1.13.md`](INTERACTION-DISPOSITION-2.1.13.md).

Important exclusions include:

- Blood Sprayer, Hemolymph Blaster, Stink Ray, Pocket Sand and other direct projectile/weapon modes;
- Skelewag Sword shield behavior, Shield of the Deep and Tendon Whip — ordinary weapon/guard/on-hit behavior;
- Squid Grapple and Vine Lasso — grappling/restraint utilities;
- Echolocator — locator/sonar utility rather than a spell identity;
- Ghostly Pickaxe — tool/passive inventory behavior;
- Rainbow Jelly, Fish Oil and other consumable/effect items;
- Straddleboard and Tarantula Hawk Elytra — vehicle/equipment mobility;
- Animal Dictionary, eggs, pupa, Flutter Pot and colony/pet setup items;
- Hummingbird Feeder, anthill/chamber, End Pirate structure controls and environmental blocks;
- Capsid recipe machinery.

## Authority boundary

Alex's Mobs Continued remains authority for Void Worm summon gates/dimensions/depth, entity initialization, portal entity lifecycle, Dimensional Carver targeting/durability, Transmutation Table candidate generation/cost/result/reroll state, Capsid processing and all provider effects/particles/sounds.

Black Arcana catalogs the identities only. It must not spawn a second Void Worm, create a second portal, re-pay/re-consume a transmutation cost or independently settle Capsid recipes.

## Runtime QA remains separate

Catalog closure does not assert assembled-pack runtime PASS. Later QA still includes deployed Alex's Mobs config, CodxLib compatibility, Void Worm summon gate/dimensions, multiplayer/server portal settlement, Transmutation Table loot/config behavior and datapack/recipe overrides.

## Result

**⚠️ Observed publisher semantic inventory documented; no current-pack runtime claim and no provider-wide static closure claim.**

Alex's Mobs 2.1.13 publisher semantic inventory: **3 supernatural roots = 1 strict artifact-scoped + 2 config/reachability-conditional**. The current sibling modlist records 2.1.13; all three observed cards now have bounded static contracts (3/3), while deployed config, provider-universe closure and physical QA remain separately unverified.

Strict semantic delta: **+1**.

## Source drift / gate de integração (2026-10-29)

O fonte público atualmente acessível em `Codx-org/AlexsMobsContinued@e0dda181b999b3df09c4a4f7fd41e55f1b621ed8` declara `mod.version=2.2.3`, não `2.1.13`. A auditoria bytecode do **artefato 2.1.13 hash-matched** permanece válida para identidades, mas parâmetros da revisão posterior **não** são fonte de autoridade para o artefato 2.1.13 certificado. Veja [nota de proveniência](PUBLIC-SOURCE-VERSION-DRIFT-2026-10-29.md).

O [grafo de alcance e contratos de aceitação](EXACT-ARTIFACT-PERK-QA-GATES-2.1.13.md) separa três roots, aquisição e condições de uso; o [manifesto JSON](SEMANTIC-REACHABILITY-GATES-2.1.13.json) registra explicitamente **1 `COUNTED_EXACT` + 2 `CONDITIONAL`**, sem promover 2 gates de Void Worm nem habilitar perks mutadoras ou QA física. A fila alfabética não é alterada nesta tranche.

## Complemento de parâmetros do bytecode 2.1.13 (2026-10-31)

O [mapa de operandos e decisões SHA-exatas](EXACT-CONTROL-OPERANDS-2.1.13.md) documenta os controles observáveis das três fichas individuais: 1,5 bloco de ray trace inicial, cooldowns 40/200 ticks e lifespan inicial 1200 do Carver; `Y < -60` e 25–39 segmentos do Void Worm; clamp 0..2 e fórmula de stack/custo XP da transmutação. O documento delimita cuidadosamente as condições de disparo, sem transportar números da versão-fonte 2.2.3 ou declarar hooks e QA físicos. **Os índices e contadores de certificação permaneciam inalterados àquela data.**

## Divergência de artefato físico (2026-11-29)

A instalação local autorizada contém `alexsmobs-2.3.0-neoforge-1.21.1.jar` (SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`), enquanto a modlist do sibling registra 2.1.13. A divergência foi registrada em [ARTIFACT-VERSION-DIVERGENCE-2.3.0.md](ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) com hashes, metadados e continuidade de offsets nos pontos auditados. As certificações permanecem ancoradas no artefato 2.1.13; valores de release do 2.3.0 não foram transportados para as fichas, nenhuma raiz adicional foi contada e o universo do provider não foi fechado.

## Estado atual do recorte 2.3.0 — 05/12/2026

[Índice atualizado](INDEX.md): 15/37 certificados estáticos observados (11 ações, 4 efeitos); 19/19 registros MobEffect com ficha, quatro encantamentos e dois tipos de dano documentados. Lacunas materiais mantidas nas 22 fichas parciais. O inventário anterior de três raízes sobrenaturais é histórico e não equivale ao recorte atual. [Evidência e continuidade](ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). Universo aberto, sem merge parcial.


**Checkpoint 09/12/2026:** 93/98 N2 no recorte observado da branch canônica, publisher selecionado 2.1.13; cinco parciais (Crimson Mosquito, Crocodile, Giant Squid, Void Worm, Warped Mosco). Main mantém os três N2 históricos. A versão 2.3.0 permanece apenas divergência física histórica, sem transporte de certificados. Complementos causais publicados em ed76b5a; nenhum certificado promovido sem fechamento de lacunas. Universo integral aberto. Sem merge parcial.

**Revisão do recorte amplo — 09/12/2026:** 93/100 N2 na branch; duas raízes PARTIAL novas com corpo comprovado (Dropbear e Tiger), além das cinco anteriores. Universo aberto; veja [disposição](INTERACTION-DISPOSITION-2.1.13.md). Main conserva 3 históricos. Nenhuma alteração de ledger ou promoção de certificado.

**Checkpoint complementar:** Cachalot Whale tem ficha PARTIAL por prova causal de eco e carga. 93/101 N2 observados; 8 parciais, universo aberto. Não confundir as duas raízes independentes (Cachalot e Giant Squid) com dois casts do mesmo evento de captura.

**Checkpoint posterior — 09/12/2026:** 96/101 N2 observados, 30/35 entidades. Crimson Mosquito, Crocodile e Giant Squid têm fechamento estático no recorte delimitado; Dropbear, Tiger e Warped Mosco aprofundados, PARTIAL. Main conserva três históricos; universo amplo permanece aberto.

**Revisão posterior:** Warped Mosco certificado; Capuchin Monkey, Rhinoceros e Straddler PARTIAL com corpo causal SHA-exato; 97/104, 31/38 entidades, universo aberto. Main 3 históricos. Nenhum merge parcial.

**Complemento de inventário:** 104→105 objetos, Stradpole independente por transformação acionada via item (chance .45f, custo, criação e discard condicionado). 97/105 N2, 31/39 entidades, universo aberto. Não contar o Stradpole de ataque duas vezes.

**Checkpoint de continuidade:** 101/105 N2 no recorte observado, 35/39 entidades; Cachalot Whale, Dropbear, Stradpole (transformação) e Tiger certificados; Capuchin Monkey, Rhinoceros, Straddler e Void Worm aprofundados e ainda parciais. Universo integral aberto, main três históricos. Sem merge parcial.

**Checkpoint posterior:** 105/105 contratos observados N2; 39/39 entidades observadas. Fechados Capuchin Monkey, Rhinoceros, Straddler e Void Worm. Universo amplo ainda aberto, triagem bounded_candidate_triage em curso; não declarar provider integralmente fechado nem fazer merge parcial.

**Triagem do recorte amplo:** 105/111 certificados, 39/45 entidades; seis novas fichas PARTIAL (Bison, Endergrade, Murmur, Platypus, Underminer, Warped Toad), todas com corpos comprovados. Universo aberto; main três históricos.

**Checkpoint 10/12/2026:** 110/111 N2 observados, 44/45 entidades; Platypus, Endergrade, Murmur, Underminer e Warped Toad certificados, Bison parcial por lifecycle/cooldown. [Disposição residual do censo](INTERACTION-DISPOSITION-2.1.13.md#disposição-residual-por-registro--10122026-revisão-do-recorte-amplo) separa os 48 IDs de entidade ainda não classificados da contagem semântica. Modlist 2.1.13; universo aberto, main três históricos; nenhum merge parcial.

**Checkpoint Bison — 10/12/2026:** 111/111 contratos N2 certificados no recorte observado, 45/45 entidades observadas. Coleta 48464340145 SUCCESS, artifact 16361868835 verificado; cinco etapas de evidência preservadas na ficha. Universo ainda aberto pela disposição residual; não confundir 100% observado com 100% integral, não fazer merge parcial.

**Checkpoint residual — 10/12/2026:** coleta 48465031451 SUCCESS, artifact 16363207583 com digest conferido. Seis raízes independentes comprovadas e fichas parciais criadas: Alligator Snapping Turtle, Anteater, Bone Serpent, Caiman, Centipede Head e Crow. Denominador observado 111→117, 111 certificados preservados (45/51 entidades); universo aberto. Não confundir inclusão por corpo causal com conclusão N2.

**Checkpoint residual II — 10/12/2026:** mais seis raízes independentes comprovadas, fichas PARTIAL: Emu, Flying Fish, Frilled Shark, Froststalker, Gazelle, Gelada Monkey. 111/123 N2 (45/57 entidades), denominador ampliado por corpo causal, nenhum certificado reaberto. Coleta focalizada nos doze parciais; universo aberto.

**Checkpoint residual III — 10/12/2026:** quatro novas raízes comprovadas e fichas PARTIAL (Gorilla, Grizzly Bear, Hummingbird, Komodo Dragon). Jerboa: produtor/remoção do Fleet Footed já certificado e demais ramos observados de cura/befriended e feedback de salto, sem nova raiz independente comprovada. Hammerhead Shark: CirclePreyGoal identificado, aguarda corpo antes de materializar. 111/127 N2, 45/61 entidades; universo aberto.


**Checkpoint 10/12/2026:** Emu, Gelada Monkey e Froststalker certificados; seis fichas parciais anteriores aprofundadas; seis novas raízes parciais (Orca, Raccoon, Rattlesnake, Roadrunner, Seagull, Tasmanian Devil) comprovadas por corpo causal. 125/138 N2 observados, 58/71 entidades. Main três históricos, universo integral aberto, sem merge parcial. [Disposição](INTERACTION-DISPOSITION-2.1.13.md).


**Checkpoint 10/12/2026:** cinco novas raízes parciais (Seal, Shoebill, Skelewag, Snow Leopard, Toucan), comprovadas por corpo causal; 125/143 N2 observados, 58/76 entidades. Main três históricos, universo integral aberto, sem merge parcial. [Disposição](INTERACTION-DISPOSITION-2.1.13.md).


**Checkpoint 10/12/2026 — fechamento residual:** Crow e Maned Wolf certificados no publisher 2.1.13 a partir de artifact 16457616914/CI 48646291697 SUCCESS (ZIP/JSON rehashados); Anteater, Gorilla, Grizzly Bear e Komodo Dragon aprofundados. 127/143 contratos N2 observados, 60/76 entidades; universo integral aberto e main 3 históricos; sem merge parcial.


**Checkpoint 10/12/2026 — recursos SHA-exatos:** Anteater e Komodo Dragon certificados após validação dos recursos de tag e do filtro/settlement de pickup; Leafcutter Ant, Gorilla e Grizzly Bear aprofundados sem promoção antecipada. 129/143 N2 observados (62/76 entidades), main três históricos, universo aberto. BANANAS upstream divergente rejeitada. Nenhum merge parcial.
