# Snow Leopard

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registry `alexsmobs:snow_leopard` @610–621 / bootstrap229; classe SHA-256 `7b45e1e88a3aac6719709ed5d9c5345819b7d99d25582e7ff404a59b980f74dc`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Perseguição furtiva, pounce com multiplicador e ataque animado. `SnowLeopardAIMelee` SHA `b0f8ba180cceb1ce5071cf4480e77402ff6b966a229ed90d0a40cd57d84998fa`. canUse Code `478da572358cc4effccefce19918f45a3f90f1ada611b5c6e85202c6c1c7aa40`: alvo não nulo, !sleeping, !sitting, alvo vivo OU Player, self adulto. start Code `a7812a02bdf6cbfa25ebce0259eaf25cbe7b9f6755267adc48595ea43081e3a8`: captura target, stalk se distância>10 para Player igual a lastHurtByMob não nulo, senão distância>4, secondPartOfLeap=false.
tick Code `f296fc979bd3fc6c1dc14fd9add0b98451cf69c7370af3c3154b50bc6586fbf1`: jumpCooldown positivo decrementa. Stalk, segunda fase, setTackling(!onGround), lookAt; d<3 e LOS → hurt(mobAttack(leopard), float(ATTACK_DAMAGE efetivo*2.5)), descarta bool e limpa stalk/segunda fase. Caso contrário onGround e cooldown0 → limpa sneaking, jumpCooldown10+nextInt(10), V=target−self horizontal; se |V|²>1e−7, V=normalize(V)*.9+oldDelta*.8; escreve (Vx,Vy+.6000000238418579,Vz). Y não é simplesmente sobrescrito por .6. Primeira fase busca leapPos se nula ou d²(target,leapPos)>250: calculateFarPoint(50) ou LandRandomPos.getPosTowards(10,10,target.position); senão sneaking=true, nav speed1, d²(self,leapPos)<9 e LOS→segunda fase, stop nav. 
`EntitySnowLeopard.tick()V` Code `5d36963ec557ec494168f12f5a8ed6fa2f9aa7b7bda147e1264a7c19249ee502` @258–316: transição sneaking escreve MOVEMENT_SPEED base .25d e flag; transição inversa restaura .3499999940395355d. @603–779: alvo a distância<(width_self+width_target)*.6 e LOS → swipe L/R no tick7, AMCompat.doHurtTarget e knockback .5; não confundir com pounce 2.5x. Sem mana/XP ou item próprio. Restam seleção de alvo, calculateFarPoint, atributos, sequência completa de ataques e estado NBT; não duplicar settlement nem presumir hook. PARTIAL.

## Evidência e limites de interoperabilidade

[CI 48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350) SUCCESS, HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, JSON SHA-256 `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage` e registry_census; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Pontos observáveis não equivalem a hooks homologados. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
