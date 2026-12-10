# Lobster

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:lobster` @304–315 / bootstrap211; EntityLobster SHA-256 `c9bfeb0cb20ebb116f19c1e016e48005517f21b3b3d3849c82bb39935f56e3ab`.

## Contrato causal observado e lacunas

`doHurtTarget` Code `b75cebe6b78ce511f7041bea71e178a4c42ee15a68b308a9cd6b1a833c42c3be`: seta ATTACK_TICK=5, delega WaterAnimal.doHurtTarget e retorna bool. `tick` Code `fb64997392541cb7d37db8afda9dc2bb6117dff5217de10e3291659aaeeb7b73`: ATTACK_TICK>0, attackProgress==3 toca LOBSTER_ATTACK; ATTACK_TICK==2, alvo não nulo e distância<1.3 → hurt(mobAttack(self),2f), bool descartado. Decrementa ATTACK_TICK e incrementa progress até5, senão decrementa progress até0. attackCooldown positivo decrementa; target!=null, distância<=1 e cooldown==0 → lookAt(180,20), AMCompat.doHurtTarget e cooldown20, independente do bool. Isso demonstra golpe diferido adicional além da delegação inicial ao host, não simples animação de fauna. Sem gate de lado explícito nesse corpo; não duplicar golpes nem presumir dano acumulado aceito. Sem mana/XP/item no fluxo. Lacunas: atributos, registerGoals, produtores/consumidores de ATTACK_TICK, NBT e autoridade host. Não certificar sem reconciliar seleção e execução.

## Evidência e limites de interoperabilidade
[CI 48467767046](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046) SUCCESS, HEAD `5eee8ec5e95042f76df5fd12dfaa0ac31203bcce`, [artifact 16364700707](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046/artifacts/16364700707), ZIP SHA-256 `228e86c33eaa7afa2ffb06d129a59025b11d77a3d3c01547cb7a5353fbb05c38`, JSON SHA-256 `4e65fe9ef3fb3b7e54d7f64f52278ef2377e26da7285ad6a71b2996364b772ba`. Grupo `remaining_fauna_triage` e registry_census, digests recalculados; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Identidade e comportamento observados, não equivalem a fechamento N2. Sem duplicar dano, spawn, consumo ou efeito de mundo. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
