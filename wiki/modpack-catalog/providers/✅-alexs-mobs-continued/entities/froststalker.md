# Froststalker

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:froststalker` @1205–1216 / bootstrap264; EntityFroststalker SHA-256 `ebc6796b5a17322d643599a398bf941afa01783689a7b403e251e71be3f00c39`.

## Contrato causal observado e lacunas

`hurt` Code `dc7b509c83d031443a289e40f6dfe1be722e3ebd26cc41263a70f63d8f16f8f4`: DamageTypeTags.IS_FIRE dobra amount antes de Animal.hurt. Hit aceito, hasSpikes, !isSpikeShaking, source.getEntity não nulo e distância<10 → setSpikeShaking(true), shakeTime=20+nextInt(60) (20–79), standFor(shakeTime+10). `tick` Code `7c38786e46ac987cefcd27eb5a7fb32325e3d16cb0ab6616bdaea136b3dcc8a4` @698–871: shakeTime>0 e múltiplo de5 → n=2+nextInt(4) (2–5) projéteis EntityIceShard, yaw=(i+1)/n*360f, pitch=self.XRot-nextInt(40), roll0, speed=.15f+nextFloat*.2f, inaccuracy1; addFreshEntity bool ignorado. Decrementa shakeTime; ao chegar a0 e shaking, limpa flag; nextInt(2)==0 limpa spikes. IceShard registry @1222–1233 bootstrap265 é componente da reação.
`jumpFromGround` Code `635129f9865976f9d148a9465e805eb7d368d8f618b8f114c7993e87f5e03843`: Y=getJumpPower+getJumpBoostPower (double dos floats), X/Z anteriores +(-sin(yaw)*.2f,cos(yaw)*.2f), hasImpulse=true e CommonHooks.onLivingJump. `frostJump` chama esse método. Faltam impacto/dano/owner dos shards, atributos, modo bípede, fraqueza, attack dispatch/animations, targeting e persistência. Não transportar mecânica do helmet.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Nenhum hook mutador homologado, nenhum QA físico, sem certificado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Não duplicar dano, impulso, estado, evento ou recompensa do provider. Nenhuma API/hook mutador foi homologada.
