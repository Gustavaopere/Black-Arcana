# Fly

**Estado:** ⚠️ PARTIAL — conversão Nether comprovada; helpers e config a fechar.

## Identidade e versão

Alex's Mobs Continued 2.1.13, NeoForge 1.21.1. Registro `alexsmobs:fly` em AMEntityRegistry.<clinit> Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7 @117–128, bootstrap #200. EntityFly class SHA 797e455e5082fc915b7c7f42882238499d43f81ba6504d7731f7f497f39c7b9e.

## Comportamento, targeting, parâmetros, custos e estado

EntityFly.tick()V Code db2bb98dbfce169c0051771c62d8f30b2553a629c7bd8d76696e7b122dbef667: isInNether e AMConfig.flyTransformation habilitado → setNoDespawn(true), conversionTime++ e se >300, obtém CRIMSON_MOSQUITO, cria entidade, copyPosition, finalizeSpawn no ServerLevel com MobSpawnType.CONVERSION, solicita addFreshEntity (retorno ignorado), onSpawnFromFly e remove(DISCARD) da mosca. Sem reset explícito de conversionTime no ramo contrário nesse corpo. A conversão não é cast de jogador e não atribui mana/owner/custo de item. Save/read adicionais (7be56dead7e0f8e4b6a5655cbbcf1a312f02c1262965af7af70022b0530fb36d / 3e832494418c7801fe7f6c791c6fb9307a3bdf61e610e63cf5d51508ff8e9b3c) preservam NoFlyDespawn por boolean, não conversionTime. Boundary observável: gate de dimensão/config, contador, pedido de criação e remoção. Falta corpo isInNether, onSpawnFromFly, defaults efetivos e vínculo de factory; não homologar sucesso de spawn, side authority integral ou perk mutadora.

## Evidência e fronteira de validação

Publisher 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. [CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053), HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`; ambos recalculados. Grupos candidate_gameplay_roots e registry_census. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Modlist do sibling main `d1de8f878c48240b12764cde34a7679d51fa5cbc` indica #21 2.1.13; fingerprint histórico físico 2.3.0 não equivale a inspeção atual. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`.
