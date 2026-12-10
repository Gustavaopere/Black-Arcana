# Gazelle

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:gazelle` @83–94 / bootstrap198; EntityGazelle SHA-256 `3788285cb5c93c49297eeae2db4f35e8ab67975f9ea0266a771595143b5f1299`.

## Contrato causal observado e lacunas

`hurt` Code `8412207b14f3bd24cb0a734d4b141f7d1f4e7ef98a83c5910e29e4276f289128`: Animal.hurt aceito → revengeCooldown=100+nextInt(150) (100–249) em self e Gazelle da classe em AABB.inflate(15,7.5,15). `tick` Code `5c498d99e19e0969595b35db008f07b7ca14094b8a5e2c95cca60cd216ee93dc` @130–256: cooldown>=0 decrementa; igual0 limpa lastHurtByMob se não nulo; setRunning(cooldown>0); running && !hasSpedUp seta flag/sprint e base MOVEMENT_SPEED .4749999940395355; !running && hasSpedUp limpa ambos e sobrescreve base .25. Não são multiplicadores nem restauração de valor externo. Reação coletiva e velocidade própria comprovadas. Faltam atributos, lado/target AI, defaults e persistência do cooldown/flags. Não inferir custo de stamina/mana.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Nenhum hook mutador homologado, nenhum QA físico, sem certificado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Não duplicar dano, impulso, estado, evento ou recompensa do provider. Nenhuma API/hook mutador foi homologada.
