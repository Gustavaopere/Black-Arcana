# Hummingbird

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:hummingbird` @134–145 / bootstrap201; EntityHummingbird SHA-256 `c3b42d1be055479c95634d93303294e5f93cebb98a950bb63610bf5827cfac94`.

## Contrato causal observado e lacunas

HummingbirdAIPollinate SHA `0cf9bbad81976d1f3adadd41a423800a072b8994be8b8960560e895625a9f849`; canUse Code `1592051d8ae728fb9469b90e069133cd65a39b4f970684e17e4c05fe9ba1a4df`: adulto, pollinateCooldown==0 e super MoveToBlockGoal.canUse. tick Code `3e427bd92a08c8fd3e69d39df69eb88c093505c464c9a087a7f78eb9b345a53e` contém pollinate e stop após contador >=20 no ramo de aproximação. pollinate Code `182dede4e5ab3de3da70dc6563befb8cc5945742b9201fa612586a94fe44339a`: levelEvent(2005,pos,0), cropsPollinated++, pollinateCooldown=200; se contador>3 chama isGrowable(pos,(ServerLevel)level); true cria ItemStack BONE_MEAL e BoneMealItem.growCrop(stack,level,pos), bool ignorado; em ambos os ramos de >3 zera contador. Sem débito visível de inventário de player ou mob. EntityHummingbird.tick Code `cb05defb9bc19fcedc149bcf1d20f27c6671ae2583fa42cd7c4962c8222757d5` decrementa cooldown positivo. Faltam targeting/growable, duração/estado de aproximação, feeders e persistência, limites da mutação host. Raiz de alteração de cultivo, não cast estrito.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Provider/host mantém autoridade. Não duplicar dano, efeitos, recursos, movimentação ou eventos; nenhum hook mutador homologado.
