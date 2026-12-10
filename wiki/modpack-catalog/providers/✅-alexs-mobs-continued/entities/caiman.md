# Caiman

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:caiman` @1953–1964 / bootstrap308; EntityCaiman SHA-256 `908a0ecff96c19f897db140862305e60995cb46baca0d5ace5705372f9a0e369`.

## Contrato observado — captura e tração
`CaimanAIMelee` SHA `eabf63ed86f7ff78a2002083e97528cb4b35ca372649ef380d805948657cf110`. `canUse` Code `c4dbe9ba25acd4dad1c1b9181c42b01cdc9c9b89cef7bd2835304691c1a4c7a2` exige alvo não nulo vivo. `tick` Code `e98af3b69b5e959dff597acebea5c443c01f11e8f7d27313ead9ee3b71980b4b`: grabTime negativo incrementa; alvo não nulo, d<(widthSelf+widthTarget)/2+2 e grabTime>=0 → a cada grabTime%25==0 hurt(ATTACK_DAMAGE efetivo float), dano drown() se tame (sem self actor nessa factory), mobAttack(self) se selvagem; retorno ignorado. Incrementa grabTime e seta movimento alvo = .6000000238418579*oldDelta + .3499999940395355*normalize(shakePreyPos.x-target.x,0,shakePreyPos.z-target.z); Y sofre amortecimento. heldMobId alvo enquanto capturado, -1 fora. grabTime>getGrabDuration → -10. `getGrabDuration` Code `c07738fb070b370b0c7d6b39855a73f4fd778fe18298090b6b96e4e293d4d85b`: tame && tameAttackFlag?300:2. `stop` Code `f6bb6b123c5a9285d7d1b4809049f2a7228420669d22039d4d948828e244a555`: held=-1, grabTime=0. Fora da captura, d>meia soma de larguras → lookAt olhos e moveTo speed1.2000000476837158.
## Limite N2
Faltam getShakePreyPos, produtores do flag tameAttack, atributos, goals/targeting, ciclo de interação e persistência. Sem mana/XP visível; não transformar tração em hook ou duplicar dano. Diferente do Crocodile: classe, registry e algoritmo próprios.

## Evidência e interoperabilidade
[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, [artifact 16363207583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451/artifacts/16363207583), ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, interoperability-followup.json SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint exato; grupo `remaining_fauna_triage`, reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Possíveis pontos observáveis são decisões e parâmetros documentados; nenhuma API/hook homologado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Sem certificado no ledger.
