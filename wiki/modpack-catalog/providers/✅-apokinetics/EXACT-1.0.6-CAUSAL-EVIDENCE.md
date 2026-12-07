# Apokinetics 1.0.6 — evidência causal SHA-exata

**Estado: evidência binária reproduzida; contratos individuais ainda em fechamento.** Nenhuma certificação nova é inferida da simples existência de métodos ou do sucesso da extração.

## Artefato e reprodução

- Modlist física #029: `apokinetics-1.0.6.jar`, NeoForge, Minecraft 1.21.1.
- CurseForge projeto 1606442, arquivo 8790422; tamanho 1.323.324 bytes; SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`; SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`.
- [Workflow congelado](https://github.com/Gustavaopere/Black-Arcana/blob/99779cc2d8397a8c572a351dfd878e0d63d5527e/.github/workflows/apokinetics-106-causal-evidence.yml).
- [Execução SHA-exata, sucesso](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47587885399), job 145887135337. Java 21; extração seletiva por `javap -p -s -c`, listagem e hashing de recursos/classes. Grupos reportados: Pylon 26, Rotation 31, socket 29, consumer 8. São classes de apoio, não contagem de objetos catalogáveis.
- Fonte binária oficial: [CurseForge](https://www.curseforge.com/minecraft/mc-mods/apokinetics/files/8790422). Reprodução independente: baixar o arquivo exato, conferir os dois hashes e executar `javap -classpath apokinetics-1.0.6.jar -p -s -c <classe>` para as classes apontadas nas fichas.

## Doze definições individuais de Machine Gem

Todos os recursos abaixo são arquivos JSON regulares em `data/apokinetics/gems/`, com tipo `apotheosis:gem`, classe `apokinetics:machine`, bônus `apokinetics:machine`, weight 100 e quality 0,1. A contagem histórica de 13 entradas de recurso não constitui evidência de uma 13ª gema; esta inspeção encontrou 12 definições regulares e 12 membros do enum MachineGem.

Valores JSON na ordem Cracked / Chipped / Flawed / Normal / Flawless / Perfect. **Não confundir valores declarativos do JSON com defaults efetivamente derivados pelo código do provider.**

| ID | Valores JSON | defaultStrength do enum | SHA-256 do JSON |
|---|---|---|---|
| `apokinetics:conveyance` | 0.125 / 0.175 / 0.2125 / 0.25 / 0.3 / 0.375 | 0.25 | `d9e9b7015c4946c9cd31bbc810b2f6d3f2b4a464223f3c85f35831a18b4b6e4e` |
| `apokinetics:equilibrium` | 0.09 / 0.126 / 0.153 / 0.18 / 0.216 / 0.27 | 0.18 | `ebfb196c1694277e7642396396f15321d0a3a8b29c5418eae9a2f54612136be6` |
| `apokinetics:extension` | 5.333333 / 7.466667 / 9.066667 / 10.666667 / 12.8 / 16 | 10.666666666666666 | `6c861bbcc076b7c640aa90ca9b2f80e80a28339ea3cdb3a7f244972a5e7d4f7b` |
| `apokinetics:flowing` | 0.2 / 0.28 / 0.34 / 0.4 / 0.48 / 0.6 | 0.23333333333333334 | `e4fd5f5a993c35f78d6b16fe68a55090eea80497e0478776a73bca03298c1212` |
| `apokinetics:frostwork` | 1 / 2 / 3 / 4 / 5 / 6 | 1 | `dad9b2b751aa759420fb2f3e83faad9b8f7992d4c40c85b066a1cbfbe13f9940` |
| `apokinetics:ignition` | 0.125 / 0.175 / 0.2125 / 0.25 / 0.3 / 0.375 | 0.25 | `20c571ca10517390d57d69a7d5f97d7f39350c2e64f35f9b571e11a31c41cb19` |
| `apokinetics:impact` | 0.375 / 0.525 / 0.6375 / 0.75 / 0.9 / 1.125 | 0.5 | `687c866c5cddf134b15f8fb60f2bb0818b4f6ae9696292a5b952019472634eb3` |
| `apokinetics:momentum` | 1 / 2 / 3 / 4 / 5 / 6 | 1 | `eaf897725f2756505289a8b417a5113fd554f437c759b2ae0cc618232960f080` |
| `apokinetics:precision` | 0.15 / 0.21 / 0.255 / 0.3 / 0.36 / 0.45 | 0.2 | `65814dec23a249e0d6c4f9eb66ad76fec5ffeda876f543939dea0175b915bc93` |
| `apokinetics:rupture` | 0.375 / 0.525 / 0.6375 / 0.75 / 0.9 / 1.125 | 0.5 | `21bd367ec0a52242afbd3aaf97421d76ada0bab8522ec988d20ee9ded320e8b8` |
| `apokinetics:velocity` | 0.2 / 0.28 / 0.34 / 0.4 / 0.48 / 0.6 | 0.23333333333333334 | `d31a9f1b31aeb209ca859e21983dcc212c16210d221ae3ad2c977be5c295add3` |
| `apokinetics:yielding` | 0.2 / 0.28 / 0.34 / 0.4 / 0.48 / 0.6 | 0.26666666666666666 | `d65e9babf5f255501b2340e7296cb11f8d9999282b0d2cb27cf36fd9a7f63447` |

`MachineGem.gemId` usa namespace apokinetics e nome minúsculo do enum. `usesRecipeLevels` distingue Frostwork e Momentum. Para os demais, `AKConfig.defaultGemValue` calcula defaultStrength × defaultPurityScale; `AKConfig.gemValue` lê configuração e aplica strength configurado. `MachineGemEffects` incorpora Rotation sem Quanta e agrega conforme o tipo, com limites e eficácia da máquina. A discrepância entre JSON e defaultStrength (por exemplo Rupture: 0,75 versus 0,5) é real; não se deve assumir equivalência. Configuração efetiva de um mundo não foi fornecida e não é substituída por valores inventados.

## Fichas individuais

- [Conveyance](conveyance.md)
- [Equilibrium](equilibrium.md)
- [Extension](extension.md)
- [Flowing](flowing.md)
- [Frostwork](frostwork.md)
- [Ignition](ignition.md)
- [Impact](impact.md)
- [Kinetic Pylon](kinetic-pylon.md)
- [Momentum](momentum.md)
- [Precision](precision.md)
- [Rotation](rotation.md)
- [Rupture](rupture.md)
- [Velocity](velocity.md)
- [Yielding](yielding.md)

Os offsets de bytecode citados nas fichas referem-se à extração acima. Ainda faltam provas específicas de alguns consumidores e bindings; não promover certificados antes de fechar os contratos. Nenhum runtime novo, nenhuma alteração mutadora e nenhuma QA física alegada.

## Âncoras de classes

- `com/fishguy129/apokinetics/client/ApokineticTableRenderer$ClientFxState.class 4b3e2aa1629909cee7cefaa3abbf4aa2972f4f1a1d6f21a010a1d081225016b4`
- `com/fishguy129/apokinetics/client/ApokineticTableRenderer.class 9cd28e10d869a0527a42386656f9a7a8dbd42003a12975b546dfa3b56db2c246`
- `com/fishguy129/apokinetics/client/GemRotationClientEvents.class b3ea2712b1691e98fd430995feaf26d10891f6ed5bbefa4c43785d87a7a19b96`
- `com/fishguy129/apokinetics/client/KineticPylonClientEvents.class 6c3bdb2282e8718ee842210b8e48ec6c44058a2fc770f7d2a2a80e688dbce7b0`
- `com/fishguy129/apokinetics/client/KineticPylonParticles$ClientState.class 62d83ab7ed6e5e00cd9c421d2e623a3f3f6b694b52b6c8511c258e0eddbc88f0`
- `com/fishguy129/apokinetics/client/KineticPylonParticles.class 6be195cb5bc699bd1ac048a96f67bbd328a17c5a87bb0b3d459536c5b94fdbda`
- `com/fishguy129/apokinetics/client/KineticPylonRenderer$CogAnimationState.class 44f89e1eddb8455af4cb25007c819080395f0e7ba66f9ef165c0e80846637d11`
- `com/fishguy129/apokinetics/client/KineticPylonRenderer.class b94709e7c28e73126676133a5426d807bc3f6e3baefd1fa5fa91b3a2af2b53cd`
- `com/fishguy129/apokinetics/client/KineticPylonTooltip.class eacbee11f221e9127113204d17f8431a8f71863e05fb66cca622a860e8a4e899`
- `com/fishguy129/apokinetics/client/MachineGemOverlayRenderer.class 742aea4681975c7e02446bc7caa9b70c7983a7ec61d47910482ed2c943b26293`
- `com/fishguy129/apokinetics/client/MachineGemWorldOutlineRenderer$RenderTypes.class 692fdedf620508c2fc297a42947fdd8063a0a4be1470f97dffb28178cf4fa46d`
- `com/fishguy129/apokinetics/client/MachineGemWorldOutlineRenderer.class c2ca424eadc2520f9236f05882624c3b30ed42274c755ebcd1d215eb8c3adb15`
- `com/fishguy129/apokinetics/compat/apotheosis/MachineGemBonus.class ac0be4bd157d91f0b2038b02a118a97c69b1573b0d831d459d7f0e749ff51ef6`
- `com/fishguy129/apokinetics/compat/jade/ApokineticTableJadeProvider.class 8b8a95ef6c70a653f955c04e0fcdf7e58367d446740dce1dcee2fb3c60d43441`
- `com/fishguy129/apokinetics/compat/jade/KineticPylonJadeProvider.class 7e47ef2f6a7019ff8b3dbddb3707637a94b9066cc67acb1f7c5afc0a91e8c833`
- `com/fishguy129/apokinetics/compat/jade/KineticPylonPlayerJadeProvider.class 1189be2a7832d74fa1fb96dc4ff6ec94ec52d6c0fa2cabad5d318b8bfdf7a591`
- `com/fishguy129/apokinetics/config/AKConfig$1.class 08bc0043e6a4d97493e6dd0bb741df0ec8c20fc84ae9c875d55fea0142f046c5`
- `com/fishguy129/apokinetics/config/AKConfig$RotationThresholdCache.class b81fc852d8868b990f746f084c9af6586cca6d7044d13e8503323f9c8356cd48`
- `com/fishguy129/apokinetics/config/AKConfig.class 0ce5c3054d2fd85a0cd0d6804e21ba7d554cbd04beae337db977e4fc76eb66b9`
- `com/fishguy129/apokinetics/content/MachineGem.class bf4930706b0ea0bd5c6976934d7a2f9b541828c2ead208bcc707216bf45a6822`
- `com/fishguy129/apokinetics/content/item/ApokineticTableItem$LevelRow.class d0c45298dc6fd44b3880f900e6cfd7eebdc6f2fa36b7ec373c124b08f399f536`
- `com/fishguy129/apokinetics/content/item/ApokineticTableItem.class 5681b463f240866851d08282af3484893b5fdff9e9906131edbdb737ec88e2e6`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlock.class b89e656eda4a3e3f9cf69044e452ac10ba96ef39e7de36d0597f7e5e9ff2d7df`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockEntity$ConfiguredSources.class c1db4ddabed1083cc77b6f496af0566b1d96486a789df5a0d23e20043e7a4767`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockEntity$KineticCandidate.class 1f867f28906cc4767b8316c38c3cfe57cc4c12e08433f08f230ac1b5d76d52df`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockEntity$MachineLink.class 0164f7f556641720eda7ef3c7c72a220c7415265deed10839092f7c6f730ce3a`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockEntity$ScanProgress.class 5b976330fcf60deaa7bc0c151bd94a73b2008ddbbd1ea46c43a862061a538f2b`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockEntity$ScanResult.class 7e22a2c03d13400ccf822583f99f8dc550bd12c4fdb3b8da2c6ccbb06a09ae97`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockEntity$SourceLink.class 050627a0bdb729c2cd7b6d5546d7d04a5152eebedf7abbbf7b53c5ff496fb0e0`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockEntity$SourceMatcher.class ae28ac7cad919f3009352fd3ffe6326b5c510303236b6b9eef67a2897698b8a7`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockEntity.class a5308e1fe424b665032e5687fed494b9557905644d1401f520a64ddd3daa0c41`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonBlockItem.class 7e888dc81c7308194343f1bb9e88126aa72936aebc761566168fc2ff322b1a8e`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonCuriosCompat$EquippedCurio.class e222f7fd7fc5e4181ae947b29181be523b750e0686fe7a6a824782e9d1e62023`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonCuriosCompat.class ba52873fbeed85982947f94e2af45965232e852a6dbee837f1d85c30e7bc274b`
- `com/fishguy129/apokinetics/content/pylon/KineticPylonEffect$1.class 02b1ee3203b51ad4eb7587035e52f5140d3e0311bbd79f3f99dd388eae22cb88`

## Limites

A prova histórica de zero ações mágicas permanece válida no seu escopo semântico, mas não equivale a cobertura de mecânicas de máquinas, gemas, progressão ou estatísticas. A auditoria é de comportamento estático, não uma simulação de Minecraft. O catálogo não incorpora JAR nem implementações proprietárias.

## Configuração compartilhada: defaults do construtor estático

Valores do JAR, não configuração efetivamente instalada. A tabela deriva das chamadas define/defineInRange de `AKConfig.<clinit>()V` no job 145887135337. Cada PC aponta para o literal da chave.

| Chave | Default | Domínio | PC |
|---|---:|---|---:|
| `socketSystem.enabled` | true | boolean | 38 |
| `socketSystem.defaultSocketCount` | 4 | 0–4 | 57 |
| `socketSystem.globalSocketCap` | 4 | 1–4 | 78 |
| `socketSystem.dropSocketedGemsOnBreak` | true | boolean | 99 |
| `socketSystem.velocityAddsStress` | false | boolean | 268 |
| `antiDuplication.allowBonusOutputs` | true | boolean | 287 |
| `antiDuplication.yieldingStackableOutputsOnly` | true | boolean | 306 |
| `processing.fan.velocityScale` | 1 | 0–1000000.0 | 325 |
| `processing.fan.ignitionScale` | 1 | 0–1000000.0 | 348 |
| `processing.fan.minimumTicks` | 1 | 1–72000 | 371 |
| `processing.fluidMachines.flowingScale` | 1 | 0–1000000.0 | 394 |
| `processing.fluidMachines.ignitionScale` | 1 | 0–1000000.0 | 417 |
| `processing.fluidMachines.minimumTicks` | 5 | 1–72000 | 440 |
| `processing.crushingWheelPair.effectiveness` | 1 | 0–1000000.0 | 463 |
| `processing.generators.flowingScale` | 1 | 0–1000000.0 | 499 |
| `processing.generators.ignitionScale` | 1 | 0–1000000.0 | 535 |
| `processing.ignition.fuelEfficiencyScale` | 1 | 0–1000000.0 | 571 |
| `processing.momentum.generatorBonusPerLevel` | 0.08 | 0–1000000.0 | 594 |
| `processing.momentum.generatorMaximumBonus` | 1000000.0 | 0–1000000.0 | 619 |
| `performance.generatorBonusCacheTicks` | 20 | 0–72000 | 644 |
| `stacking.ignition.secondSocketWeight` | 0.8 | 0–1000000.0 | 668 |
| `stacking.ignition.thirdSocketWeight` | 0.6 | 0–1000000.0 | 693 |
| `stacking.ignition.fourthSocketWeight` | 0.4 | 0–1000000.0 | 718 |
| `stacking.ignition.extraSocketFalloff` | 0.5 | 0–1 | 743 |
| `frostwork.enabled` | true | boolean | 766 |
| `frostwork.processingTicks` | 100 | 5–72000 | 785 |
| `frostwork.ingredientSearchRadius` | 1.65 | 0–128.0 | 809 |
| `frostwork.maxCraftsPerCompletion` | 64 | 1–65536 | 834 |
| `frostwork.slowDurationTicks` | 25 | 0–72000 | 858 |
| `frostwork.slowAmplifier` | 0 | 0–255 | 882 |
| `frostwork.freezeTicksPerTick` | 3 | 0–72000 | 905 |
| `momentum.enabled` | true | boolean | 974 |
| `momentum.minimumBeltSpeed` | 32.0 | 0–1000000.0 | 993 |
| `momentum.processingTicks` | 80 | 5–72000 | 1018 |
| `momentum.ingredientSearchRadius` | 1.65 | 0–128.0 | 1042 |
| `momentum.maxCraftsPerTick` | 64 | 1–65536 | 1067 |

Em `gems.<id>` (PC 2234–2624), cada tipo começa enabled=true; strengthMultiplier=1 (0–1000000); minimumCombinedEffect=0, maximumCombinedEffect=1000000 (faixa 0–1000000), exceto Precision: máximo 0,90, limites configuráveis 0–1, diminishingExponent=1 (1e-6–1000000). Yielding usa nomes minimumCombinedBonusCopies / maximumCombinedBonusCopies. `values.<purity>` é definido por defaultGemValue e não pelo JSON. Lista default vazia para máquinas desabilitadas, overrides de quantidade/compatibilidade e eficácia (PC 118, 149, 180, 224).

A combinação não é universal: para efeito simples, soma saturante das contribuições de sockets elegíveis; para Precision, combinação probabilística com teto; Ignition tem pesos ordenados; níveis de receita usam maior contribuição; Momentum de gerador soma níveis. O resultado ainda passa por eficácia da máquina e clamp, conforme os caminhos específicos. Não presumir que um efeito de jogador, uma receita e um gerador usam a mesma fórmula.

## Compatibilidade de máquinas por default

Matriz de `MachineCompatibility.<clinit>()V` (38 chamadas diretas a add), extraída dos pares de literal ResourceLocation e membros MachineGem no bytecode. Não presume existência de todos os blocos no host nem garante que cada gema tenha consumidor específico em toda máquina compatível. Configuração pode substituir a aceitação por máquina.

| Bloco do Create | Gemas aceitas no default |
|---|---|
| `create:andesite_belt_funnel` | [conveyance](conveyance.md) |
| `create:andesite_funnel` | [conveyance](conveyance.md) |
| `create:belt` | [conveyance](conveyance.md), [momentum](momentum.md) |
| `create:blaze_burner` | [ignition](ignition.md) |
| `create:brass_belt_funnel` | [conveyance](conveyance.md) |
| `create:brass_funnel` | [conveyance](conveyance.md) |
| `create:chain_conveyor` | [conveyance](conveyance.md), [equilibrium](equilibrium.md) |
| `create:chute` | [conveyance](conveyance.md) |
| `create:crushing_wheel` | [velocity](velocity.md), [equilibrium](equilibrium.md), [precision](precision.md), [yielding](yielding.md), [rupture](rupture.md) |
| `create:deployer` | [velocity](velocity.md), [equilibrium](equilibrium.md), [precision](precision.md), [yielding](yielding.md) |
| `create:elevator_pulley` | [velocity](velocity.md), [equilibrium](equilibrium.md), [extension](extension.md) |
| `create:encased_fan` | [velocity](velocity.md), [equilibrium](equilibrium.md), [impact](impact.md), [extension](extension.md), [precision](precision.md), [ignition](ignition.md), [frostwork](frostwork.md), [yielding](yielding.md) |
| `create:gantry_shaft` | [velocity](velocity.md) |
| `create:hand_crank` | [momentum](momentum.md) |
| `create:hose_pulley` | [velocity](velocity.md), [equilibrium](equilibrium.md), [flowing](flowing.md) |
| `create:item_drain` | [flowing](flowing.md), [ignition](ignition.md) |
| `create:large_water_wheel` | [flowing](flowing.md), [momentum](momentum.md) |
| `create:mechanical_arm` | [velocity](velocity.md), [equilibrium](equilibrium.md), [conveyance](conveyance.md), [extension](extension.md) |
| `create:mechanical_bearing` | [equilibrium](equilibrium.md), [velocity](velocity.md) |
| `create:mechanical_crafter` | [velocity](velocity.md), [equilibrium](equilibrium.md) |
| `create:mechanical_drill` | [velocity](velocity.md), [equilibrium](equilibrium.md), [yielding](yielding.md), [rupture](rupture.md) |
| `create:mechanical_mixer` | [velocity](velocity.md), [equilibrium](equilibrium.md), [precision](precision.md), [yielding](yielding.md), [ignition](ignition.md) |
| `create:mechanical_piston` | [velocity](velocity.md), [impact](impact.md), [equilibrium](equilibrium.md), [extension](extension.md) |
| `create:mechanical_press` | [velocity](velocity.md), [precision](precision.md), [yielding](yielding.md), [equilibrium](equilibrium.md) |
| `create:mechanical_pump` | [velocity](velocity.md), [equilibrium](equilibrium.md), [flowing](flowing.md) |
| `create:mechanical_saw` | [velocity](velocity.md), [equilibrium](equilibrium.md), [precision](precision.md), [yielding](yielding.md), [rupture](rupture.md) |
| `create:millstone` | [velocity](velocity.md), [equilibrium](equilibrium.md), [yielding](yielding.md), [precision](precision.md) |
| `create:packager` | [conveyance](conveyance.md) |
| `create:repackager` | [conveyance](conveyance.md) |
| `create:rope_pulley` | [velocity](velocity.md), [equilibrium](equilibrium.md), [extension](extension.md) |
| `create:smart_chute` | [conveyance](conveyance.md) |
| `create:spout` | [precision](precision.md), [flowing](flowing.md), [ignition](ignition.md) |
| `create:steam_engine` | [ignition](ignition.md), [momentum](momentum.md) |
| `create:sticky_mechanical_piston` | [velocity](velocity.md), [impact](impact.md), [equilibrium](equilibrium.md), [extension](extension.md) |
| `create:turntable` | [velocity](velocity.md), [equilibrium](equilibrium.md) |
| `create:water_wheel` | [flowing](flowing.md), [momentum](momentum.md) |
| `create:weighted_ejector` | [velocity](velocity.md), [equilibrium](equilibrium.md), [conveyance](conveyance.md), [extension](extension.md) |
| `create:windmill_bearing` | [momentum](momentum.md) |

`addValveHandles()V` acrescenta `create:copper_valve_handle` e percorre 16 nomes de cor (white, orange, magenta, light_blue, yellow, lime, pink, gray, light_gray, cyan, purple, blue, brown, green, red, black), atribuindo MOMENTUM; a expansão exata do template de ID das variantes depende do bootstrap de concatenação. Não extrapolar a matriz para outros mods ou outras versões.

## Segunda passagem de bindings e consumidores — 05/12/2026

[Run 47588713599, job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709) concluiu SUCCESS, inclusive aquisição e verificação SHA-exata, registros, corpos e annotations de consumidores. [Workflow na revisão b348a581](https://github.com/Gustavaopere/Black-Arcana/blob/b348a581d1d8801c7c2e80b7d2a02ae55a69e113/.github/workflows/apokinetics-106-causal-evidence.yml). A evidência está nos blocos CLASS e BINDING dos logs; reprodução independente também usa javap -p -s -c e javap -p -v nas classes pertinentes. Sucesso da coleta não equivale a certificação sem análise causal.

### Registros e estado compartilhado

Em `registry.AKRegistries.<clinit>()V`, namespace apokinetics; item apokinetic_wrench @137–148, factory_locator @154–165, factory_scanner @171–182, apokinetic_shard @188–199; bloco/item apokinetic_table @205–233 e kinetic_pylon @239–267; block entities homônimos @273–301; menus machine_socket, apokinetic_table, kinetic_pylon @307–352. Data component rotation @358–369, recipe types e serializers frostwork/momentum @375–437, attachment machine_sockets @443–454, categoria de loot machine @460–471. O componente `apokinetics:rotation` usa Codec.LONG e ByteBufCodecs.VAR_LONG em lambda$static$14; attachment `apokinetics:machine_sockets` usa MachineSocketData.CODEC e STREAM_CODEC em lambda$static$19. Não confundir bloco/item/menu homônimos com objetos semânticos adicionais.

Primeira passagem, job 145887135337: `MachineGemEffects.activeGemStacks(BlockState,MachineSocketData):Iterable` @0–32 restringe a lista ao prefixo [0,max(0,min(activeSocketCount,stateDataSize))). `MachineSocketData.<clinit>` @0–47 compõe ItemStack.OPTIONAL_CODEC.listOf e OPTIONAL_LIST_STREAM_CODEC com mapeamento, preservando a representação de stacks. `MachineSocketContainer.setChanged()V` @0–22 não grava se estiver carregando dados ou sem BE. `saveToBlockEntity()V` @11–69 usa attachment do BE, resize(4), normaliza e grava cada stack; @0–10,69–112 captura bônus Ignition antes/depois e informa BlazeBurnerFuelExtension; @112–171 invalida cache de gerador dos membros compartilhados, marca changed, sincroniza e atualiza efeitos Create. O slot ativo é limitado por política de máquina; 4 é capacidade física da estrutura, não garantia de quatro slots ativos. O bônus pertence à máquina, não ao jogador que inseriu a gema. A rota de transferência/break e os limites restantes de lifecycle serão tratados no contrato de sockets, sem presumir QA física.

### Escopo ainda em triagem

Os registros confirmam identidades distintas de wrench, locator e scanner; suas funções de interação, rastreamento e diagnóstico precisam de decisão causal fundamentada de inclusão/exclusão no universo técnico. Shard é candidato a componente econômico, não nova habilidade por registro isolado. A tabela está documentada como produtora de Rotation. Manter 14 fichas observadas enquanto o inventário relevante adicional não for fechado; nenhum aumento artificial de certificados.

### Settlement de Conveyance e Equilibrium — fechamento estático

Job 145887135337, classes em `com.fishguy129.apokinetics.content.socket`: `MachineSocketTarget.resolve(BlockEntity):BlockEntity` @0–55 resolve controller da belt se level/controller presentes e controller não removido; crushing wheel usa resolveCrushingWheel; outros retornam o BE recebido. `MachineGemEffects.bonus(BlockEntity,MachineGem):double` @0–40 resolve target, rejeita incompatibilidade, lê MACHINE_SOCKETS e delega a overload BlockState/MachineSocketData/MachineGem. Essa overload @0–46 rejeita argumentos nulos, gema disabled, recipe-level e incompatibilidade. `MachineCompatibility.accepts(BlockState,MachineGem):boolean` @0–97 rejeita sistema/gema desabilitados e IDs em disabledMachines e exige membership na compatibilidade configurada. A tabela anterior discrimina defaults, não overrides instalados.

`MachineSocketContainer.socketCount(BlockState):int` @0–34 usa ID de bloco, retorna 0 se máquina disabled; `AKConfig.socketCount(ResourceLocation):int` @0–132 inicia no default, percorre overrides id=inteiro (último correspondente vence, parse inválido restaura default), aplica max(0,min(count,globalCap)). `activeSocketCount(BlockState):int` @0–12 limita adicionalmente a 4. O prefixo de slots ativos é o único contribuinte.

`MachineGemEffects.combineGemValues(Iterable,MachineGem):double` @8–108 seleciona somente o tipo solicitado via getMachineGem e getPurity, multiplica AKConfig.gemValue pelo multiplierWithoutQuanta se Rotation elegível, senão 1. Sem contribuições retorna 0. Para Conveyance/Equilibrium @143–151,214–264 ordena valores decrescentes, soma saturante e clampa. `AKConfig.gemValue(MachineGem,Purity):double` @0–79 seleciona valor por pureza ou defaultGemValue, aplica strengthMultiplier com saturatingPositiveMultiply; defaultGemValue @13–22 usa defaultStrength × escala da pureza (0,5/0,7/0,85/1/1,2/1,5). `applyMachineEffectiveness(BlockState,MachineGem,double):double` @0–20 retorna 0 se contribuição não positiva; senão safeMultiply pelo multiplicador de bloco (default 1, `MachineEffectiveness.forState` @0–41) e clampa novamente. `AKConfig.clampCombinedEffect(MachineGem,double):double` @0–48 retorna 0 se NaN, efeito≤0 ou máximo≤0; senão max(min(minConfig,maxConfig),min(maxConfig,efeito)). Ambos têm min=0/max=1000000 e strengthMultiplier=1 por default. `MachineGemRuntime.scaleSigned(float,double):float` @0–53 retorna 0 para fator NaN/não positivo; fator infinito preserva sinal com saturação ±Float.MAX_VALUE, zero permanece zero; fator finito multiplica e usa saturatingFloat. Sem extrapolar valores efetivos do servidor.

A cadeia passiva de leitura de sockets → cálculo → consumidores nativos é demonstrada para as duas gemas. Não é necessário homologar futura intervenção ou repetir QA física para registrar o contrato estático. Limite: sem confirmação de configuração de mundo, aplicação real de mixins, custos de obtenção por economia do modpack ou universo total. Estado e autoridade permanecem no BE/host.

## Terceira passagem — Extension e Flowing

A leitura dos corpos e bindings existentes nos jobs 145887135337/145889777709 foi reaproveitada, sem novo download do JAR. [Extension](extension.md) registra a deduplicação por identidade das BEs no contexto de pistão/chassis, composição de alcance e overloads de ItemStack. [Flowing](flowing.md) registra fórmula saturante do bônus de geradores, resolução da fonte do steam engine, validade e invalidação do cache e cinco consumidores observados. Permanecem parciais os eixos de validação do host explicitados nas fichas; nenhum certificado novo ou mudança do universo nesta passagem.

### Fechamento estático de Ignition e Impact

Jobs 145887135337 e 145889777709: [Ignition](ignition.md) fecha caminhos de entrada, extensão, rescale e persistência de combustível, além de fan/fluido/gerador; [Impact](impact.md) fecha produtor do contexto, limite de blocos, alcance e controlador da colisão. Ambos reutilizam settlement de slots, configuração e eficácia já demonstrados. [Frostwork](frostwork.md) registra o match guloso por identidade, consumo e separação de rotas, sem promoção enquanto faltar evidência de receitas/tag e settlement do host. A certificação é estática, não homologação mutadora.

### Terceira passagem — Pylon e Momentum

Reutilização dos jobs SHA-exatos: [Kinetic Pylon](kinetic-pylon.md) registra orçamento, scan de fontes, clamps, vínculos/caches de rede, consumidores e remoção/reload. [Momentum](momentum.md) registra gating, vetor de ejeção, seleção/consumo multi, ausência de restituição explícita do saldo primário e proteção isMergable. [Rotation](rotation.md) registra contextos Quanta e pontos de aplicação. Nenhuma certificação adicional nesta passagem; 4/14 observadas.

## Quarta passagem de recursos e host — 06/12/2026

[job 146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326) terminou SUCCESS (run 47686267830; workflow na revisão 78be6eef4a03331132221fd7ca50ee8cf5379b32). Logs RESOURCE, CLASS, ANNOTATIONS e HOST; ambos checks do JAR Apokinetics retornaram OK. O host Create 6.0.10 CF 328085/7963363 teve SHA-1 0e97e49837bed766e6f28a4c95b04885d6acc353 conferido e SHA-256 ef87fe5709f1ba1f5b8bb20a2925b5afb4669e178fd6d8bf10c167759eefe37a calculado. Dossiê físico: [Create: Apokinetics 1.0.6](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/main/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Automation%20%2B%20Create%20%2B%20Magic%20%2B%20Technology/%E2%9C%85-create-apokinetics%20v1.0.6.md), modlist #029, mesmo SHA-1. Reproduzir com o workflow citado, Java 21, javap -p -s -c e -p -v. A coleta não substitui prova semântica por objeto.

### Receitas nativas de processamento (parâmetros declarativos)

Os valores abaixo são dos recursos do JAR, não configuração efetiva. RecipeManager pode conter datapacks adicionais. As receitas são consumidores dos modos Frostwork/Momentum, não novas magias. Tempo em ticks, RPM nominal, nível mínimo inteiro. Momentum aplica seu limiar global mesmo nos JSONs sem required_rpm.

| Recurso relativo a data/apokinetics/recipe/ | Tipo | Insumos (IDs) | Tempo | RPM declarado | Nível | Saídas | SHA-256 do recurso |
|---|---|---|---:|---:|---:|---|---|
| `apokinetic_shard.json` | momentum | apotheosis:gem_dust, create:powdered_obsidian, minecraft:amethyst_shard | 80 | 64 | 1 | apokinetics:apokinetic_shard ×2 | `1082a7737141b1e8cd28c0fa18cec551d5cc53c5f1dd1caf6b14c47d9c5d4dd9` |
| `frostwork/packed_ice_from_ice.json` | frostwork | minecraft:ice | 100 | N/A | 3 | minecraft:packed_ice ×1 | `039a97ebc2e669d97bc3a70a684606f1b60610d0a3cb9f9a6a0a144b82fee5f2` |
| `frostwork/slime_ball_to_snowball.json` | frostwork | minecraft:slime_ball | 80 | N/A | 2 | minecraft:snowball ×1 | `1f55d2fe9fe198f36f048e353acf58ef28149f4f7a61d7d1f955799dbe179bb6` |
| `frostwork/snowball_to_snow.json` | frostwork | minecraft:snowball | 80 | N/A | 1 | minecraft:snow ×1 | `8bec8008b816f04ef7b34a0c81c4dad9309f14683b2d821949deb1087c9b0cda` |
| `frostwork/water_bucket_to_powder_snow_bucket.json` | frostwork | minecraft:water_bucket | 120 | N/A | 4 | minecraft:powder_snow_bucket ×1 | `f3f562c7699cf9565673b5b9397fbef7ebd612e1722de4214906b27820675fbc` |
| `gem_conveyance.json` | momentum | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:hopper, minecraft:minecart, minecraft:dried_kelp_block, create:andesite_alloy | 120 | 80 | 2 | apotheosis:gem ×1 (apokinetics:conveyance, cracked) | `9ba81fc00bf832ad1f3ac68ee0abd17d5a130bda7dd97c9f6dd643a3a654899d` |
| `gem_equilibrium.json` | frostwork | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:lodestone, minecraft:quartz_block, minecraft:amethyst_shard, minecraft:echo_shard | 220 | N/A | 5 | apotheosis:gem ×1 (apokinetics:equilibrium, cracked) | `48826a6e4d944a4a8435445cb239dad2b7d89e20502be4d68fd6dce04753a7f6` |
| `gem_extension.json` | momentum | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:sticky_piston, minecraft:chain, minecraft:ender_pearl, create:precision_mechanism | 140 | 96 | 3 | apotheosis:gem ×1 (apokinetics:extension, cracked) | `d45206f0a65ae114ec592626352eec30fbdc478e06a00a4b79d0722f856f0aa3` |
| `gem_flowing.json` | frostwork | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:heart_of_the_sea, minecraft:prismarine_crystals, minecraft:kelp, minecraft:water_bucket | 200 | N/A | 4 | apotheosis:gem ×1 (apokinetics:flowing, cracked) | `7a2c6d46fa62a7e9542a20f8bc8df93520713418ce7386a9241beb92285c0c87` |
| `gem_frostwork.json` | momentum | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:blue_ice, minecraft:packed_ice, minecraft:snow_block, minecraft:powder_snow_bucket | 140 | 80 | 2 | apotheosis:gem ×1 (apokinetics:frostwork, cracked) | `04c5cfb853ed48abc81e64f7ba7fb4a5f3a88fd329870f425e7bf09b27bba126` |
| `gem_ignition.json` | frostwork | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:blaze_rod, minecraft:magma_block, minecraft:fire_charge, minecraft:coal_block | 180 | N/A | 3 | apotheosis:gem ×1 (apokinetics:ignition, cracked) | `0e486c20c69a6e2414421b02d82c249d51b182f16bf4212c5253ab5f9f3c71df` |
| `gem_impact.json` | momentum | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:iron_block, minecraft:piston, minecraft:anvil, create:precision_mechanism | 140 | 96 | 3 | apotheosis:gem ×1 (apokinetics:impact, cracked) | `d13803b37e6cab9cabcb795efa752c561a29f8a7421729a7bdbddbc8eb244401` |
| `gem_precision.json` | frostwork | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:calibrated_sculk_sensor, minecraft:comparator, minecraft:copper_block, minecraft:amethyst_shard | 200 | N/A | 4 | apotheosis:gem ×1 (apokinetics:precision, cracked) | `f1eaa23eadadcefd3d81d05add914a9932d3a595e9e74bc83c46383afac854ad` |
| `gem_rupture.json` | momentum | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:obsidian, minecraft:tnt, minecraft:netherite_scrap, minecraft:diamond_pickaxe | 180 | 160 | 5 | apotheosis:gem ×1 (apokinetics:rupture, cracked) | `83bf0464fdc2462d8bad01d3dfba345d8e47d9142fa454d1532c73de73735b34` |
| `gem_velocity.json` | momentum | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:redstone_block, minecraft:echo_shard, create:precision_mechanism, create:electron_tube | 160 | 128 | 4 | apotheosis:gem ×1 (apokinetics:velocity, cracked) | `73f35b48861fe2986eafcca6e41dc02220675a802411f8fd80a974b9597578fb` |
| `gem_yielding.json` | frostwork | apokinetics:apokinetic_shard, apotheosis:gem_dust, minecraft:emerald_block, minecraft:lapis_block, minecraft:diamond, minecraft:golden_carrot | 200 | N/A | 4 | apotheosis:gem ×1 (apokinetics:yielding, cracked) | `a514068b4db09ad0a79d35307fc35246073c4ac5e581be2df332e7addfb93e22` |
| `momentum/cobblestone_to_gravel.json` | momentum | minecraft:cobblestone | 80 | N/A | 2 | minecraft:gravel ×1 | `62e61f295376e1f2cd0da8ae0b293fef9bb2fc36549246607d4d7aa80920ab74` |
| `momentum/gravel_to_sand.json` | momentum | minecraft:gravel | 80 | N/A | 3 | minecraft:sand ×1 | `1230876062538aa7baf884c57e156056e15d1bd13822465ae51bb84f370585f8` |
| `momentum/polished_andesite.json` | momentum | minecraft:andesite | 80 | N/A | 2 | minecraft:polished_andesite ×1 | `e867c0b595c8251a8e5a02b05802515e4226a7e6a4ec5c6bd935fbf6583a456c` |
| `momentum/sandstone_to_sand.json` | momentum | minecraft:sandstone | 80 | N/A | 4 | minecraft:sand ×4 | `93bf8bc6612ee5238a2cf833acfa92d96afd3ead71983704811bdf8004204a7b` |

A tag data/apokinetics/tags/block/cold_sources.json (SHA-256 958d151a6b1dd50175a9449c5cb07f4d1860611c510337c30398b28746b45769) tem replace=false e cinco entradas: minecraft:ice, minecraft:packed_ice, minecraft:blue_ice, minecraft:snow_block e minecraft:powder_snow. O resultado pode ser estendido por datapack; a lista configurável é uma via alternativa.

### Triagem de ferramentas

O job contém corpos de ApokineticWrenchItem, FactoryLocatorItem/ServerTracker/Targets e FactoryScannerItem/Server. Wrench abre MachineSocketMenuProvider no servidor e resolve MachineSocketTarget; tratar como produtor/entrada do subsistema de sockets (não novo cast), cujo settlement ainda precisa de fechamento. Locator não é puramente visual: Tracker tem rotas markLocatedStack, markEntityStack, markBeltStack, markBasinInventorySlot, markInventoryStack e clearTrace, com chamadas de atualização de ItemEntity, ChuteBlockEntity, Container e Inventory. A identidade/componentes da stack e sua rastreabilidade são materialmente relevantes para interoperabilidade; não excluir o sistema apenas por ser ferramenta de logística. Scanner.scanAndSend coleta e agrupa redes, produz FactoryScannerSnapshot e envia ClientboundFactoryScannerPacket ao jogador solicitante; avaliação da relevância final deve verificar ausência de mutação material fora das leituras observadas. Shard é insumo de receitas; não novo cast. Manter recorte de 14 fichas até individualizar ou justificar exclusões; universo aberto.

### Fechamento de registro e liquidação de Frostwork, Momentum e Rupture

A inscrição do evento não depende de presumir EventBusSubscriber: o construtor Apokinetics no job 145889777709 @73–78 registra MachineGemGameplayEvents.class no NeoForge.EVENT_BUS; @83–88 registra MachineSocketEvents.class; @43–48 registra FactoryLocatorEvents.class. A annotation SubscribeEvent foi localizada no job 146198363326. Os corpos FanProcessing do host demonstram persistência de Type/Time, multiplicação por grupos de 16 e conversão de outputs; BeltInventory.tick remove a entrada depois de eject. A classe AKProcessingRecipe demonstra defaults 100 ticks, 0 RPM, nível 1 e clamps do construtor. Ver [Frostwork](frostwork.md), [Momentum](momentum.md) e [Rupture](rupture.md). Os riscos de spawn não aceito e saldo primário não restituído em Momentum são limites observáveis do comportamento, não garantias de conservação. Nenhuma promoção de hook mutador ou QA física.

## Fechamento Extension e seleção residual

145887135337 (MachineSocketItemData), 145889777709 (ArmItemMixin/EjectorItemMixin), 146198363326 (ArmItem/EjectorItem, ArmBlockEntity e limites host). [Extension](extension.md) certificado sem afirmar alcance UI/pacote/jogador. Coleta residual: Create 6.0.10 SHA-1 0e97e49837bed766e6f28a4c95b04885d6acc353 e Apotheosis 8.8.0, modlist #030 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303, [CF 313970/8826922](https://www.curseforge.com/minecraft/mc-mods/apotheosis/files/8826922). Não inferir resultado de job antes de executar.

## Revisão do universo de objetos (14 → 17)

A distinção causal das ferramentas está comprovada nos jobs 145887135337, 145889777709 e 146198363326: [Machine Sockets](machine-sockets.md) tem attachment, capacidade, transferência/drop e owner próprios; Wrench é entrada do sistema. [Factory Locator](factory-locator.md) gera trace UUID e altera CUSTOM_DATA da stack, rastreando transições em logística. [Factory Scanner](factory-scanner.md) gera snapshot espacial com cooldown de item e leitura de estatísticas cinéticas (inclusive Pylon), não um modificador de rede. Os três são objetos técnicos independentes, não casts; shard/recipes/menus/callbacks permanecem componentes auxiliares. 17 fichas observadas, 10 certificadas. Ainda faltam contratos residuais de cada ficha parcial e prova de fechamento integral. O job residual 47712138464/146280055411 permanece queued na consulta; nenhuma execução presumida.

## Segunda passagem de ferramentas e dependência residual

146198363326 demonstra lifecycle de Locator (pause no-op, restore em memória, clearServerState sem varredura de marcas), seleção/settlement de componentes, e fórmulas/agrupamento Scanner. Ver fichas individuais. O job de host residual 146280055411 do run 47712138464 segue queued; o workflow publicado nessa revisão permanece imutável e referenciável. Para as novas lacunas concretas (handlers de payload Locator/Scanner e annotations de MachineSocketEvents), reusar o mesmo workflow em nova revisão com seleção exclusiva dessas classes do JAR publisher; não repetir host/receitas/bonificações já coletados. Os downloads diretos Modrinth/CurseMaven não se mostraram acessíveis neste ambiente (tentativas de abrir/baixar falharam); evidência remota via Actions segue o caminho reproduzível. Nenhum resultado futuro presumido.

## Resultados dos probes residuais — 06/12/2026

- [job 146284445947](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47713510744/job/146284445947): SUCCESS, hashes publisher conferidos. Handlers de rede e priority HIGHEST do RightClickBlock demonstrados; refresh Scanner vazio com validação de item/cooldown no servidor; tracking Locator encaminha argumentos sem guard adicional no handler. Ver fichas Scanner, Locator e Sockets.
- [job 146280055411](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47712138464/job/146280055411): SUCCESS, publisher e hosts conferidos; Create 6.0.10 SHA-256 ef87fe5709f1ba1f5b8bb20a2925b5afb4669e178fd6d8bf10c167759eefe37a; Apotheosis 8.8.0 SHA-256 11848e1129595d1e9ac302679128364d2fedf2085d9539797c808a9929abf972. GemCaseSlot.onTake -> GemCaseMenu.extractGem -> GemCaseTile.extractGem verificados. Ver Rotation, com limites de settlement. Reprodução: workflow .github/workflows/apokinetics-106-causal-evidence.yml nas revisões dos runs, javap -p -s -c/-v. Nenhuma execução física inferida.
- Scanner e Rotation promovidos somente no contrato estático individual; 12/17 no recorte observado; universo ainda aberto.

## Fechamento Precision/Yielding — 06/12/2026

Job 146280055411 SUCCESS, Create 6.0.10 SHA-256 ef87fe5709f1ba1f5b8bb20a2925b5afb4669e178fd6d8bf10c167759eefe37a. Reconciliados BasinRecipe.apply, ProcessingRecipe.rollResults, RecipeApplier.applyRecipeOn, BeltDeployerCallbacks.activate, CrushingWheelControllerBlockEntity.applyRecipe. Defaults e gates de AKConfig confirmados em 145887135337; wrappers e annotations em 145889777709. Fichas Precision e Yielding certificadas individualmente; 14/17 observadas. Flowing: PumpBlockEntity identificado, pressão final e velocidade de movimento herdada ainda exigem corpo. Sem QA física ou promoção de hook. Mesmo PR #1360.

## Fechamento Locator e prova residual host — 06/12/2026

Factory Locator: 146198363326 (targets, seleção, fresh drops, fallback, limpeza) + 146284445947 (network) fecham o contrato estático. 15/17 fichas observadas, não é fechamento integral. Flowing: fonte oficial Create commit ac0c444d9828da3453ae8cc65338e8de063286fb confirma consumidores residuais; prova binária limitada e patch oficial NeoForge 21.1.250 para Sockets solicitados no workflow existente, sem novo PR.

## Fechamento de Flowing, Machine Sockets e universo técnico — 06/12/2026

Run [47733344152](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47733344152) SUCCESS: [146347561736](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47733344152/job/146347561736) corpos de PumpBlockEntity, PumpFluidTransferBehaviour, HosePulleyBlockEntity, HosePulleyFluidHandler e conversão cinética no Create 6.0.10 SHA-exato; [146347561442](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47733344152/job/146347561442) CommonHooks e patches oficiais NeoForge 21.1.250 com SHA de artefatos e arquivos. Fichas Flowing e Machine Sockets registram fórmulas, ordem, condições e limites; fonte Create tag 6.0.10 corroborada pelo binário. Reutilizam-se os cinco jobs SHA-exatos anteriores.

### Inventário fechado da versão instalada

Modlist #029 no repositório irmão, revisão d487474675ac20a6fd11491c9e26fc1a031302e0; dossiê PROJECT-INSTRUCTIONS/modlist/Addons + Automation + Create + Magic + Technology/✅-create-apokinetics v1.0.6.md. Publisher CurseForge 1606442/8790422; Minecraft 1.21.1, NeoForge 21.1.250, Java 21; JAR apokinetics-1.0.6.jar 1323324 bytes, SHA-1 8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68, SHA-256 ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb. Match de versão/hash registrado, não leitura local da instalação. Dependências examinadas Create 6.0.10 e Apotheosis 8.8.0 e patches NeoForge exatos.

Censo de recursos e enum: doze JSONs regulares em data/apokinetics/gems e doze membros MachineGem, correspondência bijetiva verificada: Conveyance, Equilibrium, Extension, Flowing, Frostwork, Ignition, Impact, Momentum, Precision, Rupture, Velocity, Yielding. AKRegistries.<clinit> job 145889777709: wrench @137–148 -> Machine Sockets; Locator @154–165 e Scanner @171–182 -> fichas próprias; shard @188–199 insumo (receita em Momentum), não efeito independente; blocos/itens Table @205–233 -> Rotation, Pylon @239–267 -> Kinetic Pylon; BEs @273–301 e menus @307–352 produtores/estado mapeados; componente rotation @358–369; tipos/serializers Frostwork/Momentum @375–437 nas respectivas fichas; attachment @443–454 em Machine Sockets; categoria loot machine @460–471 aquisição das gemas. Censo binário e bindings das classes de suporte documentados nas seções anteriores. Wrench, Table, shard, receitas, menus, mixins, pacotes e overlays são produtores/consumidores ou suporte, não mecanismos independentes adicionais. Sem spell/glyph/ritual ID novo. Revisão 14→17 acrescentou Locator, Scanner e Sockets por comportamento próprio.

**17/17 contratos técnicos estáticos individuais completos: 12 gemas + 5 sistemas/ferramentas (Pylon, Rotation, Sockets, Locator, Scanner).** Universo relevante fechado para o binário identificado, condicionado a defaults/overrides documentados, sem inferir datapacks ou config implantada não observados. Ledger providers declara universe_closed=true no escopo STATIC_TECHNICAL_CATALOG_ONLY; status individual COMPLETE_PERK_READY significa ficha L2 estática, não homologação runtime. 0/17 hooks mutadores verificados; 0/17 QA física executada; NO_MUTATION. PR canônico #1360, sem novo PR. Integração à main depende dos gates obrigatórios.
