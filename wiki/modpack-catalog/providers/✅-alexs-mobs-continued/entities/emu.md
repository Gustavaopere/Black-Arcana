# Emu

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:emu` @848–859 / bootstrap243; EntityEmu SHA-256 `159bee64be8671e617be5eef98dac86b9cb2f7ddb11d521b0062432be3d4560d`.

## Contrato causal observado e lacunas

Golpe duplo: `doHurtTarget` Code `72a8a38de0908368b3c7cee580f5530de7d6148353d41b27288a71cdc6e68529` inicia ANIMATION_SCRATCH se NO_ANIMATION e retorna true sem hurt. `tick` Code `9361888cbc22e65697dc1f72252a24f18a9e8953f59f77d4aa6086986cdebd38` @152–297 exige self vivo, target não nulo, scratch, distância<4, animationTick==8 ou 15; delta self += (-sin(yaw*.017453292f)*.02f,0,cos(yaw*.017453292f)*.02f); AMCompat.knockback alvo strength .4000000059604645 e razões target-self X/Z; hurt(mobAttack(self),ATTACK_DAMAGE base float), bool ignorado. Nenhuma LOS explícita no ramo. Não tratar duas janelas como um golpe garantido.
`hurt` Code `d71060c29b7faba09a42759a46908f885986348601a95786847e013190da9a24`: Animal.hurt aceito → cooldown=100+nextInt(5), aplica a self e Emu da classe em AABB.inflate(15,7.5,15); filhote com nextInt(2)==0 pode receber flag emuAttackedDirectly se self.lastHurtByMob não nulo e cooldown10+nextInt(30) se flag. Self também recebe flag e cooldown curto sob lastHurtByMob não nulo. Faltam atributos, gates de targeting, lifecycle e eventual evasão de projéteis; não extrapolar código de Emu Leggings para entidade.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Nenhum hook mutador homologado, nenhum QA físico, sem certificado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Não duplicar dano, impulso, estado, evento ou recompensa do provider. Nenhuma API/hook mutador foi homologada.

## Complemento residual
bakeAttributes HP20, speed .3499999940395355, ataque3; canAttack exige !baby e Animal.canAttack aceito. tick @4–297 é servidor (corrige limite de lado histórico): revengeCooldown>0 decrementa, cooldown<=0 e lastHurtByMob presente e !emuAttackedDirectly limpa lastHurtByMob e zera cooldown. registerGoals inclui goal de ataque speed1.3, pânico1.5 e HurtByTargetGoal interno prioridade1; AMConfig.emuTargetSkeletons condiciona registro dos alvos AbstractSkeleton e Pillager. travel speed=float(atributo efetivo)*(.15f se peck_ground/puzzled senão1)*(.2f se lava senão1), delega Animal.travel. Adulto vivo servidor decrementa EggLayTime, ao chegar <=0 tenta spawnAtLocation EMU_EGG, reseta 6000+nextInt(6000); NBT Variant/EggLayTime, não salva revengeCooldown/emuAttackedDirectly próprios. Não duplicar ovo, dano ou impulso; não inferir evasão de projéteis pelo equipamento. Falta corpo do HurtByTargetGoal interno e goals próprios de combate/pânico para fechar retaliação, PARTIAL.

Evidência complementar: [CI 48467767046](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046) SUCCESS, HEAD `5eee8ec5e95042f76df5fd12dfaa0ac31203bcce`; [artifact 16364700707](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046/artifacts/16364700707), ZIP SHA-256 `228e86c33eaa7afa2ffb06d129a59025b11d77a3d3c01547cb7a5353fbb05c38`, JSON SHA-256 `4e65fe9ef3fb3b7e54d7f64f52278ef2377e26da7285ad6a71b2996364b772ba`. Hashes recalculados e fingerprint publisher 2.1.13 conferido. Grupo `residual_twelve_contracts`, reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
