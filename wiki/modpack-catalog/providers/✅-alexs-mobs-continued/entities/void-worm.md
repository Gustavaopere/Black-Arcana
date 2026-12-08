# Void Worm

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:void_worm`, AMEntityRegistry.<clinit> @1086–1097 #257, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityVoidWorm SHA-256 7092a8cb80feaffae1dad8c5d327c45ee28632552bfc9b4fdfbd4e2ed349bbd3. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`createPortal(Vec3,Vec3,Direction)` 6f261b22acc83981d36ed6c87373cbe25fa54596ae7e91bfe17b75610f9cd779 servidor portalTarget null, ray COLLIDER/NONE, hit pos ou self + normal BlockHitResult, factory VOID_PORTAL, facing do vetor relativo, lifespan10000, addFreshEntity ignorado, grava portalTarget, setDestination AMBlockPos.fromCoords, cooldown300. wormAttack d903173aa527f6ccd17e7a6e55e29d4a74eff110a07bb63ac4d09c3c51a0f791 multiplica config voidWormDamageModifier, EnderDragon reallyHurt metade senão hurt, retorna bool.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Produtores, partes, settlement portal/projétil, persistência e config. Distinto da invocação e Carver. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.
