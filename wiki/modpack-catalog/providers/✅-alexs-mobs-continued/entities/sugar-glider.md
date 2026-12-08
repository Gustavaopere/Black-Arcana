# Sugar Glider

**Estado:** ⚠️ PARTIAL — raiz mecânica observada, contrato N2 ainda não certificado.

## Identidade e versão

Publisher Alex's Mobs Continued 2.1.13, Minecraft 1.21.1, NeoForge, mod ID alexsmobs, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registro `alexsmobs:sugar_glider`, @1766–1777, bootstrap #297. Classe EntitySugarGlider SHA-256 `e3adefdeca1b4afb08b7aec7f300cb0b2301e978bf29fa48c5fc5fe864990a4c`.

## Comportamento, parâmetros, targeting, custos e estado

**Mecânica:** montaria de cabeça concede Slow Falling. rideTick()V Code 8ad024c4ff3d968e0960ed2dbae4fd71d9db6b62a6fadf46213ca71e76d750b2: passageiro com vehicle morto → clearGrantedSlowFalling(vehicle), stopRiding. Caso tame, vehicle LivingEntity e isOwnedBy(vehicle), zera delta próprio, tick(); se ainda passageiro e vehicle Player, solicita addEffect(MobEffectInstance(SLOW_FALLING,100,0,true,false)), retorno descartado. Ajusta rotações e posição X/Z do player, Y=max(playerY+bbHeight+.1,playerY). Se vehicle morto ou rideCooldown==0 e shift, clearGrantedSlowFalling e removeVehicle. Caso não tame/owner, delega super. Sem side guard no corpo; não afirmar aplicação física aceita. mobInteract 847188cb19c05222302a81cddaa8b44763beceb490dde78780c7ea6d1a82c0f3 contém rideCooldown e command. Save/read bf2c9a7413b25753d07e8c411a4f688df5334b4dd273095624569d827513c0c5 / 1b2ba1c79018ba062cd3ce3c34c997f01d568d13ea3a2534cae0efbbb412808c: AttachFace, SugarGliderCommand, SugarGliderSitting. Sem mana/consumo por buff renovado; efeito é vanilla mas fonte renovadora é mecânica independente. Falta clearGrantedSlowFalling/stopRiding, condições exatas de montagem e obtenção do tame, side/owner lifecycle. Não assumir remoção seletiva de buffs de outros providers.

## Validação e integração

[CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053) SUCCESS no HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`, ambos recalculados. Grupos candidate_gameplay_roots e registry_census; reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Modlist sibling main d1de8f878c48240b12764cde34a7679d51fa5cbc registra #21 2.1.13; sem inspeção física atual. Autoridade permanece do provider, `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`. Não adicionar ao ledger N2 antes do fechamento material; objeto amplo, não nova magia estrita.
