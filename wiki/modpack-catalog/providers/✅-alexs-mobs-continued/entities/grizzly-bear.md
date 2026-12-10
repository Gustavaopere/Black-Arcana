# Grizzly Bear

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:grizzly_bear` @15–26 / bootstrap194; EntityGrizzlyBear SHA-256 `f8ae1b4936cc049a35cd7637c2b46d570136c236464ae28c971fd2cc06a42852`.

## Contrato causal observado e lacunas

GrizzlyBearAIBeehive SHA `47e70c2d1953be149725577cb0bc87921cd756ed307cbe591ad9f5654a905884`. canUse Code `578432df7c24f7d2a6fa35637872b0831a03abe9c53d9e214e464fd8d9221c44`: adulto e super MoveToBlockGoal.canUse. eatHive Code `41d3153449e268d7d2eae815f3f47263ade0b62fa9c89ab32f35f0addacfd834`: AMPlatform.mobGriefing e tag de bloco, BeehiveBlockEntity, emptyAllLivingFromHive, updateNeighbourForOutputSignal, cria stack e solicita entidades de item em loop dependente de honey level; destrói bloco sem drop ou atualiza honey level a 0 conforme branch; consulta Bee em AABB ±15, persistent anger100, target bear, stay out of hive400. Não tratar todos os ramos como equivalentes nem assumir sucesso do host. EntityGrizzlyBear.tick Code `55632c19cc887e611771af75a36f11725e6ba3363e9e2b929b1552b5c3cc03e2` contém heal, honeyed, tame/owner, attack/knockback; mobInteract Code `0fae5ff3ac0e39a97b4cf601f1bba51a83af3760661434e2653cd26e6a576620` inclui montaria e comandos. Faltam valores e guards integrais, custos de interação, attrs, estado salvo e parâmetros de loot.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Provider/host mantém autoridade. Não duplicar dano, efeitos, recursos, movimentação ou eventos; nenhum hook mutador homologado.
