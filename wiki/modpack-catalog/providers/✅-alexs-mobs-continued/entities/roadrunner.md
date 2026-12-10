# Roadrunner

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registry `alexsmobs:roadrunner` @32–43 / bootstrap195; classe SHA-256 `2d2fba2b60fc13b0c9dc390a5472c0814f5eb62c002816892a045065d4e7e0c1`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Alteração de velocidade base por modo Meep e ataque com contador sincronizado. `tick()V` Code `5778ca8be78634a9bdb9aca79c246bc97c6359659f64f7f9eeae372b1ea10b20` @4–62: isMeep && !hasMeepSpeed escreve MOVEMENT_SPEED base1d e flag true; !isMeep && hasMeepSpeed restaura .44999998807907104d e flag false. Sem guarda de lado nesse trecho; não confundir base com valor efetivo ou aplicar multiplicador repetido. Cliente, Meep, onGround, !waterOrBubble, delta²>.03 gera partículas CAMPFIRE_COSY_SMOKE, não dano. `doHurtTarget(Entity)Z` Code `e4ae49bf390965e7e94435e877e669ecaa0fa3878d863f7c18e50a840a765ef4` escreve ATTACK_TICK=5 e retorna true sem hurt; consumidor de ataque e definição de isMeep precisam de coleta. Sem custo próprio no tick. Restam gate de Meep, efeitos reais do contador/ataque, atributos, seleção, sincronização e persistência; não presumir hit nem eficácia do modo.

## Evidência e limites de interoperabilidade

[CI 48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350) SUCCESS, HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, JSON SHA-256 `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage` e registry_census; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Pontos observáveis não equivalem a hooks homologados. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
