# Warped Mosco

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:warped_mosco`, AMEntityRegistry.<clinit> @763–774 #238, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityWarpedMosco SHA-256 5a9ef5750952a17f61e8dd3b5fc5ff424422ac36edf142d00a9a47952eee55cc. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`spit` 780f57bcc62d1c99df1188239a3c3ca047c143ec1d7a7bd141887f97be0e0a8d somente ANIMATION_SPIT, lookAt100/100,ybody=yhead, loop i<2+nextInt2 reavaliado por iteração, 2 ou3 tentativas. Cria EntityHemolymph shoot1.5/inaccuracy5 com correção .2f sqrt; evento/som salvo silent, addFreshEntity ignorado.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Animação, timing, demais formas de ataque, targeting, persistência. Distinto do Hemolymph Blaster. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Ramos ofensivos, impulso e alteração de mundo

`tick()V` Code `b98eefe3962a96fd2d92c3c6cc7073e41059183c78a570e92bef6fc7aef3606c` @293–468: horizontalCollision e AMPlatform.mobGriefing → AABB inflate .2, BlockPos.betweenClosed(floors dos limites), só estado com tag WARPED_MOSCO_BREAKABLES pede destroyBlock(pos,true,self); agrega boolean, se nenhuma remoção aceita e onGround solicita jump. Não é permissão genérica para quebrar blocos. @469–521 alvo presente e criatura viva, SUCK animationTick3, distância<4.7 → AMCompat.startRiding(target,self,true), ignora retorno. @522–652 SLAM tick19 consulta LivingEntity em AABB inflado5, exclui aliados, EntityWarpedMosco e self, pede mobAttack 10+8*nextFloat e depois launch(true) inclusive se hurt falhar. @653–722 PUNCH_R/L tick13, d<4.7 → pede dano mobAttack pelo getAttributeValue(ATTACK_DAMAGE), depois knockbackRidiculous(.9), independente de boolean de hurt. @723–745 slam tick19 chama spawnGroundEffects. `getRandomAttack` Code `d14b344fb652925f213ab94ff4e300e8038b77e74dff437849933df7b1d80401` nextInt4 seleciona PUNCH_L/R, SLAM, SUCK (um índice cada). `launch` Code `cf55d8fe0dd2d13e674e9e2c2f6f971489f5aea8cb2a014b4432da83ea493933`: só onGround, dx/dz=alvo-self, D=max(dx²+dz²,.001), push(dx/D*s,y,dz/D*s), true s2/y.5, false s.5/y.20000000298023224. `knockbackRidiculous` Code `1ff31288a64fe2f70193ab53de0ac4eb8d8a48c3406e2ed8b8b926fc1a9dc131` delega AMCompat.knockback(alvo,força,selfX-alvoX,selfZ-alvoZ), depois soma no delta Y clamp(1 - KNOCKBACK_RESISTANCE **do atacante**,0,1)*força*.45f; não é resistência do alvo nessa parcela. Ainda faltam seleção/dispatch de ataques, lifecycle de passageiros, consumidor Hemolymph e persistência.

**Evidência adicional:** artifact 16215315329, CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`, ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`; JSON SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`, grupo additional_gameplay_candidates. Hashes recalculados e digest Actions conferido. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED.
