# Flying Fish

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 estático concluído; NO_MUTATION / NOT_TESTED.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:flying_fish` @1647–1658 / bootstrap290; EntityFlyingFish SHA-256 `276de644f4d6890520436aee576897ee6c2c051b49d1c44fc90850219f952ad2`.

## Contrato causal observado

`hurt` Code `3ce167f5acb4ea5429bbdaae514ed1f25a97bce8e2ec6952bf4989a96da7b456`: WaterAnimal.hurt aceito e source.getEntity()!=null → glideIn=0 em self e FlyingFish da classe em AABB.inflate(15,7.5,15). `tick` Code `01a9060dfae0146ee145d43543abaeca078d335dfdd38c84e5e8e2917d87dfd6`: isGliding incrementa flyProgress até 5; fora da água/bubble com deltaY<0 multiplica Y por .5, X/Z intactos. Fora de gliding flyProgress decrementa até 0; glideIn positivo decrementa. Fora da água, vivo, onGround e nextFloat<.05f → delta adicional X/Z (2*nextFloat-1)*.2f e Y=.5.
`travel` Code `438f67ed0e9ad3e9e4dc58e2f35676b3adc17e616f2e5e328a4bf5539ccb4ea4`: effectiveAI e inWater, moveRelative(getSpeed,input), move SELF delta; delta *= (.9,double(float .6),.9), sem target acrescenta Y=-.005; outros casos super WaterAnimal.travel. Condições, impulso, duração/cooldown e estado completados abaixo; não confundir mecanismo do mob com Flying Fish Boots.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Nenhum hook mutador homologado, nenhum QA físico. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Não duplicar dano, impulso, estado, evento ou recompensa do provider. Nenhuma API/hook mutador foi homologada.

## Complemento causal — estado e impulso de planagem

Atributos HP6, speed .30000001192092896. Construtor glideIn=50+nextInt(75) (50–124); GLIDING synced false; NBT FromBucket/Variant não inclui glideIn/GLIDING. GlideGoal prioridade2. `GlideGoal.stop`: surface/glide null, glideIn=150+nextInt(75), setGliding(false). `GlideGoal.tick`: água e distância² da superfície>3 → moveTo centro X/Z+.5,Y+1, speed1.2000000476837158; se gliding, stop. Ramo alternativo para navegação, V=center(glide)-center(surface); comprimento<.2 usa look angle, normalize*.1. Se !gliding, Y=float(.4f+randf*.2f); senão Y=0, e gliding+água encerra. Adiciona ao delta (V.x,Y,V.y), terceiro componente usa literalmente y do vetor, não z; ajusta pitch/yaw, gliding=true. Condições de entrada, continuidade e busca completadas abaixo.

Evidência complementar: [CI 48467767046](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046) SUCCESS no HEAD `5eee8ec5e95042f76df5fd12dfaa0ac31203bcce`; [artifact 16364700707](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046/artifacts/16364700707), ZIP SHA-256 `228e86c33eaa7afa2ffb06d129a59025b11d77a3d3c01547cb7a5353fbb05c38`, JSON SHA-256 `4e65fe9ef3fb3b7e54d7f64f52278ef2377e26da7285ad6a71b2996364b772ba`. Grupo `residual_twelve_contracts` do publisher exato; digest recalculado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — condições, targeting e ciclo de planagem

EntityFlyingFish$GlideGoal SHA-256 `84504f14a2be1ac929b73a264f6adddc0e516428b2914f6b02e49c411b9206d3`; canUse Code `3489c81f7415f5504c5528c73a84613671838c6f0219f5887ad2c2ac708fa8c8`: água/bubble e (glideIn==0 ou nextInt(80)==0, inclusive cooldown positivo); exige superfície e destino não nulos, atribui ambos e glideIn=0. canContinueToUse Code `109d058f66493386547c074377f5e171bfa3cc69c05356f274c535585301e390`: pontos não nulos e (!onGround ou água/bubble). start vazio; duração não fixa.
findSurfacePos Code `fda44a776ebf325f3d1ee03ce99ccfdc587c1bb81274356f96a8a51723f7b33c`: 15 tentativas X/Z -8..7 no Y atual, sobe enquanto água e abaixo de maxBuildHeight; candidato não água, abaixo água e canSeeBlock. findGlideToPos Code `218249e6e7a96ec8ec272cc249e5e2b4212e72a10e0e714c14e724cf6fada7c5`: direção normalizada superfície−posição do mob; d=1+8*nextDouble; enquanto d>2, desloca superfície por X/Z da direção*d convertidos a int, Y fixo; mesmo predicado água/visibilidade; d-=1 até sucesso ou null. canSeeBlock Code `237c04ffe341c6328939ca2707a922598627530b418d7ff1e304b4923b27bad3`: clip olho→centro COLLIDER, fluido NONE, igualdade BlockPos retornado com candidato (não mero MISS).
tick Code `dce1bfc9c5d332f0f7f2543fbf8435c263c8ca723e17f5934df0ba6cb62ee4df`: no ramo gliding+água chama stop, mas continua até setGliding(true); terceiro componente do impulso literalmente V.y. Pitch -atan2(deltaY,horizontal)*57.2957763671875; yaw atan2(deltaZ,deltaX)*57.295776f-90. Não corrigir implementação na catalogação. Sem mana/XP/itens ou alvo ofensivo. Estado GLIDING synced, temporários não persistem conforme NBT acima. Fronteiras de leitura: hurt, tick/travel, goal; não duplicar impulso ou antecipar mudança de estado.

[CI 48594360434](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48594360434) SUCCESS, HEAD `38b05f595c2a643eb6e0dc1fe651eaddbd10454e`, artifact 16428028166, ZIP SHA-256 `b45c2ad18d5dfd78909afdf485629eef688c5563d42eb06e8994eb21de56da18`, JSON SHA-256 `1d237ec8da959600f194737867d4c1083fae1d9d4597ee7cafe0a343e858587d`; digests recalculados, publisher 2.1.13 conferido. Grupo `remaining_owned_goals_contracts`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD da CI.
