# Laviathan

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:laviathan`, AMEntityRegistry.<clinit> @1256–1267 #267, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityLaviathan SHA-256 e1690e3d73ec112cad1abf608cdea3e83541a5c3cbd86545a5540a7aecdfbd7a. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`mobInteract` df748833716ce74b0fb2071c5ee742b10394ae95598c7f7b8ae23ca5c00e0442 @150–244 super/item sem sucesso,!food,hasBodyGear,!baby; !shift servidor startRiding retorno ignorado, shift ejectPassengers, SUCCESS. getClosestOpenSeat cf66b28da0b92ad1b673d8729fedc7c5824f212308650f5b82dcd0045dc84571, getRiderPosition 9aef2b6c008c8e497cf83a139ed8512e22fd7db8a2d3c3feb02939d4a70eca81, breakBlock 670f9df7bafb9dd8823e68fe6d98f90f5d2013240370eb5a28710af74107a4c5 retidos; não inferir destruição sem guards.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Controle, equipamento, obsidiana, ambiente, persistência. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Conversão, montaria, ambiente e quebra de blocos

`tick()V` Code `326ac658eb6ee6791f5df74f16a94e855204892277a4dee11bb2654c33d6826e` @98–222: transição hasObsidianArmor escreve ARMOR BASE30 quando isObsidian, BASE10 ao sair; servidor, !obsidian e isInWaterOrBubble, incrementa conversionTime enquanto <300; ao alcançar ramo >=300 seta obsidian=true. Não existe reset desse contador ao sair da água nesse trecho, não presumir 300 ticks consecutivos. shouldSwim no servidor zera fallDistance. `mobInteract` @0–152: tag LAVIATHAN_FOODSTUFFS e HP<max → shrink1 salvo criativo, heal10, SUCCESS; STRADDLE_HELMET ou STRADDLE_SADDLE respectivamente sem gear correspondente e adulto → shrink1 salvo criativo, seta flag e SUCCESS. Esses são custos distintos de montar. `tickRidden(Player,Vec3)V` Code `776bd909cb2f8aca60c4263790eb5f13b757dca8c01ebdff3c7aca3f78396f3d`: super, yaw do rider, pitch*.5, headYaw do rider, maxUpStep1.3 e limpa target. `getClosestOpenSeat(Vec3)I` percorre seatParts, seleciona menor distância ao ponto entre slots cujo riderPositionMap[i]==null; empate mantém anterior; -1 se nenhum. getRiderPosition busca UUID em riderPositionMap, retorna último índice correspondente ou -1. Não contar seats/gear como casts.

`breakBlock()V` @0–301: counter>0 decrementa e retorna. Senão servidor, isVehicle, counter0 e AMPlatform.mobGriefing permitem varredura: x/z de round(min) até round(max) inclusivos, y de round(minY)-1 até min(round(maxY)+1,127). Estado não ar, shape não vazia, tag LAVIATHAN_BREAKABLES, fluido vazio e bloco !=AIR. Para cada candidato multiplica delta X/Z por .6000000238418579, preserva Y, seta flag, solicita destroyBlock(pos,true) com retorno descartado. Flag reflete candidato, não destruição confirmada; se flag true grava counter10. Sem garantia de proteção regional. @1491–1729 do tick: isChilling → consulta CrimsonMosquito com HEALTHY_MOSQUITOES em AABB.inflate(30), seta LuringLaviathan para ID próprio; se encontrou ao menos um, chillTime=max(20,chillTime). Segunda consulta em AABB da cabeça inflate1; biteProgress==5 pede mobAttack1000 ao mosquito, ignora retorno, seta shrink=true e chillTime0. Predicado HEALTHY_MOSQUITOES ainda não retido, não presumir sua definição. Controlador efetivo, movimento, NBT, autorizações de assento e roteamento de partes permanecem lacunas N2.

**Evidência adicional:** CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`, artifact 16215315329, ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`, interoperability-followup.json SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`, grupo additional_gameplay_candidates. Ambos recalculados nesta retomada; fingerprint interno confere com publisher 2.1.13. Reprodução: `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output`. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

### Parâmetros de tags publicados — 09/12/2026

Recursos exatos 2.1.13, replace=false: `data/alexsmobs/tags/block/laviathan_breakables.json` SHA-256 `b59680a4c41fd222f2261a8947ba3ffd8c662d69ce7967433c7475e6aa60ad73` contém exclusivamente `minecraft:lily_pad`; `data/alexsmobs/tags/item/laviathan_foodstuffs.json` SHA-256 `f054174dce86e9e81d1c6470f6caddc15467418143353cd5bbc7550ea28ee863` contém `minecraft:magma_cream`. `laviathan_breedables.json` (mesmo diretório de item) SHA-256 `02a3d0dc7da5fea1c153e0427e4b2e8cc705b693f7ee754c73881c0eba290921` contém `alexsmobs:mosquito_larva`; consumidor de breeding não demonstrado aqui. Não substituir tags publicadas por lista fixa de permissões de mundo: datapacks podem estender/substituir os membros.

**Evidência:** [CI 48170481198](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48170481198) SUCCESS no HEAD `374bb6e5f8e7f3c36fa1f9b3e6e578665862600c`; artifact 16221264919, ZIP SHA-256 `80a52ad813c975a6d0fd875614af2071e56869c60ecbb5acfb6be167d0da093b`, JSON SHA-256 `8d3a07ed5d394974100d85cc3dcce8f7aae1d38f92a6faa79ac7ce008a187692`, digest Actions conferido; grupos additional_gameplay_candidates e resources. PARTIAL, NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.
