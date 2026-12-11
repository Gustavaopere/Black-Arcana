# Alex's Mobs Continued 2.1.13 — interaction disposition

Status: `37/37 EXACT-CURRENT INTERACTION CLASSES DISPOSITIONED`

The exact artifact audit found **26 item classes** and **11 block classes** with interaction signatures relevant to player-action triage. This table classifies every one against the semantic-magic rule.

## Item interaction classes

| # | Exact class | Surface | State | Disposition |
|---:|---|---|---|---|
| 1 | `AMBlockItem` | `use, useOn` | `EXCLUDED` | generic provider block-item placement/interaction plumbing |
| 2 | `ItemAnimalDictionary` | `use, interactLivingEntity` | `EXCLUDED` | documentation/bestiary UI |
| 3 | `ItemAnimalEgg` | `use` | `EXCLUDED` | ordinary creature egg/spawn lifecycle |
| 4 | `ItemBearDust` | `use` | `EXCLUDED` | feedback/cooldown utility with no supernatural settlement root |
| 5 | `ItemBloodSprayer` | `use, onUseTick` | `EXCLUDED` | primary ranged weapon mode |
| 6 | `ItemCosmicCodBucket` | `use` | `EXCLUDED` | bucket placement/release utility |
| 7 | `ItemDimensionalCarver` | `use, releaseUsing, onUseTick` | `CONDITIONAL` | one exact dimensional-portal action; owner acquisition depends on config-gated Void Worm reachability |
| 8 | `ItemEcholocator` | `use` | `EXCLUDED` | locator/sonar utility even though it spawns provider echo entities |
| 9 | `ItemEnderiophageRocket` | `use, useOn` | `EXCLUDED` | rocket/projectile utility rather than semantic magic |
| 10 | `ItemFishOil` | `use, finishUsingItem` | `EXCLUDED` | consumable/effect action |
| 11 | `ItemFlutterPot` | `useOn` | `EXCLUDED` | pet/container setup |
| 12 | `ItemGhostlyPickaxe` | `inventoryTick` | `EXCLUDED` | tool/passive inventory behavior |
| 13 | `ItemHemolymphBlaster` | `use, onUseTick` | `EXCLUDED` | primary ranged weapon mode |
| 14 | `ItemLeafcutterPupa` | `useOn` | `EXCLUDED` | colony/mob setup |
| 15 | `ItemMaraca` | `use` | `EXCLUDED` | sound/creature interaction utility |
| 16 | `ItemMysteriousWorm` | `onEntityItemUpdate` | `CONDITIONAL` | one exact Void Worm summon root gated by deployed summon boolean/dimension config |
| 17 | `ItemPocketSand` | `use` | `EXCLUDED` | ordinary projectile/weapon utility |
| 18 | `ItemRainbowJelly` | `finishUsingItem, interactLivingEntity` | `EXCLUDED` | consumable/cosmetic effect application |
| 19 | `ItemShieldOfTheDeep` | `use` | `EXCLUDED` | shield/guard behavior |
| 20 | `ItemSkelewagSword` | `use` | `EXCLUDED` | ordinary sword shield/block use |
| 21 | `ItemSquidGrapple` | `use, releaseUsing, onUseTick` | `EXCLUDED` | grappling/mobility utility |
| 22 | `ItemStinkRay` | `use, releaseUsing` | `EXCLUDED` | primary ranged weapon mode |
| 23 | `ItemStraddleboard` | `use` | `EXCLUDED` | vehicle placement/mobility |
| 24 | `ItemTarantulaHawkElytra` | `use` | `EXCLUDED` | equipment/glide utility |
| 25 | `ItemTendonWhip` | `hurtEnemy` | `EXCLUDED` | on-hit weapon behavior |
| 26 | `ItemVineLasso` | `use, releaseUsing, onUseTick, inventoryTick` | `EXCLUDED` | capture/restraint utility |

## Block interaction classes

| # | Exact class | Surface | State | Disposition |
|---:|---|---|---|---|
| 1 | `BlockBananaPeel` | `entityInside` | `EXCLUDED` | passive environmental trap |
| 2 | `BlockBananaSlugSlime` | `entityInside` | `EXCLUDED` | environmental material effect |
| 3 | `BlockCapsid` | `useItemOn` | `EXCLUDED` | four recipe-defined automatic processing transformations; not standalone casts |
| 4 | `BlockEndPirateAnchor` | `entityInside` | `EXCLUDED` | structure/environment interaction |
| 5 | `BlockEndPirateDoor` | `useItemOn` | `EXCLUDED` | structure door control |
| 6 | `BlockEndPirateShipWheel` | `useItemOn` | `EXCLUDED` | structure control/decor interaction |
| 7 | `BlockHummingbirdFeeder` | `useItemOn` | `EXCLUDED` | feeding/farming utility |
| 8 | `BlockLeafcutterAntChamber` | `useItemOn` | `EXCLUDED` | colony-management surface |
| 9 | `BlockLeafcutterAnthill` | `useItemOn` | `EXCLUDED` | colony-management surface |
| 10 | `BlockSkunkSpray` | `useItemOn` | `EXCLUDED` | environmental/cleaning interaction |
| 11 | `BlockTransmutationTable` | `useItemOn` | `COUNTED_EXACT` | one player-selected server-settled item-transmutation action |

## Accounting

- exact interaction classes dispositioned: **37/37**;
- semantic supernatural roots represented here: **3**;
- `COUNTED_EXACT`: **1**;
- `CONDITIONAL`: **2**;
- all remaining interaction classes: **EXCLUDED**.

Method presence is not counted mechanically. Projectiles, weapons, locators, consumables, pet/colony setup, vehicles, equipment, generic block control and automatic processing remain outside the semantic-magic numerator unless they establish a discrete supernatural player action.


## Revisão do escopo amplo N2 (07/12/2026)

A disposição de 37 classes acima encerra apenas o recorte semântico de ações sobrenaturais; não pode excluir por si só mecânicas de combate, mobilidade e mundo úteis a perks. O artefato histórico 11202548934 foi recuperado e teve ZIP SHA-256 recalculado igual a e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d. Três objetos independentes anteriormente ausentes do catálogo amplo passam de candidatos a fichas PARTIAL: [Shark Tooth Arrow](actions/shark-tooth-arrow.md), [Banana Slug Slime](blocks/banana-slug-slime.md), [Skunk Spray](blocks/skunk-spray.md) (inclui Stink Bottle como produtor, não segunda raiz). Denominador observado 63→66; nenhum desses novos objetos recebe certificado automaticamente. Fish Oil é produtor já documentado de [Oiled](effects/oiled.md); não duplicar apenas por ser consumível. Shattered Dimensional Carver tem variante documentada na ficha do portal. Bear Dust/Maraca usam game event, som, cooldown e estatística; verificar consumidores externos relevantes antes de decidir inclusão, sem tratar feedback como poder. Rainbow Jelly, Pigshoes, End Pirate Anchor e outras criaturas/equipamentos permanecem candidatos a triagem funcional; não somar candidatos não comprovados. Universo amplo permanece aberto; census exato foi solicitado no mesmo coletor do provider.

## Triagem focal de itens e raízes de criaturas — 08/12/2026

Reutilização read-only do publisher **2.1.13** (SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`), selecionado pela modlist #21. Dois ZIPs de evidência recuperados nesta sessão e hashes recalculados: [artifact 11202548934](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934), SHA-256 `e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d`, arquivo `javap-all-item-bytecode.txt`; [artifact 16133531857](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47979244081/artifacts/16133531857), ZIP `4725cc2a8ff1b664a5361ad3144bda95793d19f8ff1dc98671cab60472c00817`, JSON `e7983acfb3a3b1c8049fc7ceae1e4bb2ce51a40b321dfe837e66d69cd97a4fb8`, `registry_census` (346 classfiles selecionados, 608 caminhos de dados, três registries; não é censo integral de comportamento).

### Fronteiras verificadas nos corpos de itens

- **Rainbow Jelly** (`alexsmobs:rainbow_jelly`, AMItemRegistry.<clinit> @2206–2217): `ItemRainbowJelly.interactLivingEntity(ItemStack,Player,LivingEntity,InteractionHand)InteractionResult` compara tipo do stack com tipo do alvo @0–12; somente se diferentes solicita `RainbowUtil.setRainbowType` @18, partículas, ITEM_INTERACT_START @205 e som @217; consome uma unidade se não criativo @220–229, retorna SUCCESS @235; tipo igual retorna PASS @239. `finishUsingItem` @5 solicita o mesmo setter no consumidor e chama `LivingEntity.eat` @18 somente se `AMCompat.isEdible` @9 verdadeiro; `getUseDuration(ItemStack)I` retorna 64 ticks se edible, senão 0. Nenhum dano, cura, efeito MobEffect ou atributo diretamente solicitado nesses corpos. Não concluir ausência de efeitos indiretos sem `RainbowUtil.setRainbowType(LivingEntity,int)V` (Code SHA-256 `1a6d693f94393940f5ba01bfb4ab861dc3b5333401c2586f4561eaac888e2548`) e seus leitores. **Candidato condicionado**, não nova raiz certificada.
- **Pigshoes** (`alexsmobs:pigshoes`, registro @2024–2035): classfile `70dd61cc440adeac63ab9b454b0a6aac7c27505747aa7a31497f795a1eb5d300`. Os únicos overrides além do construtor são `getEnchantmentValue()I` (retorna 1) e `isEnchantable(ItemStack)Z` (retorna true). Isso não demonstra efeito de mobilidade nem ausência de consumidor externo. Censo inclui `data/alexsmobs/loot_modifiers/pigshoes.json`. **Candidato**: resolver leitores tipados de PIGSHOES e o recurso de loot antes de decidir; não contar um objeto só pela possibilidade de encantamento.
- **Ovos de Emu/Cockroach**: `ItemAnimalEgg.use(Level,Player,InteractionHand)InteractionResultHolder` cria no servidor EntityEmuEgg se identidade do item igual a EMU_EGG @65–88; caso contrário EntityCockroachEgg @91–100. Define stack @106, pede lançamento com pitch/yaw do jogador, offset 0, velocidade 1.5 e inaccuracy 1 @109–124; solicita addFreshEntity @130 (retorno descartado), registra ITEM_USED @142 e reduz stack em 1 se não instabuild @145–158. Registro EMU_EGG @1520–1531 e COCKROACH_OOTHECA @1310–1321. Não presumir comportamento no impacto igual ao ovo vanilla: consumidores de colisão e nascimento são fronteira restante. **Componentes de reprodução/projétil candidatos**, não contar duas magias pela seleção de tipo.
- **Flutter Pot**: `ItemFlutterPot.useOn(UseOnContext)InteractionResult` solicita `placeFish` somente no servidor @10–27, reduz stack em 1 se retorno true e jogador ausente ou não criativo @30–55; retorna sidedSuccess no servidor mesmo quando placeFish retorna false, PASS no cliente @66–69. `placeFish(ServerLevel,ItemStack,BlockPos)Z` @0–26 solicita spawn FLUTTER com MobSpawnType.BUCKET e flags true/false; somente EntityFlutter não nulo permite retorno true; se tag FlutterData existe, chama `AMCompat.readAdditionalFrom` @69. `emptyContents` retorna false. Trata-se de produtor de recolocação/estado da criatura, não efeito de combate independente demonstrado. Não contar o pote separadamente de eventual ficha de Flutter sem comprovar outra raiz.
- **Catfish Bucket**: `ItemCatfishBucket.checkExtraContent(Player,Level,ItemStack,BlockPos)V` somente se ServerLevel @0–4 resolve CATFISH @7–15 e delega `ItemModFishBucket.spawnFish` @25, seguido de ENTITY_PLACE @35. As três identidades small/medium/large_catfish_bucket constam no registry @2318–2357. Não contar variantes de tamanho como três poderes; resolver a cadeia de transporte e deglutição no objeto Catfish.

### Candidatos de criatura ancorados no censo, sem promoção

| Raiz candidata | Identidade exata / prova de superfície | Coleta material necessária |
|---|---|---|
| Catfish | AMEntityRegistry string catfish @1630; EntityCatfish class SHA-256 `b8b70e534bbc95311da7511125e5fc04bf07bddf277b869fc867d1ca29cb6933`; `swallowEntity(Entity)Z`, `canSpit()Z`, `spit()V`, `saveToBucketTag(ItemStack)V`, `loadFromBucketTag(CompoundTag)V` | corpos, gatilhos e filtros de deglutição/expulsão, conservação do alvo/itens e fronteira de bucket; não presumir valores do dossiê |
| Flutter | registry flutter @1409; class SHA-256 `0fed794884122deff5aa67aa6e203652fa71d29c783cf261da3b1bff7e289642`; `spit(LivingEntity)V`, `setupShooting()V`, `getFishBucket()ItemStack` | ataque, projectile consumer, seleção do alvo, interação/tame e persistência; Pot já tem produtor comprovado acima |
| Kangaroo | registry kangaroo @933; class SHA-256 `07c38ab3ec6b5ca550e0ec1f893d5f89dc8b6a3e641e3be6526b664b59320073`; `getDamageForItem(ItemStack)D`, `getProtectionForItem(ItemStack,EquipmentSlot)D`, `resetKangarooSlots()V` | equipar/selecionar itens, modificadores, ataque/dano e desgaste; o único corpo retido no grupo candidate_gameplay_producers, handleLeashAtDistance, não comprova estes efeitos |

A triagem não modifica as 81 fichas observadas nem os 76 certificados existentes no HEAD `4ea44f3d229e18fd042670ad56318825410c7368`. Os candidatos permanecem fora do denominador até comprovação de raiz independente no escopo amplo; não reabrir as fichas válidas. A reprodução usa o auditor histórico do PR #511 e `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD `593a909ac2d3853bf9cedc5625c3e9d227db4683`. Não usar semelhança com 2.3.0 como identidade, nem converter signatures em certificações. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`. Universo integral aberto.

## Revisão do censo — 08/12/2026 (81→85 raízes observadas)

Os corpos SHA-exatos nos grupos census_candidate_contracts/consumers comprovam quatro novos objetos amplos: [Catfish](entities/catfish.md) (atração, engolir, expulsar), [Flutter](entities/flutter.md) (Pollen Ball dirigido), [Kangaroo](entities/kangaroo.md) (seleção de equipamento para combate) e [Tusklin](entities/tusklin.md) (modulação da montaria por Pigshoes). Todos PARTIAL, não novos casts estritos. Pigshoes é produtor da raiz Tusklin. RainbowUtil.setRainbowType Code 1a6d693f94393940f5ba01bfb4ab861dc3b5333401c2586f4561eaac888e2548 grava RainbowTypeAlexsMobs em Citadel tag e envia PropertiesMessage; leitores tipados encontrados LayerRainbow (render) e ServerEvents (sponge remove tipo, custo 1 e devolve wet sponge), não dano/atributo; excluir efeito cromático isolado do recorte amplo de poderes, sem negar utilidade cosmética ou efeitos genéricos de alimentação. EntityEmuEgg.onHit Code 5aa8d0b468c08d080c2d9667c9c947cc88a9143631aecd6d05549e6d6c52fb1b servidor: 1/8 tenta nascimento, se positivo 1/32 tenta 4, senão 1; idade −24000, não garante addFreshEntity; EntityCockroachEgg.onHit 3adaa7526e6fc9256a4384309a8d5de4712794cf554f9c7e1ec9325d0f4ae7af servidor tenta nextInt(3) nascimentos, finalizeSpawn TRIGGERED, restrictTo(pos,20), idade −24000. São reprodução por ovo, não ataque/controle de combate independente demonstrado, não elevar a magias. End Pirate Anchor ainda candidato: entityInside delega climbChain, somente LivingEntity em PIECE=CHAIN, horizontalCollision e !isInWater; zera fallDistance, X/Z clamp ±.15000000596046448, Y=.3; isLadder/isScaffolding testam CHAIN. Resolver identidade do registry e lifecycle do bloco antes de inclusão. Fichas do recorte 78/85 N2, universo aberto. CI [48070535757](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48070535757) SUCCESS no HEAD `a223f212b966b27e61783628215b529405a2568b`. Artifact 16172952872, ZIP SHA-256 `40a5be6ed4a4556ef3e8fd57e7ec654bdc5184519ae81454f60ce2b5cc7bdfda`, interoperability-followup.json SHA-256 `3429026ff96b8d3fb1395c23be7c184605ffadb75f1dc3762216b17ededa98d5`; host artifact 16173267999 ZIP SHA-256 `b49778ca0303bc73378ab2fac63878d343c7e3da6c7165b85db5de2fef80a7a8`, host-followup.json SHA-256 `f67ede3ebcf19d1627b93b9f1cd95054916cba47bcb5998927115fa5d27466ea`. Ambos ZIPs e JSON recalculados nesta sessão, ZIPs conferem com digest Actions. Publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` e `--host-followup-output` no HEAD citado. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

## Triagem adicional do censo — 08/12/2026

Artifact 16188131615: additional_gameplay_candidates contém corpos de Anaconda (constrição, tick @148–443), Bunfungus (lançamento e slam, tick @431–681), Cosmic Cod (teleportIn, teleporte coletivo, cancelamento de evento), Crimson Mosquito (spit e consumo de bloodLevel), Crocodile (deathroll e escudo), Elephant (triggerCharge e launch), Enderiophage (rideTick parasitismo/roubo de olho), Farseer (ray de laser), Giant Squid (holdTime e dano periódico), Laviathan (montaria/tack), Void Worm (portal de boss e wormAttack), Warped Mosco (spit de Hemolymph). Raízes amplas com corpo próprio, não casts estritos; ainda precisam fichas e inclusão de denominador, não contabilizar como certificadas. MudskipperAIAttack registrado, corpo pendente. BlockEndPirateAnchor tem corpo de climbChain, porém não consta no AMBlockRegistry.<clinit> (Code 626cf9194a508ec0d7c90385bb9781b05a5a47e1e5739e2e0460eec78c20a316, 105 linhas selecionadas) e data_paths não contém anchor: classe isolada não prova registro disponível. Manter fora do denominador até consumidor/registro positivo. CI 48105125568 SUCCESS em 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615, ZIP SHA-256 8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823, interoperability-followup.json SHA-256 cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079; host 16188801182, ZIP 751cfb15e03f9e949635ad5f8112e27c22cb24f6cc6714e79e8124394d15b12e, JSON ba2ffa793a97f1ebabf19b1a65c03251b1794755fae354ecd54dd59635fe47e7. Hashes recalculados nesta sessão. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8; artefato anterior 16172952872 reutilizado. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.


## Publicação das doze raízes observadas — 08/12/2026

Censo 85→97, certificados 83→84 (Tusklin). As fichas abaixo identificam corpos causais reais, mas permanecem PARTIAL; não contam como certificados N2. Kangaroo também permanece parcial. Sem alteração do recorte de três ações sobrenaturais estritas.

- [Anaconda](entities/anaconda.md) — PARTIAL.
- [Bunfungus](entities/bunfungus.md) — PARTIAL.
- [Cosmic Cod](entities/cosmic-cod.md) — PARTIAL.
- [Crimson Mosquito](entities/crimson-mosquito.md) — PARTIAL.
- [Crocodile](entities/crocodile.md) — PARTIAL.
- [Elephant](entities/elephant.md) — PARTIAL.
- [Enderiophage](entities/enderiophage.md) — PARTIAL.
- [Farseer](entities/farseer.md) — PARTIAL.
- [Giant Squid](entities/giant-squid.md) — PARTIAL.
- [Laviathan](entities/laviathan.md) — PARTIAL.
- [Void Worm](entities/void-worm.md) — PARTIAL.
- [Warped Mosco](entities/warped-mosco.md) — PARTIAL.

### Revisão de censo amplo — Mudskipper

A coleta SHA-exata do ataque de lama (AI próprio, projétil nativo com dano aleatório e lentidão) prova raiz independente de gameplay no recorte amplo. Incluída [ficha Mudskipper](entities/mudskipper.md) PARTIAL; 97→98 objetos observados. MudBall permanece componente. Cosmic Cod passa a N2 estático do teleporte defensivo, sem encerrar universo. Contagem de três raízes estritas inalterada. CI [48167984243](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48167984243) SUCCESS no HEAD `e188cf63aa60eb5ef496e09ab75d255a4e5d1815`. Provider artifact 16219049512, ZIP SHA-256 `a1788148dc3aaa6a8b3737efd6958d3b6eb15f18cdf470d10906a7e6bcd7343d`, interoperability-followup.json `8d3a07ed5d394974100d85cc3dcce8f7aae1d38f92a6faa79ac7ce008a187692`; host 16221321058 ZIP `33c44b2c4699cb1c80fc700b952bbdf33323aec4545ff7420f4194dafd91ad4c`, host-followup.json `38077b6f71b6fd6909b971ce22281adcb62727f69504e40cda1ef07626cc7d90`. Digests Actions e hashes locais conferidos; publisher 2.1.13 exato, host NeoForge 21.1.250.

## Revisão do universo amplo — evidência reaproveitada em 09/12/2026

A revisão do registry_census e de remaining.json (artifact 15967068079, grupo old) identifica duas raízes independentes adicionais com corpo causal, além do escopo das fichas de efeito: [Dropbear](entities/dropbear.md), inversão gravitacional/emboscada, e [Tiger](entities/tiger.md), salto e retenção com dano/impulso periódicos. Ambas PARTIAL; 98→100 objetos observados, 93 certificados inalterados. Fear, Tiger's Blessing e Clinging mantêm suas próprias identidades, sem contar uma nova magia estrita. Sunbird scorch (fogo e Curse condicionais) já está explicitamente documentado na [ficha Sunbird Curse](effects/sunbird-curse.md), sem novo cast por componente. Não confundir prova de comportamento do produtor com prova de todas as mecânicas de uma criatura.

Candidatos materiais ainda não dispositionados, reconhecidos no dossiê e na census SHA-exata, fora do denominador até comprovação dos corpos: Bison (charge/launch), Capuchin Monkey (arremesso/Ancient Dart), Cachalot Whale (echolocation/charge distinta da captura documentada em Giant Squid), Endergrade (montaria), Murmur (head extensível), Platypus (sensing/digging), Rhinoceros (attackWithPotion), Straddler/Stradpole (lançamento/transformação), Underminer (detecção de minério), Warped Toad (deglutição). A seleção não encerra as demais entidades; triagem não equivale a certificação. Artefato 15967068079 ZIP/remaining.json e 16339699860 ZIP/JSON tiveram hashes recalculados, registrados nas novas fichas; não repetir auditoria dos 93 certificados.

### Cachalot Whale — raiz comprovada no mesmo recorte

[Cadência de eco e carga nativa](entities/cachalot-whale.md) comprovadas em aiStep()V do artifact 16338027106, grupo entity_contract_producers; seleção do retorno do eco/consumidores permanece parcial. 100→101 objetos observados, 93 certificados. Não duplicar captura de Giant Squid nem Echolocator. Cachalot Whale deixa a fila de candidatos não materializados; demais entradas continuam condicionadas à prova.

Fonte alternativa oficial localizada para a versão selecionada: [Modrinth 2.1.13 NeoForge 1.21.1](https://modrinth.com/mod/alexs-mobs-continued/version/Ok0b9L76), coordenada maven.modrinth:kYIaHHfw:Ok0b9L76. O download binário direto falhou também por este canal; igualdade de hash ainda não verificada por essa distribuição, não substituir automaticamente o publisher já ancorado via Curse Maven.

## Revisão adicional do recorte observado — 09/12/2026

Coleta 48436934710 SUCCESS, publisher 2.1.13. Três raízes independentes: [Capuchin Monkey](entities/capuchin-monkey.md), ataque THROW de TossedItem; [Rhinoceros](entities/rhinoceros.md), efeito por poção e contador; [Straddler](entities/straddler.md), lançamento e impacto Stradpole. Componentes não contados separadamente. 101→104 observados; Warped Mosco N2 fechado, 97 certificados, sete parciais. CI [48436934710](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48436934710) SUCCESS, HEAD `df03cbc1fe2366885e7883843a64ea3871ca3341`, artifact 16351424027 ZIP SHA-256 `8beb99db4c13ab79d25d31478c03b617d47ca5aad80d2ee78477110463b691c4`, interoperability-followup.json SHA-256 `38139b76bded0274783aa7f94a2869b0843de9af0737f69bdea8f428f35e3a64`. Hashes recalculados e digest Actions confrontado; publisher 2.1.13. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD citado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

### Stradpole — transformação independente

[Stradpole](entities/stradpole.md) adicionado PARTIAL: mobInteract próprio com tag de item, shrink, sorteio .45f, criação de Straddler e descarte apenas após addFreshEntity true no servidor. Não é o lançamento do Straddler nem novo cast por callback. 104→105 observados; 97 certificados mantidos. CI [48436934710](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48436934710) SUCCESS, HEAD `df03cbc1fe2366885e7883843a64ea3871ca3341`; artifact 16351424027 ZIP SHA-256 `8beb99db4c13ab79d25d31478c03b617d47ca5aad80d2ee78477110463b691c4`, JSON SHA-256 `38139b76bded0274783aa7f94a2869b0843de9af0737f69bdea8f428f35e3a64`. Hashes recalculados e digest Actions confrontado; publisher 2.1.13. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` nesse HEAD, grupo newly_observed_roots / registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Revisão verificável do censo registral — publisher 2.1.13

CI [48449898688](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48449898688) SUCCESS no HEAD 80490b56ac2bf2e7947a58cb2f8fc2988e99ede3; artifact 16357366097 ZIP SHA-256 `985dcd3162e72ea0d349a40e67ba1f8d4d4c5efd33b9dbef94db5e94be970452`, JSON SHA-256 `2cf066fac1369e02d971fe4e91b6be8857025b4cc5d073c20a773027315e4fdd`. Rehash e digest Actions conferidos; publisher 2.1.13. Grupos registry_census, remaining_native_root_settlement.

Conferidos **116 registros EntityType**, **151 chamadas regItem** e **25 registros AMBlockRegistry** no <clinit>: janela literal String ID → invokedynamic Supplier → chamada DeferredRegister.register/regItem/registerBlockAndItem/regBlock → putstatic. Dos 25 blocos, 20 usam a sobrecarga simples de registerBlockAndItem, 4 a sobrecarga com Properties e boolean e 1 regBlock. Não somar 151+25 como universo de itens: itens de bloco e wrappers não são equivalentes às raízes semânticas. Os três inventários são escopo de identidade publicado, não contagem de poderes. Code hashes dos registros: Entity `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`; Item `4dc3e8f5633bf7c1ec4651822f3b62b73a3594673826389a10c6f9239a855eb4`; Block `626cf9194a508ec0d7c90385bb9781b05a5a47e1e5739e2e0460eec78c20a316`.

### Disposição das entidades (não é novo denominador)

**39 fichas de entidade já materializadas:** anaconda, blue_jay, bunfungus, cachalot_whale, capuchin_monkey, catfish, cosmaw, cosmic_cod, crimson_mosquito, crocodile, dropbear, elephant, enderiophage, farseer, flutter, fly, giant_squid, guster, kangaroo, laviathan, mantis_shrimp, mimic_octopus, mimicube, mudskipper, mungus, rain_frog, rhinoceros, rocky_roller, sea_bear, skreecher, spectre, straddler, stradpole, sugar_glider, terrapin, tiger, tusklin, void_worm, warped_mosco. Referir [índice](entities/INDEX.md). 35 N2, quatro parciais.

**Componentes/consumidores já atribuídos a raízes existentes (não novas raízes por registro):** anaconda_part → Anaconda; cachalot_echo → Cachalot Whale/Echolocator; enderiophage_rocket → ação Enderiophage Rocket; gust/sand_shot → Gustmaker/Guster/Pocket Sand conforme produtor; hemolymph → Hemolymph Blaster/Warped Mosco; mosquito_spit → Crimson Mosquito; mud_ball → Mudskipper; pollen_ball → Flutter; shark_tooth_arrow → Shark Tooth Arrow; squid_grapple → Squid Grapple; straddleboard → Straddleboard; tossed_item → Capuchin Monkey; vine_lasso → Vine Lasso; void_portal/void_worm_part/void_worm_shot → Dimensional Carver/Void Worm conforme produtor; bald_eagle/potoo → controle via Falconry Glove (não encerrar automaticamente comportamentos próprios de fauna); sunbird → produtores de Blessing/Curse e scorch já descritos; skunk → produtor de Skunk Spray; banana_slug → produção de mucus já descrita em Banana Slug Slime. **Não presumir** fechamento de outros comportamentos só pela atribuição de um componente.

**Candidatos prioritários remanescentes, assinaturas verificadas no registry_census, mas sem inclusão automática:** Bison (launch/isValidCharging/applyKnockbackFromBuffalo), Endergrade (getRiddenInput/tickRidden/bite), Murmur/MurmurHead (createHead/tick/hurt), Platypus (setSensing/setDigging/onGetItem), Underminer (getNearbyObscuredOres/getObscuringBlockOf), Warped Toad (getJumpPower/setTongueLength/aiStep). Coleta focal delimitada aos seis, sem reabrir as 101 certificações. Raccoon.bondWithBlueJays já pertence à ficha Blue Jay; lavagem/loot independentes exigem decisão própria, não duplicar por mobInteract de bonding.

**Triagem em aberto:** demais registros de fauna, componentes de partes/projéteis, itens de equipamento e processamento não classificados nas fichas/disposições anteriores. O censo exato torna recuperável a lista; nomes ou assinatura isolada não sustentam exclusão global nem certificação. O escopo continua aberto; não declarar 101/105 como cobertura integral. Não recontar o inventário de 3 magias estritas. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

### Fechamento das quatro fichas parciais

Capuchin Monkey, Rhinoceros, Straddler e Void Worm certificados no recorte causal delimitado, 105/105 observados. Coleta bounded_candidate_triage contém corpos de seis candidatos, a dispositionar sem inflar o denominador. CI [48456100814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48456100814) SUCCESS no HEAD `e8838d0ec170e315e3ad1b144489b44d059e0172`; artifact 16359387618 ZIP SHA-256 `25cf3757100b83483e5c9a9870145a0181d0fcab6d94615421bc13db99151846`, interoperability-followup.json SHA-256 `0c557b48f8df78b7913b52df9f31db14d5c8b4c078d7889a0a408920ab07004c`; host 16359535968 ZIP `2e09d0df1e73a486804a98d2968e08acc6b32416efe66c6579039ce2621f77de`, host-followup.json `bcf66ab004d5b76e7faaf9e955fdf109014d7f5802ea9836b2c66bebb59edb0e`. ZIPs e JSONs recalculados; digests Actions conferidos; fingerprint interno 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Reproduzir docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output no HEAD citado; open_four_contracts, remaining_state_callers, stradpole_impact_switch. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Disposição da coleta bounded_candidate_triage

Seis raízes independentes materializadas com corpo causal, sem certificação antecipada: [Bison](entities/bison.md), [Endergrade](entities/endergrade.md), [Murmur](entities/murmur.md), [Platypus](entities/platypus.md), [Underminer](entities/underminer.md), [Warped Toad](entities/warped-toad.md). 105→111 objetos observados, 105 certificados preservados. Murmur head é componente da raiz, não ficha separada; Platypus poison/sensing não é efeito customizado novo; Endergrade montaria não duplica Ender Flu. Underminer busca por entidade distinta de Ghostly Pickaxe. Não contar registros auxiliares nem inferir mecânica completa a partir de assinaturas. CI [48456100814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48456100814) SUCCESS no HEAD `e8838d0ec170e315e3ad1b144489b44d059e0172`; artifact 16359387618 ZIP SHA-256 `25cf3757100b83483e5c9a9870145a0181d0fcab6d94615421bc13db99151846`, interoperability-followup.json SHA-256 `0c557b48f8df78b7913b52df9f31db14d5c8b4c078d7889a0a408920ab07004c`. ZIP/JSON recalculados e digest Actions confrontado; fingerprint publisher confere. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD indicado, bounded_candidate_triage e registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Disposição residual por registro — 10/12/2026 (revisão do recorte amplo)

Censo exato `registry_census` do [artifact 16361867112](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48463075429/artifacts/16361867112), run 48463075429 SUCCESS no HEAD `37daf44beb108f5fe6e136e2d54a110a1ab74b63`, ZIP SHA-256 `e2f8b808b128723ca7288a589f6f59c9030372778fbc2ff964d76d028cd72e2e`, JSON SHA-256 `2656b1cf549b67ad8d05448c2e9e90d13eb176ea201b434cea81e3c5cff97462`. SHA do publisher `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Registro de 116 EntityType, dos quais 45 fichas de entidade observadas e 23 IDs já atribuídos a fichas/consumidores na disposição anterior (incluindo murmur_head). O saldo de 48 IDs abaixo não representa 48 habilidades. Registro e assinatura não provam semântica, alcance ou ausência de efeito. A prova de exclusão, quando aplicável, deverá ser causal e delimitada; não declarar universo encerrado só por atingir 111/111.

| IDs remanescentes | Disposição inicial baseada em classe/assinatura; decisão material ainda pendente |
|---|---|
| bone_serpent_part, centipede_body, centipede_tail | Partes candidatas a componentes de raiz; validar vínculo/roteamento com cabeça, não contar por segmento. |
| cockroach_egg, emu_egg, fart, ice_shard, tendon_segment | Entidades técnicas candidatas a consequência/consumidor; ovos, projéteis e segmentos não são automaticamente ações independentes. Fart/ice_shard: identificar produtor real; tendon_segment já associado ao Tendon Whip, não duplicar seu contrato. |
| alligator_snapping_turtle, anteater, blobfish, bone_serpent, caiman, centipede_head, cockroach, comb_jelly, crow, devils_hole_pupfish, emu, flying_fish, frilled_shark, froststalker, gazelle, gelada_monkey, gorilla, grizzly_bear, hammerhead_shark, hummingbird, jerboa, komodo_dragon, leafcutter_ant, lobster, maned_wolf, moose, orca, raccoon, rattlesnake, roadrunner, seagull, seal, shoebill, skelewag, snow_leopard, soul_vulture, tarantula_hawk, tasmanian_devil, toucan, triops | 40 candidatos vivos. Revisão focada dos corpos nativos de ataque, controle, produção de loot, interação e efeitos especiais, não inventário de todos os métodos nem certificação automática de IA ordinária. |

As 40 classes de fauna do saldo têm correspondência nominal em `registry_census.classes`. Exemplos de alvos verificáveis da coleta: `CaimanAIMelee.getGrabDuration`, `CrowAICircleCrops.destroyCrop`, `HummingbirdAIPollinate.pollinate`, `SeagullAIStealFromPlayers.getFoodItemFrom`, `SealAIDiveForItems.getItemStacks`, `ShoebillAIFish.spawnFishingLoot`, `KomodoDragonAIBreed.spawnParthogenicBaby`, `EntityOrca.onJumpHit`, `EntityFroststalker.frostJump`, `EntityTasmanianDevil.dropBonemeal`, `EntityToucan.peckBlockEffect`. São assinaturas observadas, não alegações de resultado.

As cinco entidades previamente relacionadas a outras fichas (bald_eagle, potoo, banana_slug, sunbird, skunk) também recebem triagem limitada de mecânica independente para não confundir cobertura de efeito/produtor com fechamento integral. Raccoon bonding continua na ficha Blue Jay; lavagem independente só será incorporada se o corpo causal justificar. Tendon Segment permanece componente do Tendon Whip.

**Itens/blocos:** IDs registrados não cobertos por uma ficha com o mesmo nome não são automaticamente objetos adicionais. Variantes `*_hand`/`*_inventory` e itens de bloco exigem associação à raiz (não contagem dupla); materiais, alimentos simples, baldes e decoração não ganham fichas artificiais por registro. Pontos ainda relevantes de triagem no censo: `ItemBearDust.use`, `ItemMaraca.use`, `ItemCosmicCodBucket.use`, `ItemFishOil.finishUsingItem`, `ItemRainbowJelly.interactLivingEntity/finishUsingItem`, `ItemPigshoes`, `ItemShatteredDimensionalCarver.onPortalOpen`, `ItemStinkBottle.place`, `BlockCrystalizedMucus`, `BlockEnderResidue`, `BlockHummingbirdFeeder`, `BlockLeafcutterAnthill`, `BlockLeafcutterAntChamber`, `BlockTriopsEggs`, `BlockReptileEgg`, `BlockTerrapinEgg`, `ItemModArmor.buildAMModifiers`. A coleta reaproveita o auditor existente, sem novo schema ou workflow; ausência de método declarado não prova ausência de efeito herdado. O BlockEndPirateAnchor e classes de navio sem registro comprovado permanecem excluídos por ausência de registro positivo no escopo nativo, conforme disposição histórica, não por nome.

A coleta `remaining_fauna_triage` e `remaining_cross_domain_triage` seleciona somente corpos relevantes e preserva declaração/hash/ausências. O grupo `bison_final_residual` continua para concluir a lacuna remanescente. Próximo: consumir artefato com digest conferido, dispositionar cada ID/raiz, abrir fichas apenas onde evidência sustente comportamento independente. Nenhuma alteração do denominador observado 111, nem dos certificados 110, nesta revisão de identidade. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Universo integral aberto.

## Lote residual I — seis novas raízes independentes

- [Alligator Snapping Turtle](entities/alligator-snapping-turtle.md) — PARTIAL, corpo causal comprovado na coleta 48465031451; lacunas delimitadas na ficha.
- [Anteater](entities/anteater.md) — PARTIAL, corpo causal comprovado na coleta 48465031451; lacunas delimitadas na ficha.
- [Bone Serpent](entities/bone-serpent.md) — PARTIAL, corpo causal comprovado na coleta 48465031451; lacunas delimitadas na ficha.
- [Caiman](entities/caiman.md) — PARTIAL, corpo causal comprovado na coleta 48465031451; lacunas delimitadas na ficha.
- [Centipede Head](entities/centipede-head.md) — PARTIAL, corpo causal comprovado na coleta 48465031451; lacunas delimitadas na ficha.
- [Crow](entities/crow.md) — PARTIAL, corpo causal comprovado na coleta 48465031451; lacunas delimitadas na ficha.

Centipede body/tail e Bone Serpent part são componentes, não denominadores adicionais. 111→117 observadas; certificados 111 mantidos. [CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, [artifact 16363207583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451/artifacts/16363207583), ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, interoperability-followup.json SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint exato; grupo `remaining_fauna_triage`, reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Possíveis pontos observáveis são decisões e parâmetros documentados; nenhuma API/hook homologado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Sem certificado no ledger.

## Lote residual II — seis raízes de combate e movimento

- [Emu](entities/emu.md) — PARTIAL; corpo causal SHA-exato observado, lacunas na ficha.
- [Flying Fish](entities/flying-fish.md) — PARTIAL; corpo causal SHA-exato observado, lacunas na ficha.
- [Frilled Shark](entities/frilled-shark.md) — PARTIAL; corpo causal SHA-exato observado, lacunas na ficha.
- [Froststalker](entities/froststalker.md) — PARTIAL; corpo causal SHA-exato observado, lacunas na ficha.
- [Gazelle](entities/gazelle.md) — PARTIAL; corpo causal SHA-exato observado, lacunas na ficha.
- [Gelada Monkey](entities/gelada-monkey.md) — PARTIAL; corpo causal SHA-exato observado, lacunas na ficha.

Ice Shard é componente do Froststalker, não nova raiz. Blobfish, Comb Jelly, Cockroach e Devil's Hole Pupfish permanecem em disposição: estados cosméticos, locomoção/ovo vanilla e reprodução não são automaticamente objeto relevante; verificar consumidores independentes antes de excluir. 117→123; 111 certificados mantidos. [CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Nenhum hook mutador homologado, nenhum QA físico, sem certificado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Lote residual III — mundo, cultivo e combate

- [Gorilla](entities/gorilla.md) — PARTIAL com corpo causal comprovado.
- [Grizzly Bear](entities/grizzly-bear.md) — PARTIAL com corpo causal comprovado.
- [Hummingbird](entities/hummingbird.md) — PARTIAL com corpo causal comprovado.
- [Komodo Dragon](entities/komodo-dragon.md) — PARTIAL com corpo causal comprovado.
- Jerboa (1460–1471 bootstrap279): mobInteract e hurt com hashes coincidentes com [Fleet Footed](effects/fleet-footed.md); não duplicar produtor. jumpFromGround Code `8c24a835838b8ae9509f05b0a9fc608ac5592104ab45c44ee98902e4f8aecd45` delega Animal.jumpFromGround, branches de velocidade/distância convergem sem alteração adicional de delta e emite evento1 servidor. Cura/befriended já delimitados em Fleet Footed. Sem outra raiz independente comprovada nesse recorte.
- Hammerhead Shark (270–281 bootstrap209): registerGoals Code `f8a37b538797dfdbd7bcd57af65dfa2667dc43b50274d2cdb1ba20858a436ff9` goal CirclePreyGoal prioridade1. Não contar antes de verificar o corpo do goal e settlement.

123→127; 111 certificados mantidos. [CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Lote residual — seis raízes independentes (10/12/2026)

- [Orca](entities/orca.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Raccoon](entities/raccoon.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Rattlesnake](entities/rattlesnake.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Roadrunner](entities/roadrunner.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Seagull](entities/seagull.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Tasmanian Devil](entities/tasmanian-devil.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.

Orca: ataque/salto distinto de Orca's Might; Raccoon: lavagem/domesticação distinta do bonding Blue Jay; Rattlesnake: veneno e regra de presa; Roadrunner: mudança de MOVEMENT_SPEED base no modo Meep; Seagull: roubo de inventário; Tasmanian Devil: uivo com remoção de targets e fuga. 132→138 observadas, 125 certificados preservados, 58/71 entidades. Não promover fichas parciais, universo aberto. Demais candidatos continuam em triagem. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Lote residual — cinco raízes independentes (10/12/2026)

- [Seal](entities/seal.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Shoebill](entities/shoebill.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Skelewag](entities/skelewag.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Snow Leopard](entities/snow-leopard.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.
- [Toucan](entities/toucan.md) — PARTIAL, corpo causal comprovado na coleta SHA-exata 48629656350, artifact 16447162269.

Seal: recompensa por escavação e entrega; Shoebill: pesca com luck/lure; Skelewag: estocada e slash multihit; Snow Leopard: pounce com multiplicador de dano; Toucan: alimentação e produção de estado sapling/golden, sem afirmar consumidor de plantio ainda não observado. 138→143 observadas, 125 certificados preservados, 58/76 entidades. Nenhuma promoção automática. Universe aberto. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Lote residual — quatro raízes comprovadas (10/12/2026)

- [Hammerhead Shark](entities/hammerhead-shark.md) — PARTIAL, registro e produtor/consumidor delimitados.
- [Soul Vulture](entities/soul-vulture.md) — PARTIAL, registro e produtor/consumidor delimitados.
- [Tarantula Hawk](entities/tarantula-hawk.md) — PARTIAL, registro e produtor/consumidor delimitados.
- [Triops](entities/triops.md) — PARTIAL, registro e produtor/consumidor delimitados.

Hammerhead: ciclo circular e tentativa de ataque com chance de dente; Soul Vulture: tackle, cura e acúmulo; Tarantula Hawk: domesticação/comando/transporte independentes do efeito Debilitating Sting e da elytra, sem duplicar seu pipeline; Triops: alimentação e reprodução customizada com goals próprios. O universo observado passa de 143 para 147 (entidades 76→80); 132 certificados preservados, 65 de entidades. Não promover fichas novas automaticamente. Publisher 2.1.13, Minecraft 1.21.1/NeoForge, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes; SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd; SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; não alegar fingerprint local. Evidência 48654038711 SUCCESS no HEAD b7859ed211aab6dae4c7210ecf72f6f7fc224faa, [artifact 16461571566](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48654038711/artifacts/16461571566), ZIP SHA-256 617c1cef78f229a65d7305b82162cd6d0dc718a7504b5efb3aea0318e2d8f4cb, JSON SHA-256 880ec3593c0cb3e60e57b40e1f31e5b2e254ed7b7434dc157c283aa7214f1ada; grupo recent_fauna_consumers, registry_census e resources. Complemento 48629656350 SUCCESS, HEAD ddda2a5f978fd5f0d05dc4f5b401a932e4a339da, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5, JSON SHA-256 e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f; grupo remaining_fauna_triage. Digests recalculados. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output nos respectivos HEADs.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED; universo integral aberto.

## Reconciliação residual — censo SHA-exato de 10/12/2026

Censo retido no artifact 16469479390: 346 classfiles de superfície, 608 caminhos de dados, 116 registros de EntityType e 24 de bloco; registros não são raízes semânticas. As 80 fichas de entidades observadas incluem lotes históricos; componentes de projétil/multipart mantêm associação anterior. Saldo não prova ausência de outros objetos. Candidatos a disposição causal, sem aumentar denominador por assinatura: EntityCockroach.shear/onSheared, hurt, tellOthersImPlayingLaCucaracha e onGetItem; EntityDevilsHolePupfish.getFoodLoot/spawnBabiesWith/mobInteract; EntityBlobfish.tick/mobInteract/handleAirSupply e EntityCombJelly.tick/mobInteract; EntityBananaSlug.tick/onInsideBlock, EntityBaldEagle/EntityPotoo.mobInteract, EntitySunbird.tick, EntitySkunk.spawnLingeringCloud e EntityFart.onEntityHit/onHitBlock (relacionar às fichas de efeito, bloco ou controle existentes); BlockCrystalizedMucus.randomTick/tick/updateShape e BlockEnderResidue.randomTick/tick/neighborChanged; ItemModArmor.buildAMModifiers/getDefaultAttributeModifiers e equipamentos sem ficha (crocodile_chestplate, emu_leggings, sombrero, fedora, novelty_hat, falconry_hood, straddle_helmet/saddle). Próximo probe recolhe esses consumidores, predicado/ordenador de pickup e callsites setSaplingTime. Sem mudança no universo observado; 144/147 após certificação Tarantula Hawk.

CI [48677867940](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48677867940) SUCCESS no HEAD `9f8811b9ddaa319518a6f07d85eae2091fd10077`. [Artifact 16469479390](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48677867940/artifacts/16469479390), ZIP SHA-256 `3f46dde0ba8922a3a00b24805f5b3ae10d1592fd88cf52f9c3d76ae6612a60fc`, JSON SHA-256 `7e2bf8a96c6be75b721d77cd97680489d76babaff1f47f87cd9830dd4d0304a2`; grupo `remaining_four_causal_boundaries`. Host [16470084779](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48677867940/artifacts/16470084779), ZIP SHA-256 `b83c23f3e2f8fcc15e773d5976a27d0a855310bb17bbbb9832dc058a800156f5`, JSON SHA-256 `b2908f63eef7b84c586f2d9c32212cbbd3db4722592ebbdcd8775154a9a08625`. Digests dos ZIPs confrontados com Actions e recalculados com os JSONs; publisher 2.1.13 e host NeoForge 21.1.250 conferidos. Reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` e `--host-followup-output` no HEAD indicado.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED; universo aberto.

## Fechamento adicional de equipamentos — 10/12/2026

Denominador 147→149, certificados 144→146. [Crocodile Chestplate](equipment/crocodile-chestplate.md) possui +1 ADD_VALUE SWIM_SPEED no slot CHEST, confirmado no builder e consumidor host; [Emu Leggings](equipment/emu-leggings.md) possui solicitação de cancelamento de dano IS_PROJECTILE, com RNG da vítima, parâmetro stock .45 e custo adicional ausente no ramo. Não confundir modificador com velocidade final nem solicitação com efeito físico. Fichas independentes, não novas raízes de magia estrita. Artefatos, hashes, métodos, parâmetros e fronteiras nas fichas. Sombrero conserva relação de produtor com Sea Bear, Falconry Hood com Falconry Glove, Straddle Helmet/Saddle com Laviathan; não multiplicar objetos por identidade de item sem contrato independente. Fedora/novelty hat e outros consumidores ainda sujeitos a disposição causal. Três fichas parciais anteriores permanecem abertas.

## Reconciliação de consumidores e raízes — 10/12/2026

149/152: Raccoon, Seagull, Toucan fechados no escopo estático; predicado exige idade estritamente superior ao limiar, stack não vazio e canTargetItem, Sorter compara distância quadrática. RaccoonAIBeg range32 noncombat. Busca de callers tipados setSaplingTime vazia; não inventar temporizador. Denominador 149→152 porque Blobfish (SLIME_BALL altera gate respiratório), Cockroach (maraca/coordenação, cura e ooteca) e Devils Hole Pupfish (recompensa alimentar e spawn de filhote) têm efeito independente demonstrado; novas fichas PARTIAL e próximos gates identificados. Comb Jelly tick e bucket: superfícies de locomoção/estado, sem comprovação de nova raiz de perk nesses corpos; não promover por nome. Fart/Skunk/Sunbird/Banana Slug e Eagle/Potoo reconciliar com fichas de Stink Ray, Skunk Spray, Sunbird Blessing/Curse, Banana Slug Slime e Falconry Glove; sem contagem automática de componentes. Crystalized Mucus e Ender Residue têm decay/atualização de bloco; falta disposição do produtor/efeito independente. CI [48680423449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48680423449) SUCCESS, HEAD `11dce62daffdcdb210a1906dcee08f57b0ecacd6`, [artifact 16471829135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48680423449/artifacts/16471829135), ZIP SHA-256 `902199bc41f758d148fda6eee137dfc68565cb6f65db63d5fabb84654a8b8eb4`, JSON SHA-256 `fcbd1ba70b7b758633398515c22613d773b73c19a6bc1c23435cd6edbf291dd9`, grupo remaining_pickup_and_disposition. Ambos hashes recalculados e fingerprint 2.1.13 conferido. Reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Host artifact 16472351598, ZIP `ac0326c3b66a22abffc22dd6d0859ac0287c6d3c46a01798a2c3e0691657e157`, JSON `b2908f63eef7b84c586f2d9c32212cbbd3db4722592ebbdcd8775154a9a08625` idêntico ao JSON host anterior.

## Continuidade 10/12 — proteção e estado de fauna

Blobfish certificado no contrato de proteção SLIMED e persistência; Cockroach e Devils Hole Pupfish avançados com corpos de imunidade, shearing, loot, ooteca, recompensa e reprodução, mas gates residuais explicitados. 150/152 N2, sem alteração do denominador. BlockCrystalizedMucus.updateDistance calcula mínimo de distância de vizinhos+1 e escreve DISTANCE; BlockEnderResidue.incrementAge solicita atualização de idade/remoção. Ainda não constituem por si só raízes independentes; identificar produtores tipados e estado antes de concluir disposição. CI [48683321585](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48683321585) SUCCESS, HEAD `ea0331d54dbca78f479ab2f3b777db3e471869cd`; [artifact 16473101281](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48683321585/artifacts/16473101281), ZIP SHA-256 `8b9623f1880bf3ebeb4ca8c5f45e953381b3a7aca946313d071d28fb69858b51`, interoperability-followup.json `a5eb69aaa03670b8f17ee1116b7b91c7ce3b654a91221e97c8dd907136e7fb11`, ambos recalculados; grupo `three_residual_entity_boundaries`, publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` conferido. Host artifact 16472358185, ZIP `96c7c25c54235821fea126f0cd1e079375fdd52d7651935ff5c223bde9916a41`, JSON `b2908f63eef7b84c586f2d9c32212cbbd3db4722592ebbdcd8775154a9a08625`, recalculados, NeoForge 21.1.250. Reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado; gate de índices 48683321966 e CI geral 48683321412 SUCCESS nesse HEAD.

## Fechamento do recorte observado e disposição residual — 10/12/2026

152/152 contratos estáticos observados: Cockroach e Devils Hole Pupfish com gates de movimento, targeting, alimentação/loot, chase e persistência nativos comprovados. A contagem não encerra universo integral. Censo: Ender Residue é componente de proteção/cleanup da recompensa Void Worm; `EntityVoidWorm.placeDropsSafely(Collection)V` solicita anel de blocos replaceable/ender_residue e posiciona drops, marcando glowing/noGravity/unlimitedLifetime, não uma ação independente do jogador. `BlockEnderResidue` default AGE=0 SLOW_DECAY=false; `incrementAge` Code `9d85af079a0bb68e142ac47b337647e441a8206163aa4dda6feed33c7ea7e1cf` solicita age+1 se <3, senão AIR, bool do setBlock ignorado; tick Code `596603cca80c05d6620011bde25c3944c296c62356032a5f447f371a42c3be30` nextInt(slow?15:5)==0 propaga incremento aos seis vizinhos do mesmo bloco, agenda os que não chegam à remoção (20–40 via Mth.nextInt), incrementa origem; senão agenda origem 20–40; randomTick delega tick. `getCloneItemStack` retorna EMPTY. Não criar cast por componente; efeito de proteção/cleanup deve ser preservado na disposição, não duplicar loot. Crystalized Banana Slug Mucus: default DISTANCE7 PERSISTENT=false; decaying Code `246cf06fbe43d81798e7f9790f326aa781dcdbc9526c0024e73ff9d9a8e1bc28` !PERSISTENT && DISTANCE==7; getDistanceAt Code `3da6943761d7a23159891418133326f1050887fffd231cb098ca0b961a751ed8` slime block→0, CrystalizedMucus→DISTANCE, outros→7; updateDistance min(7, dist vizinho+1), randomTick solicita dropResources e removeBlock(pos,true) se decaying. É material com lifecycle próprio; não presumir produtor de combate. O field do registry é CRYSTALIZED_BANANA_SLUG_MUCUS, não o token CRYSTALIZED_MUCUS usado no scanner anterior: corrigir filtro e confirmar consumidores/placement, antes de concluir disposição. Revisar itens de alimentação/efeitos e recursos registrados e as entidades residuais por raiz, sem contar componentes duplicados.

CI [48686621243](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48686621243) SUCCESS no HEAD `67f65e445b48da577e5b652ba4c02244e3184bcc`; [artifact 16474957367](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48686621243/artifacts/16474957367), ZIP SHA-256 `1d2219a96225efa11b4887adf70e8f6ce742cdc895c2f064a1172546387bbe11`, interoperability-followup.json SHA-256 `ad8cc96d86ba904ee0cee539b2d22005b8013885574222c33591b8372daafe41`, grupo residual_targeting_and_block_producers. Host artifact 16475580986, ZIP SHA-256 `13f0da40a679234f411a6b66e1b130d5e00b89f4d534776f43085fff42ef2c5a`, JSON `b2908f63eef7b84c586f2d9c32212cbbd3db4722592ebbdcd8775154a9a08625`. ZIPs/JSONs recalculados e digests Actions confrontados; publisher 2.1.13 e host NeoForge 21.1.250 confirmados. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` e `--host-followup-output` no HEAD indicado.

## Disposição de registros e novas raízes — 10/12/2026

CI [48694682816](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48694682816) SUCCESS no HEAD `c1013f613b07b1793ea5bfcd4d7e86fa094599b8`; artifact 16476939385, ZIP SHA-256 `0ea19be724ebf055608ccc14f4f52d269470d4bf5b02c4eb8335575868fb65b4`, interoperability-followup.json SHA-256 `29a45a9a2d58a11636cb64dc49fbd91469318726b8a4f0d66a0d658087fbdcf3`; ambos recalculados. Grupo `final_registry_disposition`, registry_census.

Denominador 152→154: Lava Bottling (ignição própria do jogador no evento de coleta) e Blobfish Food (Poison vanilla via FoodProperties) são raízes de item/ação distintas das fichas da entidade Blobfish e do efeito Lava Vision. Fichas PARTIAL, sem ledger promovido.

Registro de entidade: 116 IDs, 83 fichas de entidade e 33 IDs residuais. Componentes: anaconda_part→Anaconda; bone_serpent_part→Bone Serpent; centipede_body/tail→Centipede Head; murmur_head→Murmur; void_worm_part/shot→Void Worm; void_portal→Dimensional Carver Passage/Void Worm; cachalot_echo→Cachalot/Echolocator; cockroach_egg/emu_egg→respectivas entidades; enderiophage_rocket→ação homônima; fart→Stink Ray; gust→Gustmaker/Guster; sand_shot→Guster/Pocket Sand; hemolymph→Hemolymph Blaster/Warped Mosco; ice_shard→Froststalker; mosquito_spit→Crimson Mosquito; mud_ball→Mudskipper; pollen_ball→Flutter; shark_tooth_arrow, squid_grapple, straddleboard, tendon_segment, vine_lasso→ações respectivas; tossed_item→Capuchin. Bald Eagle/Potoo→Falconry Glove; Banana Slug→Banana Slug Slime; Skunk→Skunk Spray; Sunbird→Blessing/Curse; Jerboa→Fleet Footed. Comb Jelly: atributos HP6/speed0.2, variante nextInt(3), escala .8+.4r e travel aquático com delta(.9,.6,.9); sem nova raiz de combate/controle comprovada nos corpos selecionados, bucket/movimento próprio não duplicados.

Correção: registro de blocos contém 25 IDs. Crystalized Banana Slug Mucus: caller confirmado BlockBananaSlugSlime.removeWaterBreadthFirstSearch; getStateForPlacement marca PERSISTENT=true e atualiza distância; isRandomlyTicking condicionado a DISTANCE7 e não persistente, getLightBlock=1. Componente de lifecycle da ficha existente, sem novo objeto. Ender Residue permanece componente de recompensa/cleanup Void Worm. Ovos, anthill/chamber e círculos de areia integram fichas respectivas. Revisão residual das factories de blocos decorativos ainda necessária para fechamento global.

Fedora: ItemModArmor e uso/estado de Platypus; Novelty Hat: armadura comum, concessão no login, sem habilidade própria comprovada; Chorus on a Stick: ingrediente de controle Endergrade por tag; Poison Bottle e Komodo Spit Bottle: brewing de Poison Resistance; Mungal Spores: produtor Bunfungus já documentado; Mosquito Repellent Stew e Cosmic Cod: produtores dos efeitos respectivos. Não contar receitas, IDs de materiais, cosmética ou componentes como novos casts. 151 factories de itens no censo (não 151 ações). Universo integral continua aberto até fechamento dos dois contratos e disposição residual dos recursos/registries.
