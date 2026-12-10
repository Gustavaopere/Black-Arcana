# Straddler

**Estado:** ⚠️ PARTIAL — raiz de lançamento de Stradpole como projétil, N2 não certificado.

## Identidade

Alex's Mobs Continued 2.1.13, NeoForge Minecraft 1.21.1, modlist #021: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não presumir equivalência 2.3.0. Registry `alexsmobs:straddler` @797–808 bootstrap240; EntityStraddler SHA-256 `af805129077894891a0ed6cec1eb17b643aa1acc965120bc032a6338cee34375`. Componente `alexsmobs:stradpole` @814–825 bootstrap241, EntityStradpole SHA-256 `dbbc4d4b5b213bb29d9507fa36b91eb92182fca3236af24ee37dc4d2b79e23cc`. Não é Straddleboard.

## Produtor, targeting e parâmetros

shouldShoot()Z Code `95ef737cd8a13db65e3eb3c18e8816a5179dcbdf341309522ab00e95d5aae6d2` retorna true. tick Code `1cfce78f23046289e876bd556525bfcb6a865f03e396a350f0ef9d94aa0e8b62` @72–335 exige ANIMATION_LAUNCH, vivo, animationTick20, alvo não nulo; cria STRADPOLE, parentId=self.UUID, posiciona self.x,self.eyeY,self.z. dx/dz=target−self, dy=target.eyeY−1.100000023841858−projY; soma .2f*sqrt(float(dx²+dy²+dz²)) ao dy. PROJECTILE_SHOOT, CROSSBOW_LOADING_END volume2 pitch 1/(.8+.4*nextFloat), shoot velocidade2/dispersão0; yaw=self.yaw%360 e pitch=clamp(**self.yaw**,−90,90)%360 (literal). Servidor addFreshEntity, descarta bool. Sem débito mana/XP/item explícito.

## Impacto

Stradpole.onEntityHit Code `631f45aea487d09bf8d3a1fbbd6b571d5a7fc581d4ddbd0e8ebff0cd4b2480be`: parent LivingEntity, servidor, hit LivingEntity. !isBlocking → mobProjectile(self,parent),3f e knockback .699999988079071, direção parent.x−proj.x,parent.z−proj.z independentemente de hurt aceito. Bloqueando, testa **getTarget() do Stradpole**, não hit, se Player damageShieldFor(target,3f). Limpa LAUNCHED após ambos ramos válidos; sem remove direto. Pendem colisão/lifecycle, shield, propriedade e seleção do ataque; eventual transformação do Stradpole exige prova independente. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

CI [48436934710](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48436934710) SUCCESS, HEAD `df03cbc1fe2366885e7883843a64ea3871ca3341`, artifact 16351424027 ZIP SHA-256 `8beb99db4c13ab79d25d31478c03b617d47ca5aad80d2ee78477110463b691c4`, interoperability-followup.json SHA-256 `38139b76bded0274783aa7f94a2869b0843de9af0737f69bdea8f428f35e3a64`. Hashes recalculados e digest Actions confrontado; publisher 2.1.13. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD citado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Grupo newly_observed_roots e registry_census.

## Complemento — estado lançado e expiração

Stradpole.tick()V Code `7268d37319eb773ecc93873e6160844c4c745ae26882b56f530fe31a3d1bce82`: se LAUNCHED, bodyYaw=yaw, ProjectileUtil.getHitResultOnMoveVector com predicado bootstrap0, hit não nulo/não MISS → onImpact; fator de pitch .1 em vez de1. WaterAnimal.tick depois, pitch de nado=-57.2957763671875*deltaY*(2.5 em água/lava, senão fator anterior). No chão, fora de água/lava, soma delta com X/Z (2*nextFloat−1)*.2 cada, Y .5, yaw nextFloat*360, limpa onGround, hasImpulse=true. noGravity=false e em água/lava true. isDespawnSoon → despawnTimer++, >100 zera contador, spawnAnim e remove DISCARDED; sem guarda de servidor explícita nesse corpo. Não inferir que todo Stradpole lançado recebe despawnSoon sem prova de shoot/setter. O uso independente [Stradpole — transformação](stradpole.md) é outro gatilho/custo, não duplica a raiz de lançamento. PARTIAL.

CI [48436934710](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48436934710) SUCCESS, HEAD `df03cbc1fe2366885e7883843a64ea3871ca3341`; artifact 16351424027 ZIP SHA-256 `8beb99db4c13ab79d25d31478c03b617d47ca5aad80d2ee78477110463b691c4`, JSON SHA-256 `38139b76bded0274783aa7f94a2869b0843de9af0737f69bdea8f428f35e3a64`. Hashes recalculados e digest Actions confrontado; publisher 2.1.13. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` nesse HEAD, grupo newly_observed_roots / registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
