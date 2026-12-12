# Divergência de artefato físico — Alex's Mobs Continued 2.3.0

Data da auditoria: 2026-11-29. Escopo: divergência registrada entre a versão
registrada na modlist e o JAR fisicamente instalado. **Não** certifica o 2.3.0,
**não** transporta valores de configuração entre versões e **não** altera o
universo semântico nem o denominador do provider.

## Identidade das duas fontes

| Fonte | Versão | Artefato | SHA-1 | SHA-256 |
|---|---|---|---|---|
| modlist do sibling `main@55d8baa`, linha física #21 | `2.1.13` | `alexsmobs-2.1.13-neoforge+1.21.1.jar` | `50ddafdf3d12b33331e4eecb4ab514ae451baadd` | `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` |
| instalação local autorizada por `MODS_PATH.txt` | `2.3.0` | `alexsmobs-2.3.0-neoforge-1.21.1.jar` | `334e83466ebbe1f9261cbe0a313066142c283472` | `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898` |

O JAR instalado tem `27.476.475` bytes, `5.606` entradas ZIP e `1.279`
classfiles. `META-INF/neoforge.mods.toml` declara `modId = "alexsmobs"`,
`version = "2.3.0"`, `minecraft [1.21.1]`, `neoforge [1,)` e `codxlib [1.6.0,)`
como dependência obrigatória. A modlist continua registrando `2.1.13`; a
instalação física divergente é registrada aqui, sem escolha silenciosa.

## Comandos reproduzíveis

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\alexsmobs-2.3.0-neoforge-1.21.1.jar'
Get-FileHash -LiteralPath $jar -Algorithm SHA1
Get-FileHash -LiteralPath $jar -Algorithm SHA256
py -3 -c "import zipfile; z=zipfile.ZipFile(r'$jar'); n=z.namelist(); print(len(n), sum(x.endswith('.class') for x in n))"
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath $jar -p -s -c com.github.alexthe666.alexsmobs.item.ItemMysteriousWorm
```

O JAR foi tratado como dados: nenhuma entrada foi executada, movida ou
modificada; dumps e recursos foram gravados apenas em `scratch/`.

## Continuidade observada nos métodos que determinam as duas raízes

Os offsets abaixo são do JAR físico 2.3.0 e coincidem com os offsets já selados
pela auditoria 2.1.13 das fichas. Isso é continuidade de contrato nos pontos
auditados, **não** prova de equivalência binária integral entre as versões.

| Classe / método | Offsets 2.3.0 relevantes | Contrato observado |
|---|---|---|
| `MessageTransmuteFromMenu$Handler.lambda$handle$0` | `getSender @1`; `isClientSide @8`; `getId @24`; `playerId @28`; `if_icmpne @31`; `containerMenu @35`; `instanceof MenuTransmutationTable @38`; `ifeq @41`; `choice @55`; `transmute @58` | intenção C2S com checagem de ID e tipo de menu antes do settlement |
| `AMNeoNetwork$1` | `enqueueWork @4`; `getSender @1/@10/@17`; `isClientSide @9` | contexto derivado de `IPayloadContext`; `setPacketHandled` é no-op na implementação concreta |
| `MenuTransmutationTable.clickMenuButton` | `sendMSGToServer @22` | cliente envia `playerId` e `choice`; não decide o resultado |
| `MenuTransmutationTable.transmute` | guards `@47/@54/@61/@71/@78/@87/@97`; `ratio @26–38`; `floor @108`; `max(1, …) @119`; `setCount @122`; `Slot.set @131`; `giveExperienceLevels @138`; `postTransmute @149` | ordem de efeitos e fórmula de quantidade preservadas; custo lido de `AMConfig.transmutingExperienceCost` |
| `TileEntityTransmutationTable.postTransmute` e ciclo de tick | `postTransmute @50`; `totalTransmuteCount @79`; agendamento `@114`; `getPlayerByUUID @25`; `randomizeResults @79`; limpeza `@84` | reroll diferido e dependente da presença do jogador no tick |
| `BlockTransmutationTable.explodeOnDestroy` | gate `@0/@3`; `3.0f @35`; `ExplosionInteraction.BLOCK @39`; `Level.explode @42` | efeito secundário condicionado a `AMConfig.transmutingTableExplodes`, sob autoridade do provider |
| `ItemMysteriousWorm.onEntityItemUpdate` | `voidWormSummonable @0/@3`; dimensão `@20/@29`; `Y < -60 @33/@36/@40`; `isRemoved @43/@47`; `kill @51`; `setSegmentCount @108`; `setXRot @115`; `setBaseMaxHealth @130`; `isClientSide @137/@140`; advancement `@176–191`; `addFreshEntity @200`; retorno `false @204/@205` | raiz de invocação condicional preservada; consumo do item precede o guard de lado servidor |
| `EntityVoidWorm.finalizeSpawn` | `setSegmentCount(25 + random.nextInt(15)) @1–15`; `setXRot(0.0f) @19–20`; `setBaseMaxHealth(AMConfig.voidWormMaxHealth, true) @24–28` | inicialização do boss observada neste método; `setXRot(-90.0f)` e `updatePostSummon=true` pertencem a `ItemMysteriousWorm.onEntityItemUpdate` (linha acima), não a este método |

Fingerprints de classfile do artefato 2.3.0 estão em `scratch/alexs-mobs-230-evidence/CLASS-FINGERPRINTS.md`
(fora do repositório). Exemplos: `MenuTransmutationTable.class` SHA-256
`e4f3700261fe9bbb0a8895359dc98739337595cb07b3c0fe0a9480f6de4d5e76`;
`ItemMysteriousWorm.class` SHA-256
`83a8c485b19d8172d1d767103ad36542375e114cfc10b2a5a474de7af3df1307`;
`MessageTransmuteFromMenu$Handler.class` SHA-256
`b2ebdc3a88d6aecf68290ae2376fa4c3ee8885b3aff71260cbf0b4986f199146`.

## Valores de release 2.3.0 — declarados, não efetivos

`AMConfig.refresh` lê `CommonConfig` e publica, entre outros:
`voidWormSummonable=true`, `voidWormSpawnDimensions=[minecraft:the_end]`,
`voidWormMaxHealth=160.0`, `transmutationBlacklist=[minecraft:beacon]`,
`limitTransmutingToLootTables=false`, `transmutingTableExplodes=false`,
`transmutingExperienceCost=3`, `transmutingWeightAddStep=3.0` e
`transmutingWeightRemoveStep=4.0`. São **defaults da versão 2.3.0**, não
valores da configuração implantada e não valores transportados para a
certificação 2.1.13. A config vigente do pack permanece `NÃO VERIFICADA`.

Recursos 2.3.0 também foram lidos como dados:
`data/alexsmobs/recipe/transmutation_table.json`,
`data/alexsmobs/capsid_recipes/mysterious_worm.json` (`time: 120`),
loot tables `gameplay/transmutation_table_common|uncommon|rare.json` e os
advancements de transmutação/Void Worm. Eles corroboram a cadeia de aquisição,
sem criar novas identidades semânticas.

## Limites

- Certificação individual permanece ancorada no artefato 2.1.13 indicado pela
  modlist; este dossiê apenas registra a divergência física e a continuidade
  observada nos pontos auditados do 2.3.0.
- `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`,
  `perk_certification=NOT_CERTIFIED`, `NO_MUTATION`.
- Replay, atomicidade, sessão/mesa, config implantada, concorrência e
  save/restart permanecem pendências de integração/QA de nível 3.
- Universo integral do provider não foi fechado; nenhuma alteração de
  denominador semântico decorre deste documento.


## Retomada diferencial — 02/12/2026

A modlist publicada mantém #021 em 2.1.13; a evidência de instalação 2.3.0 acima é preservada, não relida localmente nesta sessão. A [release 2.3.0 NeoForge 1.21.1 no Modrinth](https://modrinth.com/project/kYIaHHfw/version/W1GpuQLg) fornece a coordenada `maven.modrinth:kYIaHHfw:W1GpuQLg`; confirma mudanças de spawn, comportamento de mobs aquáticos e domesticação, e a correção de cópia de equipamento do Mimicube. Changelog não comprova equivalência dos contratos das três ações. O terminal não resolve api.modrinth.com; uma única coleta CI é necessária para confrontar os dois artefatos pelos hashes/tamanhos registrados.

Recorte: três raízes existentes (Dimensional Carver, Item Transmutation, Void Worm Summoning), seus consumidores materiais e nove candidatos de combate/mobilidade antes excluídos da métrica estritamente mágica: Blood Sprayer, Enderiophage Rocket, Hemolymph Blaster, Pocket Sand, Shield of the Deep, Squid Grapple, Stink Ray, Tendon Whip, Vine Lasso. O [inventário histórico](INTERACTION-DISPOSITION-2.1.13.md) comprova a origem desta seleção, não o fechamento do universo 2.3.0. A seleção de candidatos não cria nove novos casts nem certificações.

[Coleta diferencial read-only](../../../../docs/qa/alexsmobs_230_differential.py) reutiliza ClassReader/javap já auditados, fixa identidade dos dois ZIPs, compara roster de classes/recursos, fingerprints e projeções de métodos relevantes. Igualdade de classfile isolado ou de Code SHA não prova equivalência transitiva (constant pool, recursos, config e consumidores podem divergir); os deltas orientam a análise causal, sem promoção automática. [Workflow](../../../../.github/workflows/alexsmobs-230-differential.yml). Resultado CI e interpretação ainda pendentes. Preservar 3/3 contratos estáticos históricos, sem alterar denominador nem ledger até haver prova individual. `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED`.

## Resultado diferencial — relatório verificado localmente

[CI 46913743654, job 143575908674](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654/job/143575908674), HEAD `7911dcf896566c3b0fd7b3a242fe2dc79ea4f6b7`: compilação Python, download, verificação e coleta concluídas. O primeiro job falhou no download HTTP 400; repetição pelas coordenadas oficiais de Curse Maven/Modrinth passou. Os dois JARs correspondem aos SHA-1/SHA-256/tamanhos da tabela de identidade; a comparação do publisher 2.3.0 confirma igualdade com a impressão física registrada pelo OpenCode, sem nova leitura da instalação. [Artefato 15623512464](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654/artifacts/15623512464), ZIP 220834 bytes, SHA-256 `5d70b0f45eb15a0220749493bc3ad20fd4305e3d99606f6abddad5a08a3c1ee3`, expiração 16/12/2026. ZIP baixado e aberto nesta sessão; `report.json` 1531802 bytes, SHA-256 `321589676208c473251b179b4d07f28a095fef3be57be01d7c02b374d60140e8`, ambos os digests recalculados e coincidentes com os publicados.

**27 classes selecionadas: 19 idênticas byte a byte, 8 alteradas.** Não confundir este recorte com o universo de 1279 classfiles. Colunas abaixo: SHA-256 de cada classfile, não hash de método; igualdade isolada não certifica dependências.

| Classe | 2.1.13 | 2.3.0 | Delta |
|---|---|---|---|
| `AMCompat` | `be4f7e98dc543666ffa975ec3b95cc0cbc4b0c50763537eba28bb65bc14b736e` | `a016406912b675f69d21b6bd926bc3f739e0dc30cf94d21f85db5d0c01f68b3a` | 11 declarações/Code digests divergentes |
| `AMConfig` | `51c5fec2ec0a200e320995f6437dac14364bb899049dda3193f93a9b6bc6ca9b` | `8557a7225afd97a7f5ed54d4a857ba4d3c5f654c6954d5324ed26c054c46f451` | 15 declarações/Code digests divergentes |
| `AMEntityRegistry` | `f249cbee5855209759190159308bfa0d3be670de8fae097f24264764e77f88b2` | `070297e06a100a62d12013ee17121063183767bbb71dabc490cd56a05f5b1f83` | 126 declarações/Code digests divergentes |
| `AMItemRegistry` | `739e00a4421a01af6e85d44885c708c618ba5e7ce6ccafd55e749e5b3a293b40` | `3e0b2f294da6818edc470cc484cdf7143a0989e12f1c35da12b0ea84e28bd344` | 30 declarações/Code digests divergentes |
| `AMNeoNetwork$1` | `273b6ae4bf9190129efb5d249c672d5ef7d8ed0efb6d62c69a9b1f9f746889b6` | `273b6ae4bf9190129efb5d249c672d5ef7d8ed0efb6d62c69a9b1f9f746889b6` | idêntica |
| `AMTeleportQueue` | `25ef02c8081fc5b39f2f74402b5dacaf365f14a32c273fea5666e355a90a08e7` | `25ef02c8081fc5b39f2f74402b5dacaf365f14a32c273fea5666e355a90a08e7` | idêntica |
| `BlockTransmutationTable` | `36a9a206a89bdeb43848aaa37719e9e3dc9d00d29330b1eac760b1242e0a02c1` | `36a9a206a89bdeb43848aaa37719e9e3dc9d00d29330b1eac760b1242e0a02c1` | idêntica |
| `CommonConfig` | `142184bb26d62abe01feb16b731e7eb0f64a111ff286ebda490a448798528cb3` | `dc595a1f827a3f2b6628153e9b81c1d03a608939e33fc678558f1537cf558233` | 12 declarações/Code digests divergentes |
| `EntityVoidPortal` | `09796124461bfdde10766ca0e53c00f68ec00a6b13d79289c7c1a5c8652e29b5` | `09796124461bfdde10766ca0e53c00f68ec00a6b13d79289c7c1a5c8652e29b5` | idêntica |
| `EntityVoidWorm` | `7092a8cb80feaffae1dad8c5d327c45ee28632552bfc9b4fdfbd4e2ed349bbd3` | `7092a8cb80feaffae1dad8c5d327c45ee28632552bfc9b4fdfbd4e2ed349bbd3` | idêntica |
| `ItemBloodSprayer` | `dc65efcdc2be60b48bf7d1150171477457118c98de5fe81831570da94c9180c5` | `dc65efcdc2be60b48bf7d1150171477457118c98de5fe81831570da94c9180c5` | idêntica |
| `ItemDimensionalCarver` | `36295a531101875388114059940f6161d0afc808118c2344def04d732db88e6f` | `04325a97ea046cbc8af7dd6431e6b1f94211ee370b0110a6fad8d650a4373ea6` | 4 declarações/Code digests divergentes |
| `ItemEnderiophageRocket` | `4fc479c804130e833ea3d75239895c558096e4ef39755559bdcabd643b27ef3e` | `4fc479c804130e833ea3d75239895c558096e4ef39755559bdcabd643b27ef3e` | idêntica |
| `ItemHemolymphBlaster` | `72a560d5df7ebae66311c1a194283ee22822a10de7049a69b9d1f3fe667ffb96` | `72a560d5df7ebae66311c1a194283ee22822a10de7049a69b9d1f3fe667ffb96` | idêntica |
| `ItemMysteriousWorm` | `83a8c485b19d8172d1d767103ad36542375e114cfc10b2a5a474de7af3df1307` | `83a8c485b19d8172d1d767103ad36542375e114cfc10b2a5a474de7af3df1307` | idêntica |
| `ItemPocketSand` | `c5111257dbe0bcaeb8f116b1cc4881fc591c714d7ea37e547e80999570bdfa5b` | `c5111257dbe0bcaeb8f116b1cc4881fc591c714d7ea37e547e80999570bdfa5b` | idêntica |
| `ItemShieldOfTheDeep` | `20cafb069b339e5cc3c912f7f1352f8e615319322c0ea2d990c6b3879f5c6c78` | `20cafb069b339e5cc3c912f7f1352f8e615319322c0ea2d990c6b3879f5c6c78` | idêntica |
| `ItemSquidGrapple` | `c9dc65836377f49c7c78bd064dcf34f46eaec9dc675194255912b26620aa6ec5` | `c9dc65836377f49c7c78bd064dcf34f46eaec9dc675194255912b26620aa6ec5` | idêntica |
| `ItemStinkRay` | `500d7143e223a9b90dfd0e85de11596fb58489ba7a4f506d869f3ab1812a4572` | `9745ea5697e4b34eb2bd7735345e35f40a7908f91c3787350cb9907a52ab9255` | 1 declarações/Code digests divergentes |
| `ItemTendonWhip` | `7d0ce3e97d7470f064fa7d340f0105d0d0c7afb943ab2fdc5863c47670a5249c` | `7d0ce3e97d7470f064fa7d340f0105d0d0c7afb943ab2fdc5863c47670a5249c` | idêntica |
| `ItemVineLasso` | `6990ae77f89e61c69525092dfae38d178b5fd26abe356f3ed1133c435ec76332` | `6990ae77f89e61c69525092dfae38d178b5fd26abe356f3ed1133c435ec76332` | idêntica |
| `MenuTransmutationTable` | `e4f3700261fe9bbb0a8895359dc98739337595cb07b3c0fe0a9480f6de4d5e76` | `e4f3700261fe9bbb0a8895359dc98739337595cb07b3c0fe0a9480f6de4d5e76` | idêntica |
| `MessageTransmuteFromMenu` | `19f5adc1a384c085a2cd511fac3c9afcecf2d4eecc58ac46ea57fbd4c1a34e84` | `19f5adc1a384c085a2cd511fac3c9afcecf2d4eecc58ac46ea57fbd4c1a34e84` | idêntica |
| `MessageTransmuteFromMenu$Handler` | `b2ebdc3a88d6aecf68290ae2376fa4c3ee8885b3aff71260cbf0b4986f199146` | `b2ebdc3a88d6aecf68290ae2376fa4c3ee8885b3aff71260cbf0b4986f199146` | idêntica |
| `ServerEvents` | `4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634` | `6e6ef2dbac14f1c98e018d477a75b9e400492b62826684f3f997a91cbe38f042` | 3 declarações/Code digests divergentes |
| `TileEntityTransmutationTable` | `4879c9f0072866d0d594731538e0eaa509696505ea7b6ade79c19d4a885a1783` | `4879c9f0072866d0d594731538e0eaa509696505ea7b6ade79c19d4a885a1783` | idêntica |
| `TransmutationData` | `6cd6976c9ec3d35f908fcf7dfe956a88e9f7b19dcb7be73da5ddc38477a0d8de` | `6cd6976c9ec3d35f908fcf7dfe956a88e9f7b19dcb7be73da5ddc38477a0d8de` | idêntica |

### Disposição funcional das três raízes históricas

- **Dimensional Carver:** `ItemDimensionalCarver` difere em quatro Code/declaration fingerprints: onPortalOpen, onUseTick, releaseUsing, shouldCauseReequipAnimation. As projeções dos três métodos selecionados diferem. Comparei as âncoras por offset, opcode e símbolo resolvido: `onUseTick` 195 instruções/84 âncoras em ambas; única diferença nessa projeção resolvida é @5, `LivingEntity.swing(InteractionHand)V` invokevirtual substituído por `AMCompat.swing(LivingEntity,InteractionHand)V` invokestatic. onPortalOpen (44/21) e releaseUsing (7/1) têm âncoras resolvidas idênticas; isso não é igualdade do método inteiro. EntityVoidPortal e AMTeleportQueue são byte-idênticos; ServerEvents mudou, mas onLevelTick não divergiu na projeção. Receita dimensional_carver, loot void_worm e tag void_portal_ignores inalterados. Próximo: examinar novo helper swing, demais deltas relevantes e factories antes de reancorar.
- **Item Transmutation:** MenuTransmutationTable, TileEntityTransmutationTable, BlockTransmutationTable, TransmutationData, MessageTransmuteFromMenu, seu Handler e AMNeoNetwork$1 são byte-idênticos. Receita e três loot pools inalterados. Custo/config e autoridade de registro dependem de CommonConfig/AMConfig/AMItemRegistry alterados; confirmar os campos/callers efetivamente relevantes. Não substituir a certificação histórica ainda.
- **Void Worm Summoning:** ItemMysteriousWorm e EntityVoidWorm byte-idênticos; capsid recipe, loot e advancement relevantes inalterados. AMConfig/CommonConfig e registros alterados: localizar o trio de configs de invocação/saúde e factory. A evidência anterior de offsets está corroborada, mas não há equivalência integral transitiva.

### Alteração do inventário

Classes: 1270 → 1279 (+10/−1). Os dez novos caminhos incluem apresentação Rainbow, AMRoadrunnerTargetsMenu, AMBreathAirGoal, AMPetInteract e dois auxiliares de item handler; remoção LayerRainbow$1. Dados sob data/alexsmobs/: +3 (seal_junk loot, roadrunner_targets tag, leafcutter_anthill feature), −0, 1 alterado (seal_reward loot). Nenhuma dessas diferenças cria automaticamente nova magia; alteração de universo integral ainda não demonstrada.

### Nove fichas individuais parciais

O critério anterior excluía armas/mobilidade da métrica mágica estrita. O escopo atual de interoperabilidade inclui estas ações independentes: [Blood Sprayer](actions/blood-sprayer.md), [Enderiophage Rocket](actions/enderiophage-rocket.md), [Hemolymph Blaster](actions/hemolymph-blaster.md), [Pocket Sand](actions/pocket-sand.md), [Shield Of The Deep](actions/shield-of-the-deep.md), [Squid Grapple](actions/squid-grapple.md), [Stink Ray](actions/stink-ray.md), [Tendon Whip](actions/tendon-whip.md), [Vine Lasso](actions/vine-lasso.md). O relatório demonstra classe de item e callback nativo para cada uma; receita correspondente existe e é hash-idêntica entre versões. Oito classes idênticas e Stink Ray divergente no método use (47 instruções/17 âncoras em ambas; @72 Player.drop substituído por AMCompat.drop). O registro completo, consumidores finais, parâmetros e demais limites continuam individuais nas fichas. **Recorte observado de fichas 3 → 12 (+9 parciais); contratos históricos 3, novos certificados 0; raízes mágicas estritas inalteradas.** Não confundir com universo 2.3.0 fechado. No índice global desta branch, 2534 → 2543 fichas detectadas; numerador de contratos permanece 755. Próximo lote: fechar consumidores causais de Blood Sprayer/Enderiophage Rocket/Hemolymph Blaster e as três migrações existentes, reutilizando classes e recursos já comparados. `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED`.

## Lote causal de consumidores 2.3.0 — 02/12/2026

[CI 46947246216, job 143698850639](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46947246216/job/143698850639), HEAD 4c0565ad5b8c6088b5cf8fcc5f1b74ca429c7679: 31/31 checks aprovados. [Artefato 15642922541](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46947246216/artifacts/15642922541), ZIP 365049 bytes SHA-256 1ba4124e47cf6b6b75e2c781c05432d18ad62833608fd01b5f21fce3020d2089; report.json 1531802 bytes SHA-256 321589676208c473251b179b4d07f28a095fef3be57be01d7c02b374d60140e8; consumers.json 1880088 bytes SHA-256 8ed21f8193e11fd5ced03697bc64ab0ffe95dde9137cba574e184ff064abdf14. ZIP e JSONs baixados e hashes conferidos localmente. Reprodução pelo auditor existente com --consumer-output. Nenhum corpo de implementação redistribuído.

Doze fichas atualizadas: [blood-sprayer](actions/blood-sprayer.md), [enderiophage-rocket](actions/enderiophage-rocket.md), [hemolymph-blaster](actions/hemolymph-blaster.md), [pocket-sand](actions/pocket-sand.md), [shield-of-the-deep](actions/shield-of-the-deep.md), [squid-grapple](actions/squid-grapple.md), [stink-ray](actions/stink-ray.md), [tendon-whip](actions/tendon-whip.md), [vine-lasso](actions/vine-lasso.md), [dimensional-carver-passage](actions/dimensional-carver-passage.md), [item-transmutation](actions/item-transmutation.md), [void-worm-summoning](actions/void-worm-summoning.md). Nove ações novas permanecem parciais; três contratos históricos preservados, sem reancoragem integral. Coleta não resolveu factories AMEntityRegistry com method handle de construtor (projeção de <clinit> vazia); faltam dimensões registradas e consumidores específicos identificados por ficha. Não expandir para auditoria integral do provider. Recorte 12, certificados históricos 3; sem alteração do denominador. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Main reconciliada com #1317, sem sobreposição dos arquivos.

## Fechamento incremental de lacunas — 02/12/2026

Releitura do consumers.json (artefato 15642922541): autoria/predicado e fórmula de shoot do mosquito; política exata de quatro slots de Squid Grapple, inclusive substituição round-robin; fórmula quadrática por eixo de tração, resolução do vínculo e devolução do Vine Lasso. Evidências anexadas nas fichas individuais sem nova coleta desses fatos. O coletor existente foi ampliado para localizar factories de entidade por bootstrap de construtor, defineSynchedData, helpers materiais de dano/escudo/devolução, clamp do mosquito e superfícies de registro/slots de transmutação. A nova execução deve preencher lacunas do relatório anterior; nenhum novo workflow, ledger ou certificado. Main reconciliada com o lote Alshanex End Mayhem; sem sobreposição dos arquivos.

## Evidências de registro e consumidores — 02/12/2026

[CI 46996204008, job 143876178256](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46996204008/job/143876178256), HEAD cb0ea76124a1eb2d9f095377468e454c6528b65c, diferencial SUCCESS. [Artefato 15667595818](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46996204008/artifacts/15667595818), ZIP 379076 bytes SHA-256 6a87d0bd26d4f095b54f31082780be504cbe18fe3d2752256a159b3674ffe59d; report.json 1531802 bytes SHA-256 321589676208c473251b179b4d07f28a095fef3be57be01d7c02b374d60140e8; consumers.json 2055264 bytes SHA-256 d3f9216437187165390be3d4632c3391b70d60fc5594917d567590ff8c328672. ZIP e JSONs conferidos localmente. 34 classes no recorte, dez factories com bootstrap construtor e Supplier: mosquito_spit 0.5×0.5, hemolymph 0.5×0.5, sand_shot 0.95×0.65, enderiophage_rocket 0.5×0.5, squid_grapple 0.5×0.5, fart 0.7×0.3, tendon_segment 0.1×0.1, vine_lasso 0.85×0.2, void_portal 0.5×0.5 MISC, void_worm 3.4×3.0 MONSTER; fireImmune em todas, sem inferir geometria dinâmica. 12 fichas complementadas. Void Worm Summoning revalidado em 2.3.0 no ledger, preservando certificado histórico na ficha e selos; numerador inalterado. 1/12 revalidados 2.3.0, 3/12 certificados no recorte (1 atual, 2 históricos), 9 parciais. A coleta complementar retém apenas bootstraps das janelas selecionadas e declarações para resolver herança/callbacks ainda materiais, sem criar workflow. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento de predicados e callbacks — 02/12/2026

[CI 46998017296, job 143882620640](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46998017296/job/143882620640), HEAD f0f74a4e7258856c0d4ec4a18d21d11b25ad2147, job diferencial SUCCESS. [Artefato 15666579488](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46998017296/artifacts/15666579488), ZIP 433682 bytes SHA-256 dea1e95aa376dd5946a01b7e26c6a62603988b918e9633628b53e9c2b998d491; report.json 1531802 bytes SHA-256 321589676208c473251b179b4d07f28a095fef3be57be01d7c02b374d60140e8; consumers.json 2467623 bytes SHA-256 99750750d5b9172292d84e1f6ad148e8fb16957f13eed7d7103ee6df5e68671c. ZIP e JSONs baixados e hashes recalculados. Reutiliza relatório diferencial e duas coletas anteriores; não há novo auditor/workflow.

**Seis novos certificados estáticos nível 2, publisher 2.3.0:** [blood-sprayer](actions/blood-sprayer.md), [hemolymph-blaster](actions/hemolymph-blaster.md), [pocket-sand](actions/pocket-sand.md), [squid-grapple](actions/squid-grapple.md), [stink-ray](actions/stink-ray.md), [vine-lasso](actions/vine-lasso.md). A ligação material de canHitEntity, isAir, checkLeftOwner, política de gancho e ciclo de soltura do laço foi fechada. Sem duração fixa de alcance quando o provider usa trajetória; efeitos host aceitos e configuração implantada não inferidos. Dossiês mantêm histórico das fases, com status vigente no fechamento individual. **Correção Tendon Whip:** DAMAGE 5 é default de sincronização, não valor normal; primeiro tick chama onJoinWorld e recalcula via modificadores ATTACK_DAMAGE ou decaimento da cadeia. **Shield of the Deep:** encontrado consumidor de EXSANGUINATION e ar; ainda falta efeito próprio. **Item Transmutation:** bootstraps de mensagens vinculados, fábrica de menu/bloco ainda parcial. Dimensional Carver e Transmutation preservam certificação 2.1.13, Void Worm 2.3.0. Enderiophage Rocket, Shield e Tendon parciais. 9/12 certificados no recorte, sendo 7/12 em 2.3.0 e 2/12 históricos. Universo integral não fechado, denominador não alterado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Retomada delimitada — cinco pendências — 02/12/2026

HEAD `78c9819c1d0ef9df9e3a3105e7cb6d97a5812d38`: 67/67 checks aprovados, incluindo consistência dos índices; review Codex exibido ainda é do HEAD anterior 29872af, portanto não representa revisão da ponta final. Seis contratos novos e revalidação Void Worm não serão reabertos. O artifact 15666579488 demonstra que EffectExsanguination, ILeftClick e MessageSwingArm$Handler existem, mas não contém os corpos materiais faltantes. AMMenuRegistry declara lambda$static$0()MenuType, AMBlockRegistry contém factories e registerBlockAndItem; os corpos necessários não foram retidos. ServerEvents declara onPlayerLeftClick(LeftClickEmpty) e onPlayerAttackEntityEvent(AttackEntityEvent), sem prova da ligação a ILeftClick. O mesmo auditor agora possui modo --closure-output, que usa ambos os hashes fixos, localiza referências tipadas ao ILeftClick/EffectExsanguination e aos campos SHIELD_OF_THE_DEEP/EXSANGUINATION, analisa somente os consumidores relevantes, factories de transmutação e deltas de Carver. Não reexecuta os modos --output/--consumer-output já aprovados nesta coleta; continuam disponíveis para reprodução. O relatório de projeções remove somente índice de constant pool resolvido, preservando operandos e saltos; igualdade de projeção não é prova automática de equivalência. Enderiophage Rocket permanece condicionado à fronteira host FireworkRocketEntity de Minecraft 1.21.1/NeoForge 21.1.250; sem fonte binária ou patch exato suficiente neste ambiente, não inventar valores herdados. Nenhum novo certificado nesta publicação; 9/12 no recorte (7 atuais, 2 históricos). NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento diferencial e dois novos contratos — 02/12/2026

[CI 47007124350, job 143915141062](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47007124350/job/143915141062), HEAD 4599460eeb50c33f075a5e7a2b790e80cd3b99d7: 67/67 checks aprovados e review Codex sem apontamentos. [Artefato 15673675883](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47007124350/artifacts/15673675883), ZIP 214309 bytes SHA-256 911b42c53179be3b2ac236578291ec503ca49e775c49284e6eb0d4d62458f412; closure.json 3144039 bytes SHA-256 4b8ae298c9244eb9838a464f5cb8665fe474e0a9d44e65291b4049c3229c81c0. ZIP e JSON abertos e hashes recalculados. Comparação resolve três corpos iguais de Carver e única substituição swing; factories menu/bloco e registro de rede de transmutação revalidados; Exsanguination e dispatch ILeftClick fecham os contratos específicos Shield/Tendon. **11/12 no recorte, todos os 11 em 2.3.0**; 2 novos certificados e 2 reancoragens nesta sessão. Sem contagem separada de Exsanguination no recorte de ações; avaliar identidade independente na ampliação futura de efeitos. Enderiophage Rocket ainda parcial: falta comportamento herdado material de FireworkRocketEntity no host 1.21.1/21.1.250. Main reconciliada com Ice Age 5.1 de outro agente: preservada sua entrada e índices; ledger 764/2543, 930 fichas catalogadas. Universo integral não fechado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Recorte independente de efeitos — 05/12/2026

Reutilizado [CI 47009911632, job 143924769661](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47009911632/job/143924769661) SUCCESS no HEAD 53898c0ca46d12a7e9c06ba9dfdde02633e9af99; [artifact 15675140022](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47009911632/artifacts/15675140022). ZIP 214309 bytes SHA-256 1c9ba72f2e72372ae826ff48759c7a2aa761fbffb81c8a1468d67f4da161e9ed; closure.json 3144039 bytes SHA-256 4b8ae298c9244eb9838a464f5cb8665fe474e0a9d44e65291b4049c3229c81c0. Ambos abertos e hashes recalculados nesta sessão. Dois produtores tipados e consumidor nativo de [Exsanguination](effects/exsanguination.md) comprovados, contrato independente, não nova raiz de magia nem repetição de Shield. A classe é byte-idêntica em 2.1.13 e 2.3.0. Recorte anterior 12 ações/11 certificados; novo recorte 12 ações + 1 efeito, 12/13 certificados na branch, todos publisher 2.3.0. Enderiophage Rocket continua parcial pela fronteira host herdada. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

### Ampliação de inventário com prova de artefato

O report.json do [artifact 15666579488](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46998017296/artifacts/15666579488) foi reaberto e SHA-256 321589676208c473251b179b4d07f28a095fef3be57be01d7c02b374d60140e8 recalculado. Lista 1279 classfiles; 18 classes Effect* em effect/ (BugPheromones, Clinging, DebilitatingSting, Earthquake, EnderFlu, Exsanguination, Fear, FleetFooted, KnockbackResistance, LavaVision, MosquitoRepellent, Oiled, OrcaMight, PoisonResistance, PowerDown, Soulsteal, Sunbird, TigersBlessing). São candidatas, não prova de 18 registros ou relação 1:1. Confirmar AMEffectRegistry completo e consumidores. Recursos data/alexsmobs/enchantment/ contêm board_return, lavawax, serpentfriend, straddle_jump; data/alexsmobs/damage_type/ contém farseer e freddy. Os dois tipos de dano já têm factories e dados retidos em consumers.json SHA-256 99750750d5b9172292d84e1f6ad148e8fb16957f13eed7d7103ee6df5e68671c, mas produtores/tags/consumidores não fechados. Não declarar candidatos certificados nem contar como fichas existentes. Próximo lote: registro e efeitos nativos, sem reabrir ações certificadas. Universo integral não fechado.

### Continuidade e reconciliação

PR canônico #1321, branch catalog/alexsmobs-230-differential-20261202; base main 22ad1820a85924e2f662bc6a9795dbd7ca7d4f67. Desde merge-base 17e47e0968bfc4517e3a148dd47058f2e986ef98, 33 commits da main, sem conflito em arquivo exclusivo do provider; ledger e índice geral reconciliados semanticamente. Três entradas históricas Alex's Mobs na main permaneciam idênticas ao merge-base. Preservadas as demais entradas da main e os 11 contratos existentes na branch; nova certificação Exsanguination. Main considerada: 3/3 fichas observadas; 897/2681 contratos globais; 4/164 fechamentos documentais, 0/164 providers integralmente certificados. Branch reconciliada: 12/13 contratos locais, 906/2691 globais; sem promoção de provider. CI do novo HEAD requerida; merge parcial proibido.

## Lote de efeitos independentes — 05/12/2026

CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente. Relatório independent.json (2051737 bytes) obtido no HEAD c027baaadfa540217434c6a290f1ddfb01f16ad8, base 22ad1820a85924e2f662bc6a9795dbd7ca7d4f67; ambos JARs publisher SHA-256 conferidos pelo job. 24 raízes de inspeção, 37 classes com referências tipadas, 6 recursos JSON; 19 registros de MobEffect e 15 Potion confirmados no <clinit> de AMEffectRegistry, com factories e bootstraps. O mesmo EffectSunbird produz dois IDs independentes (curse=false/true). O scan não prova todos os consumidores indiretos, e o relatório não certifica por si só.

**Lote publicado:** três novos contratos — [Oiled](effects/oiled.md), [Poison Resistance](effects/poison-resistance.md), [Soulsteal](effects/soulsteal.md). Cinco parciais — [Bug Pheromones](effects/bug-pheromones.md), [Clinging](effects/clinging.md), [Knockback Resistance](effects/knockback-resistance.md), [Sunbird Blessing](effects/sunbird-blessing.md), [Sunbird Curse](effects/sunbird-curse.md). Sem reabertura dos 12 certificados anteriores. Recorte de fichas 13→21, contratos 12→15; 12 ações/11 certificados e 9 efeitos/4 certificados. Registro de 19 efeitos comprovado, mas só 9 fichas de efeitos existem neste lote; a métrica 15/21 não é o universo integral.

### Receitas de poções

AMEffectRegistry.registerBrewingRecipes(PotionBrewing.Builder)V chama registerBrewingRecipes0; em exceção chama brewingRegistrationFailed. ServerEvents.onRegisterBrewingRecipes(RegisterBrewingRecipesEvent)V @4 liga o produtor. ProperBrewingRecipe (class SHA-256 8f242e36fda3d57b7bfb9455d89477f363fb529e4ed77e59b2b3671cee64ee45) construtor delega BrewingRecipe e guarda stack de entrada. isInput(ItemStack)Z Code SHA-256 a5bb4018a6072364371c92318659fbcf8cca9c118c70935e4bb0ad24731ead18 exige não nulo, isSameItem e isSameItemSameComponents. Não basta igualdade de tipo da poção; aceitação/consumo do ingrediente e operações do brewing stand pertencem ao host. Variantes de duração/amplifier documentadas nas fichas de efeito como produtores, sem inflar magias/casts. Speed III usa efeito vanilla, requer disposição própria como rota de brewing. Ainda avaliar famílias e identidades restantes.

Reprodução no mesmo workflow: `python3 docs/qa/alexsmobs_230_differential.py --old old.jar --new new.jar --javap "$JAVA_HOME/bin/javap" --output report.json --independent-output independent.json`. Próximo lote: efeitos ainda sem ficha, encantamentos, damage types, fronteira host do foguete; não repetir auditoria já suficiente. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. CI 47588917181 de índices e 47588917226 diferencial aprovadas para HEAD anterior; novo HEAD precisa validação. Main permanece sem merge do provider.

## Lote de inventário restante — 05/12/2026

Mesmo artifact 15962321343, sem novo replay. Dez fichas de MobEffect restantes, quatro encantamentos e dois tipos de dano documentados individualmente com proveniência SHA-exata, parâmetros e consumidores retidos. Todos os 19 registros MobEffect agora têm ficha (4 certificados, 15 parciais); 4 encantamentos e 2 tipos de dano parciais. Tags e regras materiais dos tipos de dano ainda não fechadas, portanto sem promoção de certificados. Recorte 12 ações + 19 efeitos + 4 encantamentos + 2 tipos de dano = 37 fichas, 15 certificados; não universo integral. As 16 novas fichas não são 16 casts. Ledger global inalterado 909 certificados; 2715 fichas observadas na branch, 1075 catalogadas. Preservar 2.1.13 na modlist e fingerprint 2.3.0 histórico; NO_MUTATION, QA/hook separados. Próximo: helpers e callsites materiais dos efeitos/veículo, tags de dano e host do foguete; poções, equipamentos e demais mecânicas ainda exigem disposição. Nenhum merge parcial.

## Complemento de poção e lacunas causais — 05/12/2026

A modlist publicada foi reconfirmada: `PROJECT-INSTRUCTIONS/modlist/modlist.md` blob 333c985699cd54cf0a7b622ff4d531f144507d73, dossiê 2.1.13 blob 1f54b22afbf7aaa6adcd8dff502e5751bbdb19f9; NeoForge 21.1.250. 2.3.0 tem fingerprint físico histórico, não substitui a versão selecionada na modlist. Os 15 certificados 2.3.0 permanecem históricos válidos para esse publisher; **não equivalem a 15 certificados da versão 2.1.13**. O novo modo coleta os corpos independentes do publisher 2.1.13, ainda não retidos, e complementa os helpers/consumidores materiais ausentes nos dois artefatos, com tags relevantes. Não replay dos corpos independentes 2.3.0 já disponíveis. Foco: efeitos, encantamentos, damage types; ainda resta fronteira FireworkRocketEntity host e outras mecânicas.

[Speed III](potions/speed-iii.md) é a 38ª ficha observada: rota de poção que fornece efeito vanilla, 2200 ticks amplifier 2, input STRONG_SWIFTNESS e GAZELLE_HORN. As 14 demais Potion são variantes de seis MobEffect próprios já documentados nas fichas correspondentes. Ficha parcial: validação de ingrediente, versão e host. Sem alterar denominador de magias estritas. Branch 15/38 contratos estáticos, 909/2716 globais; main 22ad1820a85924e2f662bc6a9795dbd7ca7d4f67 com 3 contratos históricos do provider. O recorte não fecha o universo.

CI anterior 49ecfaa0c01d0a12fc658c5d7f96cd437a9eb0ea: [47591802586](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47591802586) falhou exclusivamente no gate rendered index drift do INDEX.md do provider (2715 fichas/909 certificados/164 providers coerentes). Causa localizada: separador de alinhamento da tabela Subpastas divergente do gerador; corrigido de forma determinística, sem relaxar testes. [47591802381](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47591802381) diferencial e [47591802456](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47591802456) build geral SUCCESS no HEAD anterior. 45/66 workflows falharam no snapshot; não declarar aprovação integral. Acesso direto ao publisher no ambiente da sessão falhou DNS; reutiliza-se CI com hashes pinados. Novo HEAD exige validação, sem merge parcial.

## Fechamento de dois efeitos N2 — 05/12/2026

CI 47596734222 job 145915367503 SUCCESS; artifact 15965670524 ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. Comparado com independent.json 2.3.0 (artifact 15962321343). Index CI 47596733893 SUCCESS. Bug Pheromones e Sunbird Blessing: contratos N2 com produtor, consumidor, predicado/tag, área e periodicidade fechados. Ledger primário 2.1.13 para ambos, evidência 2.3.0 mantida nas fichas. 17/38 recorte; efeitos 6/19; 911/2716 estáticos e 1077/2716 catalogados na branch. Modlist permanece 2.1.13. Restantes exigem reancoragem quando a cadeia completa for provada; sem merge parcial.

## Autoridade primária das três ações históricas — 05/12/2026

Restaurados no ledger da branch os certificados 2.1.13 de Dimensional Carver Passage, Item Transmutation e Void Worm Summoning, existentes na main `22ad1820a85924e2f662bc6a9795dbd7ca7d4f67`. Provas independentes 2.3.0 permanecem nas fichas e no histórico do ledger de `320619802d8c2f03a4b82da8a74719bf88a9a25b`. Não há novo certificado contado: total permanece 17/38; 5 primários 2.1.13 e 12 primários 2.3.0. Sem reabertura de objetos certificados; troca de autoridade por divergência entre modlist documentada e fingerprint posterior. NO_MUTATION.

## Reancoragem de quatro efeitos certificados — 05/12/2026

CI 47596734222 job 145915367503 SUCCESS; artifact 15965670524 ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. Comparação direta com independent.json 2.3.0 (artifact 15962321343). Exsanguination, Oiled, Poison Resistance e Soulsteal: prova independente do publisher 2.1.13 obtida e confrontada com os corpos 2.3.0. Classfiles dos quatro efeitos idênticos; closure.json cobre ambos para Exsanguination; 44 métodos/bootstraps do registry iguais; comparação explícita de receitas e produtor Fish Oil (diferença de drop). Nenhum certificado recontado. 17/38, dos quais 9 primários 2.1.13 e 8 primários 2.3.0; global branch 911/2716. Modlist prevalece como versão documentada, não inferir estado físico atual. NO_MUTATION.

## Primeiro encantamento N2 — 05/12/2026

Lavawax fechado em ambos publishers; getEnchant, stack sincronizada, tag suportada, lookup registry e consumidor de servidor comprovados. Ledger primário 2.1.13. 18/38 no recorte, 1/4 encantamentos; 10 primários 2.1.13 e 8 primários 2.3.0; global 912/2716 estáticos, 1078/2716 catalogados. CI 47596734222 / job 145915367503 SUCCESS / artifact 15965670524; ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; confronto com independent.json 2.3.0 (artifact 15962321343). NO_MUTATION.

## Fechamento N2 — Earthquake, Fleet Footed e Board Return — 06/12/2026

CI 47598868027 / job 145922217631 SUCCESS / artifact 15967068079; ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. ZIP e membros recalculados nesta sessão; confronto com independent.json 2.3.0 (15962321343) e report.json/consumers.json (15666579488) para helpers. Reprodução no auditor existente docs/qa/alexsmobs_230_differential.py --remaining-output e --old-independent-output.

Três novos certificados primários 2.1.13; escopo do status Earthquake separado de ação ambiental da rolagem; Fleet Footed registra ordem do contador, modificador e aquisição condicional com ramo de consumo distinto; Board Return comprova referência do passageiro, condição de descarte e risco de null sem drop. Sem novas fichas: recorte 21/38 (13 primários 2.1.13, 8 primários 2.3.0), efeitos 8/19, encantamentos 2/4. Ledger branch 915/2716; catalogadas 1081/2716. Main 22ad1820a85924e2f662bc6a9795dbd7ca7d4f67 preservada. Todos os 66 workflows do HEAD 823ede628ed203abe7cbd5d671c4062c3e6a2202 foram SUCCESS; novo HEAD exige CI. Modlist publicada 2.1.13; divergência física histórica preservada. Próximo: Clinging, Debilitating Sting, Ender Flu, Fear, demais efeitos e encantamentos, reancoragem ações 2.1.13 e host do foguete. Universo aberto, NO_MUTATION, sem merge parcial.

## Fechamento N2 — Clinging e tipos de dano — 06/12/2026

CI 47598868027 / job 145922217631 SUCCESS / artifact 15967068079; ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; confronto independent.json 2.3.0 artifact 15962321343. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output e --old-independent-output.

Clinging: helper de coordenadas d2i, movimento e render delimitados. Farseer/Freddy: dados declarativos, factories, autoria e produtores comprovados; nenhum recurso de tag damage_type no publisher (não equivale a ausência de tags do host). Certificados independentes DamageType, sem certificar ataques completos. 24/38 recorte (16 primários 2.1.13, 8 primários 2.3.0), efeitos 9/19, tipos de dano 2/2. Ledger branch 918/2716, catalogadas 1084/2716. Main 22ad1820a85924e2f662bc6a9795dbd7ca7d4f67 preservada. Novo HEAD requer CI, universo aberto, NO_MUTATION. Próximo lote: efeitos e encantamentos restantes, reancoragem das oito ações e inventário de ações de mobs/itens.

## Coleta seletiva seguinte — 06/12/2026

HEAD de partida c4dd0d6613dd358745f3c29b5653fe5e4230bb3c: 24/38 estáticos, 16 certificados primários 2.1.13 e 8 primários 2.3.0. Evidências existentes remaining.json, old-independent.json, independent.json e consumers.json preservadas; a coleta anterior não é repetida. Novos modos --last-gaps-output (helpers nativos pendentes, predicates/goal bindings e janelas materiais de configuração) e --old-consumer-output (cadeias das ações na versão 2.1.13, aproveitando o mesmo seletor auditado). Relatórios ainda não executados neste checkpoint; Python compile e auditoria pinada serão executados na CI. Não interpretar igualdade de Code hash como equivalência de operandos simbólicos. Falta também resolver a fronteira de host onde material; não promover certificados por inferência. Sem alteração de gameplay, NO_MUTATION, sem merge parcial.

## Reancoragem das oito ações restantes — 06/12/2026

CI 47685366215 / job 146195559160 SUCCESS / artifact 16003330039; ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, last-gaps.json SHA-256 f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Recalculados nesta sessão; confronto consumers.json 2.3.0 artifact 15666579488 e closure.json artifact 15675140022. Comparação local das instruções usando opcode e operandos/símbolos resolvidos; invokedynamic resolvido para MethodHandle/descritor, não apenas índice CP. As 43 entradas de recursos retidas são iguais (conteúdo e hashes). Todos os métodos de registry selecionados têm projeção resolvida igual; não afirmar igualdade do registry inteiro. 25 métodos comuns AMCompat iguais por projeção simbólica. 7 classes Item principais byte-idênticas; Stink Ray delta explícito. Não inferir igualdade de outros métodos ou runtime.

Blood Sprayer, Hemolymph Blaster, Pocket Sand, Squid Grapple, Stink Ray, Vine Lasso, Shield of the Deep e Tendon Whip agora certificados primariamente em 2.1.13. Cada ficha conserva a prova anterior 2.3.0, inclui classes e cadeias observadas no publisher antigo, deltas materiais e limites. Não há nova ficha nem novo certificado contado: 24/38, todos primários 2.1.13; 918/2716 estáticos na branch. Main 22ad1820a85924e2f662bc6a9795dbd7ca7d4f67 preservada. Restam Enderiophage Rocket (fronteira FireworkRocketEntity), efeitos, encantamentos e poção vanilla; inventário integral permanece aberto. NO_MUTATION; sem merge parcial.

## 06/12/2026 — lote Straddle Jump, Tigers Blessing, Mosquito Repellent

Três contratos N2 certificados na versão primária 2.1.13, com corpos e limites nas fichas. 27/38 observadas, 27 primárias 2.1.13. CI 47598868027 (artifact 15967068079) e 47685366215 / job 146195559160 SUCCESS (artifact 16003330039); remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee, old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b, last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c, old-consumers.json 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6. SHA recalculados. Prova independente 2.3.0 preservada.

Não implica universo fechado, AI completa, aceitação host ou QA física; NO_MUTATION.

## 06/12/2026 — lote de reuso causal dos gaps

Base considerada 621e41e954396080351f168cb91abb71cc40cc04; HEAD anterior 4a4bfe627e2bf3b001163e94396e11278c6d8d24. Orcas Might certificado primariamente 2.1.13 (producer, targeting, modifier e remoção). Fear, Knockback Resistance, Sunbird Curse, Serpentfriend e Speed III receberam complementos primários com localizadores e lacunas residuais explícitas. Reutilizados relatórios binários já aprovados e a prova genérica host NeoForge 21.1.250; nenhuma nova coleta de JAR nem novo objeto. CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

Recorte branch 28/38 (28 primários 2.1.13), efeitos 12/19; global branch 922/2716 estáticos, 1088/2716 catalogados. Main permanece com 3 contratos históricos do provider; universo não fechado. Próximos: Debilitating Sting, Ender Flu, Fear, Knockback Resistance, Lava Vision, Power Down, Sunbird Curse, Serpentfriend, Speed III e Enderiophage Rocket conforme lacunas, bem como demais famílias independentes. CI novo HEAD requerida, sem merge parcial. NO_MUTATION.

## Checkpoint complementar 06/12/2026 — Lava Vision e Power Down

30/38 contratos N2 observados, 14/19 efeitos, primários 2.1.13. Complementos de targeting/opacidade em Debilitating Sting e gates/initialização de spawn em Ender Flu, ambos ainda parciais. Reutilização do publisher e host já auditados; índices/ledger reconciliados, sem fechamento do universo. PR #1321, sem merge parcial, NO_MUTATION. Próximo: completar restante e ampliar inventário; CI deste novo HEAD deve ser verificada.

## Checkpoint 06/12/2026 — Fear e Ender Flu

Fechados dois contratos estáticos primários 2.1.13 por reuso de remaining.json, old-independent.json, last-gaps.json, old-consumers.json e host pinado. Censo tipado de ID e FOV de Fear; produtores, três rotas de remoção, parâmetros de spawn e apresentação de Ender Flu. Corrigida a disposição de quatro goals de Serpentfriend, ainda parcial. Branch 32/38 (16/19 efeitos), global branch 926/2716 estáticos e 1092/2716 catalogados. Main preservada em 621e41e954396080351f168cb91abb71cc40cc04. CI novo HEAD requerida. NO_MUTATION, universo aberto, sem merge parcial. PR #1321.

## Coleta residual delimitada — 06/12/2026

32/38 contratos estáticos primários 2.1.13 certificados na branch. Seis fichas retidas como PARTIAL: Debilitating Sting, Sunbird Curse e Serpentfriend (produtores/predicados e consumidores ainda não projetados); Knockback Resistance, Speed III e Enderiophage Rocket (fronteira host exata). Acesso direto ao JAR e às distribuições host indisponível por DNS no ambiente desta sessão; CI oficial já comprovou o acesso e os hashes anteriores. Reutilizado o coletor existente com dois modos novos, --residual-output (JAR primário pinado, métodos materiais e inventário de declarações/registries) e --host-residual-output (overlay e SRG NeoForge 21.1.250 pinados). Relatórios não executados/verificados neste checkpoint; a CI requerida é a do novo HEAD. Nenhuma promoção por coleta, nenhum fechamento presumido do universo. PR #1321, NO_MUTATION, sem merge parcial. As provas anteriores permanecem disponíveis por seus hashes e runs registrados acima.

Complemento Enderiophage Rocket: cadeia nativa, factories, registry, receita e getItem ancorados no old-consumers.json 2.1.13; permanece parcial exclusivamente onde a física e o ciclo herdados do host são materiais. Nenhuma promoção ou alteração de contagem.


## 06/12/2026 — consumo dos relatórios residuais aprovados

CI 47713944491 no HEAD c479365f481684eea3c1b025b5ea512a9613e926: jobs 146285763329 e 146285763590 SUCCESS; artifact 16015359633 ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61, residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; artifact 16016359009 ZIP SHA-256 19df3e951319902eb9b37b3952c069d6f0aa358aa57e5135aa55c6f549465f82, host-residual.json SHA-256 b1018baea1c466ad700fa2ef55177c405458ff6007af5ad2b38c37406ef6b7a6. ZIP e JSON recalculados. Reproduzir docs/qa/alexsmobs_230_differential.py --residual-output ou --host-residual-output com os pins registrados no workflow existente. Evidência anterior primária old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee.

Fechados Debilitating Sting, Serpentfriend e Speed III; complementados Sunbird Curse, Knockback Resistance, Enderiophage Rocket sem promoção. Branch 35/38 observadas (17/19 efeitos, 4/4 encantamentos, 1/1 poção). Global branch 929/2716 certificados estáticos, 1095/2716 catalogados. Main considerada 621e41e954396080351f168cb91abb71cc40cc04, provider 3 contratos históricos na main. CI anterior 68/68 SUCCESS. A coleta de roster residual contém 652 classes candidatas e 4 registries; não equivale ao universo semântico fechado. Sem merge parcial. NO_MUTATION.


## 06/12/2026 — expansão do recorte de interoperabilidade

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

O recorte anterior de 38 fichas não era universo fechado. A prova de 652 classes, quatro registries e dossiê §3/6.4/7 identifica 24 objetos adicionais com mecânicas próprias, registrados individualmente como PARTIAL: [actions/echolocator](actions/echolocator.md), [actions/endolocator](actions/endolocator.md), [actions/falconry-glove](actions/falconry-glove.md), [actions/ghostly-pickaxe](actions/ghostly-pickaxe.md), [actions/skelewag-sword](actions/skelewag-sword.md), [actions/straddleboard](actions/straddleboard.md), [blocks/banana-peel](blocks/banana-peel.md), [blocks/capsid](blocks/capsid.md), [blocks/gustmaker](blocks/gustmaker.md), [blocks/sculk-boomer](blocks/sculk-boomer.md), [equipment/antler-headdress](equipment/antler-headdress.md), [equipment/cave-centipede-leggings](equipment/cave-centipede-leggings.md), [equipment/flying-fish-boots](equipment/flying-fish-boots.md), [equipment/froststalker-helmet](equipment/froststalker-helmet.md), [equipment/roadrunner-boots](equipment/roadrunner-boots.md), [equipment/rock-shell-chestplate](equipment/rock-shell-chestplate.md), [equipment/tarantula-hawk-elytra](equipment/tarantula-hawk-elytra.md), [equipment/unsettling-kimono](equipment/unsettling-kimono.md), [entities/guster](entities/guster.md), [entities/mimic-octopus](entities/mimic-octopus.md), [entities/mimicube](entities/mimicube.md), [entities/rocky-roller](entities/rocky-roller.md), [entities/skreecher](entities/skreecher.md), [items/mimicream](items/mimicream.md). Não são novos casts estritos; não houve certificado novo neste lote. 35/62 certificados na branch; 929/2740 globais observados; 0/164 providers integrais na main. Base 621e41e954396080351f168cb91abb71cc40cc04. CI anterior falhou por redação divergente em dois índices, corrigida no commit 838e38715489f0a03605a1497dbcf524340e051d; nova CI necessária. Próximo: três fronteiras finais do recorte inicial e corpos causais das novas fichas. Inventário mais amplo continua aberto.


## Complemento de continuidade — veículo

A ficha [Straddleboard](actions/straddleboard.md) ganhou fórmulas de movimento, atrito, montagem, retirada, dano e persistência com reutilização de remaining.json já verificado; permanece PARTIAL. Os 24 novos objetos não receberam certificado por identidade/declaracão. Coleta focal de novos objetos e três fronteiras iniciais publicada em d13e6d9d1628f8a5a9d57ab777368176d9358321; outputs ainda não confirmados. Outros candidatos do dossiê (resgate Cosmaw, slow falling Sugar Glider, Rain Frog, Mungus, Terrapin, Mantis Shrimp, Elephant, Blue Jay/Raccoon etc.) exigem triagem por mecanismo independente, não contagem de toda fauna nem multiplicação de componentes. Universo continua aberto.


## Checkpoint — fechamento Sunbird Curse por recurso idêntico

36/62 contratos observados na branch, 18/19 efeitos. Sunbird Curse fechado após recuperar a tag de alvo oficial com SHA-256 idêntico ao recurso do publisher 2.1.13; ver ficha para limites e reprodução. Quatro equipamentos aprofundados por reutilização de old-consumers.json: Centipede Leggings, Roadrunner Boots, Flying Fish Boots e Rock Shell Chestplate. Não promover esses quatro sem suas fronteiras restantes. 930/2740 N2 globais observados na branch, main 0/164 integral, 3 contratos históricos deste provider. Sem mudança de denominador neste lote. CI anterior em fila, novo HEAD precisa passar gates. NO_MUTATION, universo aberto.

## Checkpoint — fechamento Knockback Resistance e fronteira Rocket

37/62 contratos estáticos primários 2.1.13 certificados na branch (19/19 efeitos observados, sem fechamento do universo integral). Global branch 931/2740 N2 observados e 1097/2740 catalogados; main 3 contratos históricos do provider. A classe PercentageAttribute universal exata não sobrescreve a sanitização herdada; o Rocket recebeu a prova dos acessores de componente e dispatch de impacto/deflexão, ainda PARTIAL por inicialização de dados e stack padrão. CI 47728885449, jobs 146333409508 e 146333409967 SUCCESS, artefatos 16021416851 e 16021141883. ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0 e 19b5a2926248e344b26b04b1a930cb8f85e48a11ed9bb3688c4c92aa93e894ab; interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b e host-final.json SHA-256 1ca49ccbda105f104b972bcc56690e857b47a91a6dd86e9ffdf201bc06fc436c. ZIPs e JSONs lidos e hashes recalculados. Host NeoForge 21.1.250 universal.jar SHA-256 1f9cc68fe9ec0416475d34ce76e95a696b9721d5d338168563dab0632c3d2956; server overlay SHA-256 1808fab692dc44b2d474295d1cdd9f1fe8a7dceab4f594210873646fafdf1359; SRG SHA-256 26ca9c40d7e1681190b428583c38816852218e78df3f8bdb60a59a78503aec71. Reproduzir o workflow .github/workflows/alexsmobs-230-differential.yml no HEAD 3cb4bbb921600ca89b19019ea0642e78218bea7f com os mesmos pins.

NO_MUTATION. Base considerada main bbb2d2d99503dfd5dd4ac90088e62434b441f266, parent da branch 18f0b3c82257ff6d33a1a4fc168c9f5a257c144b. CI do novo HEAD requerida; não realizar merge parcial.

### Lote de aprofundamento — 8 fichas PARTIAL

- actions/echolocator.md
- actions/endolocator.md
- actions/falconry-glove.md
- actions/ghostly-pickaxe.md
- actions/skelewag-sword.md
- blocks/banana-peel.md
- equipment/tarantula-hawk-elytra.md
- items/mimicream.md

Projeções exatas do artifact 16021416851/CI 47728885449, hashes acima; material novo individualizado nas fichas. Mantidos 37/62 N2 certificados na branch; nenhuma promoção por evidência incompleta. Próximo lote: blocos, entidades e equipamentos remanescentes.

### Lote de blocos

Capsid, Gustmaker e Sculk Boomer aprofundados a partir de artifact 16021416851. Contratos parciais preservados; parâmetros, gates, consumidor e persistência registrados. Nenhum incremento artificial no ledger. 37/62.

### Lote de equipamentos

Sete fichas aprofundadas com factories e consumidores do artifact 16021416851; nenhuma nova certificação nesta etapa. 37/62. Próxima coleta: AMArmorMaterial, helpers e tags/dispatch que fecham as fronteiras materiais.

### Coleta focal subsequente

A coleta anterior permanece reproduzível e seus artifacts imutáveis. Acrescentadas opções --interoperability-followup-output e --host-followup-output ao auditor existente para material/atributos, helpers, lifecycle/AI, receitas e fronteiras host exatas. Workflow existente passa a coletar essas dependências, sem novo workflow ou distribuição de JAR. CI ainda não verificada; não promover fichas a partir da mera solicitação de coleta. Mantidos 37/62.

### Lote de entidades e veículo

Seis fichas receberam cadeia causal parcial a partir do artifact 16021416851; todas as 25 fichas restantes do recorte receberam aprofundamento nesta sessão (inclusive Enderiophage Rocket no primeiro commit). 37/62 N2 certificados. Nenhum novo objeto contado. Aguardando evidência focal do workflow no commit 541f75d73ba807a2ebb01c9f4a8c52cde30312ba; preservar limites de cada ficha.


### Revisão do denominador observado — Pupfish Locator

O registro SHA-exato 2.1.13 (`AMItemRegistry.<clinit>` @2304–2315, bootstrap 214 -> `lambda$static$119`) comprova um item distinto `alexsmobs:pupfish_locator`; `ItemEcholocator.use` @201–272 e `getNearbyPortals` @94–177 comprovam o modo PUPFISH, com vínculo factory ainda pendente. Ficha individual [actions/pupfish-locator.md](actions/pupfish-locator.md). O recorte passa de 62 a 63, com 37 N2; não é uma nova magia estrita. A coleta residual deve projetar factory, AMWorldData e mensagem/handler antes de certificação. Índices reconciliados, sem alterar ledger de certificados.

### 07/12 — reutilização de provas nativas e recursos com SHA idêntico

7 fichas PARTIAL aprofundadas: Capsid, Falconry Glove, Ghostly Pickaxe, Guster, Mimic Octopus, Skreecher e Unsettling Kimono. Reaproveitados artifacts 16021416851/16003330039/16015359633 com hashes recalculados; 11 recursos oficiais de tags idênticos ao publisher 2.1.13, sem presumir equivalência da versão-fonte. Condições de interação, probabilidades, gates, autoria do projétil, filtro de colheita, transporte e persistência detalhados. O workflow do HEAD a99c547f5705900ff2a629f631192102b716fd6b (main 028037004b5d10618b32834dc529537f20369e5a) já disparou run 47890804971 e gate 47890803985; ambos queued na consulta. Este lote só altera fichas/documentação, não modifica os inputs do coletor. 37/63 certificados observados; não promover novos contratos por prova ainda incompleta. NO_MUTATION.

## Checkpoint 07/12/2026 — equipamento N2

CI 47890804971/jobs 146880210628 (native) e 146880211227 (host), SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, ZIP SHA-256 3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26, interoperability-followup.json SHA-256 dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7; host 16090294334 ZIP SHA-256 b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745, host-followup.json SHA-256 5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0, NeoForge 21.1.250. Hashes recalculados. Reutiliza registro e consumidores dos artifacts 16015359633,16003330039,16021416851 já vinculados na ficha. Reprodução: workflow alexsmobs-230-differential e coletor --old-consumer-output / --interoperability-followup-output.

Certificados Antler Headdress, Cave Centipede Leggings e Roadrunner Boots; 40/63, 3/8 equipment; main 3 históricos, universo aberto. Sem hook ou QA física. Próximo: locators, Capsid/Mimicream e demais consumidores já coletados.

## Checkpoint 07/12/2026 — localizadores N2

CI 47890804971 jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451 ZIP SHA 3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26, interoperability-followup.json SHA dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7. Reutiliza artifact 16021416851, interoperability.json SHA 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Hashes conferidos. Workflow alexsmobs-230-differential e coletor --interoperability-followup-output.

Certificados Echolocator, Endolocator e Pupfish Locator; 43/63, 14/19 actions; main 3 históricos, universo aberto. Sem hook ou QA física. Próximo: Capsid/Mimicream e demais consumidores já coletados.

## Checkpoint 07/12/2026 — processamento e receita N2

CI 47890804971 jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451 ZIP SHA 3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26, interoperability-followup.json SHA dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7; 16021416851 interoperability.json SHA 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b; 16015359633 residual.json SHA d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd. Reproduzir workflow alexsmobs-230-differential, --interoperability-followup-output; hashes recalculados. Loot source https://github.com/Codx-org/AlexsMobsContinued/tree/e0dda181b999b3df09c4a4f7fd41e55f1b621ed8/src/main/resources/data/alexsmobs/loot_tables/entities : somente equivalência dos bytes dos recursos individuais comprovada, não do source integral.

Certificados Capsid e Mimicream; 45/63, 1/4 blocks e 1/1 items. Stock 2.1.13; sem homologar atomicidade/segurança de handlers e crafting, hook ou QA física. Universo aberto. Main 3 históricos.
