# Enderiophage

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:enderiophage`, AMEntityRegistry.<clinit> @1001–1012 #252, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityEnderiophage SHA-256 2eda36e5d547a3a71c45327a71273f0c0d3e9900fc992fcb3e342d87d36c1533. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`rideTick` a4f5372896e341e66bdad00675a67c54acdb28a0178a751ff1543c3439885ae3 @267–325 dano1 se HP<=max*.2, senão6; HP<1.5 pula hurt, senão exige true AMCompat.hurt. @335–423 dismountCooldown100; Enderman missingEye=false,heal5,BLINDNESS400,fleeAfterStealTime400,flying true e angryEnderman; outros, sorteio1/3 e !missingEye aplica ENDER_FLU12000 ou atualiza existente.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Gates, fórmula de atualização, montagem e persistência. Não duplicar efeito/rocket. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Liquidação da infecção e autoridade

`rideTick` @0–54: se passageiro de entidade não viva stopRiding e termina; senão zera delta, chama tick, incrementa attachTime se continua passageiro. Para veículo LivingEntity, index na lista passageiros, acompanha rotações e posição lateral pelo width e ângulo bodyYaw+90°*index; y=max(yVeículo+eyeHeight*.25,yVeículo). @215–264 removeVehicle se veículo morto ou Player criativo, mas não retorna nesse ponto; setPhagePitch(0), ramo ofensivo só servidor e attachTime>15. @267–328 HP<1.5 salta pedido hurt; demais exigem aceitação do pedido para entrar na liquidação. @426–640 em não Enderman, nextInt(3)==0 e !missingEye: ENDER_FLU ausente → 12000 ticks, amp0; existente → lê duração e amp, remove efeito (retorno ignorado) e solicita novo com duração anterior e min(amp+1,4), não soma duração; heal5, evento e som, setMissingEye(true), independentemente do resultado addEffect. @640–679 servidor limpa target/lastHurt e para goals nesse ramo de sorteio. @679–764 removeVehicle, limpa target, dismountCooldown100, envia MessageMosquitoDismount e seta flying se HP<=0, fleeAfterStealTime>0, missingEye e veículo não Enderman, ou !missingEye e Enderman. Sem inferir sucesso de despacho da mensagem. `hurt` Code `f34f6e6dc8c8a02be1a6950302e628b2748a582ccefc92d88d286e22fd815ba6`: invulnerável → false; se DamageSource.getEntity Enderman transforma entrada (dano+1)*.35 e grava angryEnderman; delega Animal.hurt. `onSpawnFromEffect` Code `f48ff058f140fd59a3322df4d474dbd03637d9082bc96dd9211db4952c05e0b8`: prevEnderiophageScale e setter scale .2f. Não duplicar efeito ENDER_FLU como raiz desta criatura. Persistência, AI que monta e controles de mensagens permanecem pendentes.

**Evidência adicional:** artifact 16215315329, CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`, ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`; JSON SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`, grupo additional_gameplay_candidates. Hashes recalculados e digest Actions conferido. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED.

### Temporização e estado pós-roubo — 09/12/2026

`tick()V` Code `e9438c1cbff722564ce2506c0fe837107e426b3e36f453d6339834eede0b6ed2` @16–75 decrementa slowDownTicks, dismountCooldown, squishCooldown quando positivos; slowDownTicks positivo antes do decremento seleciona fatores .33f e .1f. @75–239, somente servidor: quando não passageiro, attachTime não zero é resetado. Se fleeAfterStealTime>0, decrementa a cada execução; angryEnderman não nulo solicita getBlockInViewAway(pos,10f); se timer<5, NeutralMob.stopBeingAngry quando aplicável, AMCompat.stopRunningGoals de ambos goalSelector e targetSelector (exceção capturada com printStackTrace), limpa referência. Se posição de fuga não nula, flying=true e solicita MoveControl.setWantedPosition velocidade1.2999999523162842. @899–928 missingEye com alvo não nulo e não EnderMan limpa alvo. @1186–1207 getPhageScale<1 → setPhageScale(scale+.05f), sem clamp demonstrado no corpo. Não inferir persistência dos contadores, sucesso da movimentação nem autorização de montagem a partir destes pedidos.

**Evidência:** [CI 48170481198](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48170481198) SUCCESS no HEAD `374bb6e5f8e7f3c36fa1f9b3e6e578665862600c`; artifact 16221264919, ZIP SHA-256 `80a52ad813c975a6d0fd875614af2071e56869c60ecbb5acfb6be167d0da093b`, JSON SHA-256 `8d3a07ed5d394974100d85cc3dcce8f7aae1d38f92a6faa79ac7ce008a187692`, digest Actions conferido; grupos additional_gameplay_candidates e resources. PARTIAL, NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.

### Complemento causal — 09/12/2026

registerGoals Code 782260f5bb219ffdad412e3bcbebbfa85003d9a0f2b31f80ef147f914667cccb: super, Float0, FlyTowardsTarget1, AIWalkIdle2; target1 $1 EnderMan intervalo15 true/true sem predicado, $2 LivingEntity intervalo15 true/true ENDERGRADE_OR_INFECTED; HurtByTarget3 array EnderMan. NBT add/read Code 84d2c17f1fafe8d46763e927c88822d0971c0b7f3371b76d61836fb18184c4d4/9e6bf220d602c5fa23925c6c9ce08f4baa375c41a65c7a64e2b85b5f5b842a50: super Animal, Flying, MissingEye, Variant, SlowDownTicks; attachTime, fleeAfterStealTime e dismountCooldown não explícitos. Restam predicado, AI de montagem, inner goals.

**Evidência adicional:** [CI 48409106349](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48409106349) SUCCESS HEAD `4ad7e08a1b6bf29350e4fea4a692f8f356f10c93`; artifact 16338027106 ZIP SHA-256 `b5c975ee664f38e74a645743f47f765a2fa726d2af889455d889c930acb311c7`, JSON SHA-256 `672a456968c7d598582989a8673ab328abe46b9c52dfacc8e3f1588688e6e226`; host 16335819386 ZIP SHA-256 `feee5537d7f0d29b1bb5597cf7272a9ed2bcd506bb9fb27278f72343e70088d5`, JSON SHA-256 `0b8d556df7fa35a8b460e1498650e126744218e6608b4c65ce3c901b87d99d45`. Grupos partial_entity_settlement/entity_contract_producers, host 21.1.250; hashes recalculados e conferidos com digest Actions. Reproduzir docs/qa/alexsmobs_230_differential.py nesse HEAD com --interoperability-followup-output e --host-followup-output. Complemento, não certificação antecipada. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
