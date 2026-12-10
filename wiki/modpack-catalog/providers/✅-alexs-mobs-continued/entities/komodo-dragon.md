# Komodo Dragon

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:komodo_dragon` @321–332 / bootstrap212; EntityKomodoDragon SHA-256 `e7d5639b2b8e849397dc4bd043b4587e64c2589c71a7c59089cecf3eca40485c`.

## Contrato causal observado e lacunas

doHurtTarget Code `a63eb7897793e7f1ac29f9b1a52ee12160ea723f1b5276ed88dc93a32cac06dc`: TamableAnimal.doHurtTarget false→false; true e LivingEntity → POISON amp0, 100 ticks (default), NORMAL200, HARD400; addEffect bool ignorado e retorna true. Dano base host-owned, não duplicar poison. mobInteract Code `050f6bbcb5b8cf13ed9e89b149297f5163395dbc19c4ccb10eaac1717815613c`: tame com food tag/stack e condição própria; cura10 via usePlayerItem; owner tame após respostas anteriores não SUCCESS pode alimentar breed (inLoveTime600, usePlayerItem), equipar saddle via usePlayerItem, retirar saddle com tag e spawn de item, ou montar se !shift && !baby && saddled (startRiding bool descartado); caso alternativo altera command. tickRidden Code `8bdd65c270946a7b8b7b52ac0f8ef4d0724629fe247cedcf968909e178133190` contém controle de movimento e target. KomodoDragonAIBreed tem spawnParthogenicBaby Code `0f7a1d750d5a12ec0787fc3079e509df9460f6b91ae83d147d5deed30b079d51` observado, não inferir chance ou efeito sem análise. Faltam tame/controle, reprodução especial, atributos, targeting, custos/flags e estado salvo.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Provider/host mantém autoridade. Não duplicar dano, efeitos, recursos, movimentação ou eventos; nenhum hook mutador homologado.
