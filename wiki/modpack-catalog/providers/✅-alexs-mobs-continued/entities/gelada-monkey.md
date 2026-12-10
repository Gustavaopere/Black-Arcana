# Gelada Monkey

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:gelada_monkey` @1443–1454 / bootstrap278; EntityGeladaMonkey SHA-256 `58f90f29244a6d165c664898711fc712c77211b55e79c27331de2e4d9ea93a57`.

## Contrato causal observado e lacunas

`attackAnimation` Code `deec15be2fa1c85a316d14afd0b96bad7b4dd65f08fd9a9bd2e81e63ed26278f` escolhe SWIPE_L/R por nextBoolean; doHurtTarget inicia se NO_ANIMATION e retorna true sem dano. `tick` Code `b3d82ce40af94efacdc4e7f99b97f895c48c4dd9225af4752d3c102fb41da12c` @227–408: target não nulo, swipe L/R tick7, LOS e d<heightSelf+heightTarget+1 → AMCompat.knockback .4000000059604645 com target-self X/Z; dano ATTACK_DAMAGE base float. Se self e alvo Gelada são leaders, seta target do outro=self, copia leaderFightTime e amount=0; mesmo assim chama hurt(mobAttack(self),amount), bool ignorado. Não equivale a imunidade garantida.
`hurt` Code `7638c332ef5dcc643e33a43070c1d6a5e009da669805fe488ea69eb7e3406203`: Animal.hurt aceito e atacante Gelada → revengeCooldown recebe100+nextInt(5) e imediatamente10+nextInt(30), valor final10–39. `resetAttackAI` Code `71ec4b47549d9c6e9c2e75bb00d88b3eca07bdac67f86f199fe80b9ddc3f4554` leaderFightTime=-500-nextInt(2000), limpa target e lastHurtByMob, stop de goals não nulos. Faltam atributos, leader selection, lifecycle de objetivos, speed e interação/land clearing, persistência.

## Evidência, limites de integração e validação

[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, artifact 16363207583, ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, JSON SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage`; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Nenhum hook mutador homologado, nenhum QA físico, sem certificado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
Não duplicar dano, impulso, estado, evento ou recompensa do provider. Nenhuma API/hook mutador foi homologada.

## Complemento causal — liderança, estado e velocidade
`bakeAttributes` Code `40e71d87bfbab2e72ccd0cfbc4d11183d0986bcb4644cd2259372e5329865837`: HP18, ataque4, speed .25. Tick @409–561 servidor: target vivo → aggro=true; self leader e alvo Gelada leader → leaderFightTime++, antes de10, nextInt(5)==0 e NO_ANIMATION inicia CHEST; max(tempos dos dois)>=250 → resetAttackAI nos dois. Sem alvo vivo aggro=false; contador negativo incrementa. @561–631 aggro && !hasSpedUp → hasSpedUp/sprint true, base speed .3100000023841858; !aggro && hasSpedUp → flags false e base speed .25; não multiplicador/restauração de valor externo. clearGrassTime positivo decrementa, negativo incrementa. Não assumir que mudança de base preserva outro modificador. Lacuna: gates de seleção de líder/goal, clear grass e grooming ainda não demonstrados no corpo dos goals; coleta focal em curso.

Evidência complementar: [CI 48467767046](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046), artifact 16364700707, grupo `residual_twelve_contracts` (ZIP/JSON SHA-256 já registrado nas fichas do lote). NO_MUTATION / PARTIAL. Sem promoção de certificado.
