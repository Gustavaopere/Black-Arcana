# Warped Toad

**Estado:** ⚠️ PARTIAL — raiz funcional independente observada, contrato N2 ainda não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:warped_toad` @423–434 bootstrap218; EntityWarpedToad SHA-256 `ded8cdc581982283cb992f91e0b753c96cfb059950402aa3b5ed89f458d2e850`.

## Língua, captura e dano

tick()V Code `5c87692c25e71d05273258ea4c9a4824e45330acd9a1de37c5cd9393ddcfa53b` @354–737: target não nulo, attackProgress>0. Se tongueOut orienta cabeça para posição/olhos alvo via atan2, yaw=degrees(atan2(dz,dx))−90, pitch=−degrees(atan2(dy,sqrt(float(dx²+dz²)))); não aplica dano nesse ramo. Se língua recolhendo, alvo CrimsonMosquito recebe setShrink(true), pitch próprio0. r=attackProgress*.2f*1.2f*(tongueLength−tongueLength*.4f), a=bodyYaw*.017453292f; offsetX=r*sin(π+a), offsetZ=r*cos(a). Seta delta alvo=(self.x+offsetX−target.x, self.eyeHeight−target.bbHeight+self.y−target.y, self.z+offsetZ−target.z). Quando attackProgress==.5f solicita mobAttack(self), amount=ATTACK_DAMAGE efetivo float, ou Float.MAX_VALUE para CrimsonMosquito; ignora hurt. Não é kill garantido, nem teleporte; trecho não tem guarda servidor explícita. Servidor attackProgress==5f e flag de língua no início do tick → setTongueOut(false), attackProgress=4f; fora de tongueOut decai .5f quando positivo. Falta produtor de tongueLength e alvo, condições de disparo, reset/limites, configuração de atributos e NBT. mobInteract Code `c7200eeddf3cd8f7c08112bdad89341d18eefd245152aea215851ed45789d8ae` contém tame, cura e comando; tame+tag WARPED_TOAD_FOODSTUFFS e HP<max → usePlayerItem, heal5, EAT/som; não confundir custo de cura com custo de ataque. Não duplicar shrink do mosquito, efeito de captura nem dar imunidade a outros alvos. Pontos observáveis: tongueOut/length, attackProgress, alvo e dano.

## Evidência, fronteiras e pendências

CI [48456100814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48456100814) SUCCESS no HEAD `e8838d0ec170e315e3ad1b144489b44d059e0172`; artifact 16359387618 ZIP SHA-256 `25cf3757100b83483e5c9a9870145a0181d0fcab6d94615421bc13db99151846`, interoperability-followup.json SHA-256 `0c557b48f8df78b7913b52df9f31db14d5c8b4c078d7889a0a408920ab07004c`. ZIP/JSON recalculados e digest Actions confrontado; fingerprint publisher confere. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD indicado, bounded_candidate_triage e registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
