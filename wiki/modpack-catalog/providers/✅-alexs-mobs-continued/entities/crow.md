# Crow

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:crow` @644–655 / bootstrap231; EntityCrow SHA-256 `90ca112b42c301830696464da8662b2244f3ecb5b9898da7d65e41aa6ce81232`.

## Contrato observado — raid de cultivo
`CrowAICircleCrops` SHA `c18a30f766fc5184f5159ae2dd25f651471707d67f6897d7e666928596ed0119`. `canUse` Code `4d8aabc7c622f2dd5b5f7f832edfee1dff9eb2500d10033b7636a8aabfe6ca40`: adulto, AMConfig.crowsStealCrops, target nulo/morto, !tame, fleePumpkinFlag0, !aiItemFlag e super MoveToBlockGoal.canUse. `isValidTarget` Code `0ff71de44c4378b0fd71847ebdcc19984284da47a27c7624b528db6d6581f83d`: BlockState.is(AMTagRegistry.CROW_FOODBLOCKS). `destroyCrop` Code `574214eecbe784896640e57afa1f687c41c12729f65b2035004f3db1465a6ba7`: !canSeeBlock → stop e tryTicks1200; com visibilidade, gamerule MOB_GRIEFING, CropBlock age>0 → setBlockAndUpdate(max(0,age-1)); age0 → destroyBlock(pos,true); não CropBlock com gamerule → destroyBlock(pos,true); bools ignorados. Ao final stop e tryTicks1200. Não inferir drop garantido ou contornar política de mundo. `tick` do goal Code `3bbdcbc17ac0a2197351f62bf6f7667a5cff7d06f869bfffd41f3f871237a74e` disponível no artefato.
## Limite N2
Faltam lifecycle da aproximação/circling, tags efetivas, interação/tame/transport, consumidores e estado salvo. Nenhum custo próprio mana/XP demonstrado; host mantém autoridade. Raiz de manipulação de cultivo, não cast estrito.

## Evidência e interoperabilidade
[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, [artifact 16363207583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451/artifacts/16363207583), ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, interoperability-followup.json SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint exato; grupo `remaining_fauna_triage`, reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Possíveis pontos observáveis são decisões e parâmetros documentados; nenhuma API/hook homologado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Sem certificado no ledger.
