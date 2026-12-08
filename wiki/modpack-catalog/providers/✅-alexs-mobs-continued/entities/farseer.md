# Farseer

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:farseer`, AMEntityRegistry.<clinit> @1783–1794 #298, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityFarseer SHA-256 f0bd8aa0eb04a534de97d43b627ac69a9acf5b9f5b3b97b4e53b0082792d5c11. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`calculateLaserHit` ea0fb4691413de02355c073aa289a29df95be5535a7df1fb348e05348bd92fe4 ray dos olhos COLLIDER/NONE retorna hit location; isTargetBlocked 314392ffdb652231e55c12dbbe7aacb584ec8ae6a02b0a15dec4912172135d26 !=MISS; canUseLaser 68fcd92ae3b96d7877d203e687fe41c5ed33be94cb8b6530a30281b2ed217313 !BLINDNESS. tick 628cb2c615e7e5760568c2893ac6fdda2bc9f748fead382432c1bf65a72d8791 @935–979 hasLaser e target presente calcula hit rumo ao olho do alvo e sincroniza LASER_DISTANCE; @887–928 ataque separado d<=4 pede 5+nextInt5.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Produtor/settlement laser, targeting, parâmetros e persistência. Distinto da ficha damage-types/farseer. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.
