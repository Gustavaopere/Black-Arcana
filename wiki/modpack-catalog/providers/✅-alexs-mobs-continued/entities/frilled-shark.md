# Frilled Shark

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:frilled_shark` @1154–1165 / bootstrap261; EntityFrilledShark SHA-256 `46d69523a7fc5e4ff2f83f964278e12d3bad568a4804aa9443b9ca77deea4900`.

## Contrato causal observado e lacunas

`hurt` Code `2b0539366a60d90ece5f8af0cc0d95af0fc71ee86170855a90eb798650b3d0c1`: source.getEntity instanceof Drowned → amount*=.5f antes de WaterAnimal.hurt. `doHurtTarget` Code `971961fef5c1db5bd4b49ea59de1c9a7859b9a52992c56ce0ca01bdcfb011425` inicia ANIMATION_ATTACK se NO_ANIMATION; retorna true, sem dano nesse método.
`tick` Code `ac1ed716cd43800caab29652cce5ac6a7ea718316e8e5ca71a63dbec4ed35507` @126–296 servidor, target não nulo, ATTACK tick12: delta self +=(-sin(yaw*.017453292f)*.06f,0,cos(...)*.06f), AMCompat.hurt(target,mobAttack(self),ATTACK_DAMAGE base float). Só retorno true aplica EXSANGUINATION 60 ticks amplifier2; addEffect bool descartado. Sem gate explícito de distância/LOS nessa passagem; depende de seleção anterior. Há branch de spawnAtLocation após hit que deve ser reconciliada com target e chance; não duplicar efeito já catalogado. Faltam atributos, goal, pressão, estado e settlement do recurso.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Nenhum hook mutador homologado, nenhum QA físico, sem certificado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Não duplicar dano, impulso, estado, evento ou recompensa do provider. Nenhuma API/hook mutador foi homologada.
