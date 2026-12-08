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
