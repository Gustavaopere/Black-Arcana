# Flying Fish

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:flying_fish` @1647–1658 / bootstrap290; EntityFlyingFish SHA-256 `276de644f4d6890520436aee576897ee6c2c051b49d1c44fc90850219f952ad2`.

## Contrato causal observado e lacunas

`hurt` Code `3ce167f5acb4ea5429bbdaae514ed1f25a97bce8e2ec6952bf4989a96da7b456`: WaterAnimal.hurt aceito e source.getEntity()!=null → glideIn=0 em self e FlyingFish da classe em AABB.inflate(15,7.5,15). `tick` Code `01a9060dfae0146ee145d43543abaeca078d335dfdd38c84e5e8e2917d87dfd6`: isGliding incrementa flyProgress até 5; fora da água/bubble com deltaY<0 multiplica Y por .5, X/Z intactos. Fora de gliding flyProgress decrementa até 0; glideIn positivo decrementa. Fora da água, vivo, onGround e nextFloat<.05f → delta adicional X/Z (2*nextFloat-1)*.2f e Y=.5.
`travel` Code `438f67ed0e9ad3e9e4dc58e2f35676b3adc17e616f2e5e328a4bf5539ccb4ea4`: effectiveAI e inWater, moveRelative(getSpeed,input), move SELF delta; delta *= (.9,double(float .6),.9), sem target acrescenta Y=-.005; outros casos super WaterAnimal.travel. Faltam goal/impulso de início do glide, duração/cooldown e atributos/estado salvo; não confundir mecanismo do mob com Flying Fish Boots.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Nenhum hook mutador homologado, nenhum QA físico, sem certificado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Não duplicar dano, impulso, estado, evento ou recompensa do provider. Nenhuma API/hook mutador foi homologada.

## Complemento causal — estado e impulso de planagem

Atributos HP6, speed .30000001192092896. Construtor glideIn=50+nextInt(75) (50–124); GLIDING synced false; NBT FromBucket/Variant não inclui glideIn/GLIDING. GlideGoal prioridade2. `GlideGoal.stop`: surface/glide null, glideIn=150+nextInt(75), setGliding(false). `GlideGoal.tick`: água e distância² da superfície>3 → moveTo centro X/Z+.5,Y+1, speed1.2000000476837158; se gliding, stop. Ramo alternativo para navegação, V=center(glide)-center(surface); comprimento<.2 usa look angle, normalize*.1. Se !gliding, Y=float(.4f+randf*.2f); senão Y=0, e gliding+água encerra. Adiciona ao delta (V.x,Y,V.y), terceiro componente usa literalmente y do vetor, não z; ajusta pitch/yaw, gliding=true. Lacuna residual: corpo canUse/canContinueToUse/findSurfacePos/findGlideToPos do GlideGoal para fechar condições e duração.

Evidência complementar: [CI 48467767046](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046) SUCCESS no HEAD `5eee8ec5e95042f76df5fd12dfaa0ac31203bcce`; [artifact 16364700707](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046/artifacts/16364700707), ZIP SHA-256 `228e86c33eaa7afa2ffb06d129a59025b11d77a3d3c01547cb7a5353fbb05c38`, JSON SHA-256 `4e65fe9ef3fb3b7e54d7f64f52278ef2377e26da7285ad6a71b2996364b772ba`. Grupo `residual_twelve_contracts` do publisher exato; digest recalculado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Sem promoção de certificado neste lote.
