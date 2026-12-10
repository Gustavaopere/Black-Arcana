# Skelewag

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registry `alexsmobs:skelewag` @1664–1675 / bootstrap291; classe SHA-256 `2b4e39685b0f0e6fa4fa18879abf6827e877f6cfecb8d41b70819e4a44378cd1`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Ataques nativos de estocada e área multihit, distintos da Skelewag Sword. `tick()V` Code `66222b64d1e3bccd03874dcd0da9643331daffd2c1f7aa185cad7499dbbaffc5` @180–500: alvo não nulo e d<2+target.bbWidth, lookAt(350,200). STAB tick7 e LOS ao alvo → delta self +=(-sin(yaw*.017453292f)*.02f,0,cos(yaw*.017453292f)*.02f), AMCompat.knockback alvo força1 e razões target−self X/Z; hurt(mobAttack(self), float(ATTACK_DAMAGE base)), bool descartado. SLASH com animationTick%5==0 e 0<tick<25 (5,10,15,20), LOS ao alvo principal → consulta LivingEntity em AABB do alvo inflada2 em todos os eixos; exclui self, entidades passageiras do mesmo veículo e aliadas ao self (predicado chamado no candidato), para cada restante hurt(mobAttack(self),float(ATTACK_DAMAGE base)*.5f), bool ignorado. Sem novo LOS individual, não inferir hit garantido nem somar automaticamente quatro aplicações. Nenhuma guarda de lado explícita nesse trecho; verificar origem do agendamento. @500–522 onLandProgress>=5 e veículo → ejectPassengers. Fora d'água e onGround com nextFloat<.2, soma (randX*2−1)*.2,.5,(randZ*2−1)*.2 ao delta, com sorteios independentes. Sem mana/XP ou item próprio observado. Lacunas: goal produtor STAB/SLASH e seleção de alvos, atributos, riders, estado e persistência. Não confundir a raiz com arma ou assumir efeito de status. PARTIAL.

## Evidência e limites de interoperabilidade

[CI 48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350) SUCCESS, HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, JSON SHA-256 `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage` e registry_census; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Pontos observáveis não equivalem a hooks homologados. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
