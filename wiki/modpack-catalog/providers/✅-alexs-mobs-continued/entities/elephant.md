# Elephant

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:elephant`, AMEntityRegistry.<clinit> @576–587 #227, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityElephant SHA-256 f548a2a43a93bf067210e67a5afd5ba5b9210ed833dae0825d8a8a4ed6e379d0. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`triggerCharge` bd3dd4d6559f20e8506d7f2bcf3199bac608e2954ac5a221d14e1a271755c5fa controllingPassenger presente, chargeCooldown0,!charging,NO_ANIMATION,isTusked → charge prep,eatItemEffect(stack),heal2,true; senão false. Não presumir shrink. `launch` b8be7f6171b963e57774e18d2f2323c33ead9bdbd382f72084a27534203a9a63 alvo onGround: push(dx/D*s,y,dz/D*s), D=max(dx²+dz²,.001), s2/y.5 true, s.5/y.20000000298 false.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Caller, duração, alvo, custo e persistência. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Carga montada, ataques e consumo

`tick()V` Code SHA-256 `175d14abdb5b60870ef2d9c3b8c61e1713f58d3514ed1ec410c11f3f7ecaeaa2`: @547–656 decrementa chargeCooldown positivo, incrementa chargingTicks enquanto charging, senão zera; CHARGE_PREPARE no tick20 seta charging; com controllingPassenger presente e chargingTicks>100 encerra e grava cooldown200. @656–741 parte do target próprio, pode substituir pelo lastHurtMob do Player controlador se não aliado e UUID distinto do próprio; nesse ramo distância extra para ataques =4. @742–879 servidor e alvo não nulo; sem passageiro, distância>width*.5+.5, tusked, LOS, NO_ANIMATION, !charging, cooldown0 inicia preparação. @879–1016 distância<10 com charging seleciona FLING; distância<2.1 com charging solicita knockback1, adiciona .699999988079071 em Y ao delta do alvo, pede dano mobAttack 2.4f*ATTACK_DAMAGE BASE, chama launch(true), encerra charging e cooldown400; não condiciona lançamento ao aceite do dano. @1016–1202 outros ataques com distância<4.5+distância extra, nos ticks15/17 de animação, usam dano base (sem multiplicador de carga). @1202–1295 servidor sem target nem controlador cancela charging; alteração de estado atualiza MOVEMENT_SPEED base de .3499999940395355 para .6499999761581421 na carga e volta na saída.

@1422–1575: vivo e charging → LivingEntity no AABB.inflate(1), exclui self; se tame exclui aliados; se não tame exclui EntityElephant. Solicita dano mobAttack 8+8*nextFloat, intervalo [8,16), depois launch(true) mesmo se hurt retornar false. MaxUpStep2 no ramo ativo, senão1.1. Esse trecho não tem guarda de lado própria; não afirmar execução exclusivamente servidor sem contrato host.

`tickRidden(Player,Vec3)V` Code `e96811247156913d9fd4578d15b5263bbabdc6e18075a984b2780a59988c0345`: super, se input zza ou xxa não zero, rot rider (pitch*.25), head/body/old yaw, maxUpStep1, stop navigation, limpa target e setSprinting(true). `mobInteract` Code `091f0920efb9ee8fd2823f956b8044a45ea6b03ecc8d510d60a8d0e25c080fe5` @59–125: canTargetItem e mão da criatura vazia → copia stack count1 e shrink1 sem exceção criativo nesse trecho; ELEPHANT_TAMEABLES registra UUID do ofertante. @319–547 do tick EAT tick17, consome stack da criatura (EMPTY), solicita cura10; tameabilidade depende de tag, !tame, !tusked ou bebê, UUID presente, sorteio; não confundir esse consumo com custo de triggerCharge. `getControllingPassenger` e NBT presentes como assinaturas (corpos ainda não retidos); falta caller de triggerCharge, predicado de item e dados persistidos. PARTIAL.

**Evidência adicional:** CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`, artifact 16215315329, ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`, interoperability-followup.json SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`, grupo additional_gameplay_candidates. Ambos recalculados nesta retomada; fingerprint interno confere com publisher 2.1.13. Reprodução: `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output`. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.
