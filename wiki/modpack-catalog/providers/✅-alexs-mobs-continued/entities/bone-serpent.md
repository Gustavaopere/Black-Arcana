# Bone Serpent

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:bone_serpent` @49–60 / bootstrap196; EntityBoneSerpent SHA-256 `0c5263570aea07805e6fde29627a3b4d1ffb17892b7cc307c902d8cc0a39e9e8`.

## Contrato observado — salto ofensivo e partes
`tick` Code `6ebd3ae2a60461d1eddba8413083e784f3ed4dfe69a4ed68973b9bcc66cfbe79`: servidor, child nulo → 7+nextInt(8)=7–14 partes, construtor parent/.9f/180/0, setParent/bodyIndex, primeiro UUID child, setInitialPartPos, última tail=true; addFreshEntity bool ignorado. Partes são componentes da raiz, não novos objetos. Consulta de Straddleboard a cada cooldown 100+nextInt(150), AABB.inflate(100,15,100), STRADDLEBOARD_FRIENDLY; não duplicar Serpentfriend já catalogado.
`BoneSerpentAIMeleeJump` SHA `f7e0a78d24e1426f3c15dee828a96cddc044eee05c03c14e199f9d988f1805f3`; `start()V` Code `0006a2e4ffed32ebb7a8dc5b92c9fdd7c52807239da36fde1c158f8`: distância horizontal quadrada<150 → delta adicional (0.09*dx*clamp(abs(dx),0,1), float(1+nextFloat*.8f), 0.09*dz*clamp(abs(dz),0,1)), sem substituir delta anterior; para navegação e cooldown 64+nextInt(32), 64–95 ticks. Caso contrário moveTo target speed1. `tick()V` Code `0e78ab2995570648488d75eb73cf8efb9e790c6327a4327dd1b632177dfc602e`: distância<3 e attack cooldown<=0 → AMCompat.doHurtTarget(Mob,Entity) bool ignorado, cooldown20.
## Limite N2
Faltam atributos, condições completas de canUse/canContinue, alvo, líquido e persistência, forwarding das partes e lifecycle de cooldown. Dano host-owned; não presumir bypass de defesa, nem debitar mana/XP. Raiz mecânica independente por salto e multipart.

## Evidência e interoperabilidade
[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, [artifact 16363207583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451/artifacts/16363207583), ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, interoperability-followup.json SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint exato; grupo `remaining_fauna_triage`, reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Possíveis pontos observáveis são decisões e parâmetros documentados; nenhuma API/hook homologado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Sem certificado no ledger.
