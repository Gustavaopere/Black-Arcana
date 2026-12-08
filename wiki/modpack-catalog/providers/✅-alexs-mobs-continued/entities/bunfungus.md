# Bunfungus

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:bunfungus`, AMEntityRegistry.<clinit> @1528–1539 #283, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityBunfungus SHA-256 a594204b5e98a41f686f681da151f851a68e9b300264a14531a15b9efdcd400f. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`tick` Code f9ff3beebbf78d9475a0df64a194cc745921eddd16a462856de733a11bb7058b @431–518 launch e pedido de dano ATTACK_DAMAGE.getBaseValue; @524–681 slam d<2.5, AABB inflate2, gates, knockback e dano base solicitado. @709–724 heal1 a cada tickCount%40; @1070–1097 servidor decrementa transformsIn positivo. Getter 46f5dea931a877f5ea506d79e513602e60acdb1748061f8c1a655bf9791afe1f min(50,valor). mobInteract d1ea2a570e698ad8fdfb98e9d086d759710058d8c9f9f3f475e39d5d02b334a4: super/item sem sucesso, mão da criatura vazia, isCarrot, copia count1 e shrink1 salvo criativo; retorna super.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Gates completos, transformação, targeting e persistência. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.
