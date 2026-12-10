# Gorilla

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:gorilla` @185–196 / bootstrap204; EntityGorilla SHA-256 `12199c4622673441c8c494b00f1ec9ecfe48834d37a31a7781ede931d811bb20`.

## Contrato causal observado e lacunas

GorillaAIForageLeaves SHA `4145bcaf90e3730710f79f642eb5d377aed20818964884f6f74b789347bee34d`; canUse Code `310e1c06268d1b48bbdaac9df4a40d1445257604fd5195024975560603545449`: adulto, mão principal vazia e MoveToBlockGoal.canUse. breakLeaves Code `2cda8b465f7aeb69c839d21c92b658fc12957b45ac4c15180a2bc7e087b1c704`: gate AMPlatform.mobGriefing e GORILLA_BREAKABLES, destroyBlock(pos,false) bool descartado, ItemStack(block.asItem) em ItemEntity pos+nextFloat independente por eixo, pickup delay e addFreshEntity bool descartado. DROPS_BANANAS e nextInt(30)==0 adicionam banana de forma análoga. Não inferir quebra bem-sucedida ou duplicar drop; goal para após branch elegível. EntityGorilla.tick Code `ee2243acb698b1a4222ec4a40369e236aa67105557b12101b0a65617ba04e767` também contém heal, tame/owner, golpe adiado com knockback e sobrescritas de atributos, material para a raiz. Faltam parâmetros completos de golpe, condições de foraging, atributos, tags, autoridade e persistência.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Provider/host mantém autoridade. Não duplicar dano, efeitos, recursos, movimentação ou eventos; nenhum hook mutador homologado.
