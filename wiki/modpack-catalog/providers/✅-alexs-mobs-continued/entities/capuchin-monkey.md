# Capuchin Monkey

**Estado:** ⚠️ PARTIAL — raiz de ataque por projétil/equipamento, N2 não certificado.

## Identidade

Alex's Mobs Continued 2.1.13, NeoForge Minecraft 1.21.1, modlist #021: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não presumir equivalência 2.3.0. Registry `alexsmobs:capuchin_monkey` @338–349 bootstrap213; EntityCapuchinMonkey SHA-256 `ff632fd894e55aa592a8bbba48d0e704bc15837d4a1351aa713f02df6eaf9d24`. TossedItem @355–366 bootstrap214, componente.

## Gatilhos e parâmetros

tick()V Code `4a34962bf4b49d09d8c06bb76cd0dce9e5605cb99edc846195e2108f96dad14c` @378–641: getDartTarget não nulo/vivo, ANIMATION_THROW e animationTick5 → cria EntityTossedItem(Level,self), Dart=hasDart, pitch−20°, dx=target.x+target.delta.x−self.x, dz análogo, dy=target.eyeY−1.100000023841858−self.y; soma .2f*sqrt(float(dx²+dz²)) ao dy. shoot velocidade1.15 se Dart, .75 senão, dispersão8. Salvo silent WITCH_THROW volume1 pitch .8+.4*nextFloat e PROJECTILE_SHOOT. addFreshEntity bool ignorado, setAttackDecision(target). @311–378 ramo melee pede AMCompat.knockback(target,1,target.x−self.x,target.z−self.z), hurt(mobAttack(self),ATTACK_DAMAGE base), ignora retorno, setAttackDecision(target).

## Limites

Faltam produtores de dartTarget, setAttackDecision, consumidor EntityTossedItem, início/custos de equipamento, scratch gates e NBT, inclusive autoridade de ombro. Não presumir dano/consumo/pierce pelo modo Dart. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

CI [48436934710](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48436934710) SUCCESS, HEAD `df03cbc1fe2366885e7883843a64ea3871ca3341`, artifact 16351424027 ZIP SHA-256 `8beb99db4c13ab79d25d31478c03b617d47ca5aad80d2ee78477110463b691c4`, interoperability-followup.json SHA-256 `38139b76bded0274783aa7f94a2869b0843de9af0737f69bdea8f428f35e3a64`. Hashes recalculados e digest Actions confrontado; publisher 2.1.13. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD citado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Grupo newly_observed_roots e registry_census.
