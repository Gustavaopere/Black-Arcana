# Fly

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

Alex's Mobs Continued 2.1.13, NeoForge 1.21.1. Registro `alexsmobs:fly` em AMEntityRegistry.<clinit> Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7 @117–128, bootstrap #200. EntityFly class SHA 797e455e5082fc915b7c7f42882238499d43f81ba6504d7731f7f497f39c7b9e.

## Comportamento, targeting, parâmetros, custos e estado

EntityFly.tick()V Code db2bb98dbfce169c0051771c62d8f30b2553a629c7bd8d76696e7b122dbef667: isInNether e AMConfig.flyTransformation habilitado → setNoDespawn(true), conversionTime++ e se >300, obtém CRIMSON_MOSQUITO, cria entidade, copyPosition, finalizeSpawn no ServerLevel com MobSpawnType.CONVERSION, solicita addFreshEntity (retorno ignorado), onSpawnFromFly e remove(DISCARD) da mosca. Sem reset explícito de conversionTime no ramo contrário nesse corpo. A conversão não é cast de jogador e não atribui mana/owner/custo de item. Save/read adicionais (7be56dead7e0f8e4b6a5655cbbcf1a312f02c1262965af7af70022b0530fb36d / 3e832494418c7801fe7f6c791c6fb9307a3bdf61e610e63cf5d51508ff8e9b3c) preservam NoFlyDespawn por boolean, não conversionTime. Boundary observável: gate de dimensão/config, contador, pedido de criação e remoção. Falta corpo isInNether, onSpawnFromFly, defaults efetivos e vínculo de factory; não homologar sucesso de spawn, side authority integral ou perk mutadora.

## Evidência e fronteira de validação

Publisher 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. [CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053), HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`; ambos recalculados. Grupos candidate_gameplay_roots e registry_census. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Modlist do sibling main `d1de8f878c48240b12764cde34a7679d51fa5cbc` indica #21 2.1.13; fingerprint histórico físico 2.3.0 não equivale a inspeção atual. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`.

## Fechamento causal N2 — 08/12/2026

As lacunas históricas anteriores deste recorte foram resolvidas pelas evidências abaixo; gates físicos permanecem separados.

- **identity:** alexsmobs:fly AMEntityRegistry.<clinit> @117–128; saída alexsmobs:crimson_mosquito @202–213; EntityFly e EntityCrimsonMosquito, registro e casts concretos comprovados.
- **behavior:** EntityFly.tick()V Code db2bb98dbfce169c0051771c62d8f30b2553a629c7bd8d76696e7b122dbef667 @46–168: isInNether, config, setNoDespawn(true), incrementa, se >300 cria mosquito, copyPosition, finalizeSpawn CONVERSION só !client, addFreshEntity retorno descartado, onSpawnFromFly e remove(DISCARDED). Nenhuma guarda de lado abrangendo todas as chamadas.
- **parameters:** isInNether()Z Code 25e458070765e68c8e31b60d6e2b711a76ba8e7ca8381e54795b30a51cab1317 exige Level.NETHER por identidade e !isNoAi. conversionTime inicia 0 no construtor e dispara na 301ª chamada elegível, não precisa ser consecutiva (sem reset no ramo falso). CommonConfig flyTransformation default true @470–482; AMConfig.bake @3720–3735 copia BooleanValue; valor efetivo não inferido.
- **targeting:** A própria EntityFly; posição copiada para entidade criada, não jogador/caster nem raio de busca. onSpawnFromFly()V Code 6a837ec0ab2d04a4acc5f7599404bdccdf7d2a31f853e831d295ec7df6183312 seta prevMosquitoScale=.2f, shrink=false, mosquitoScale=.2f, fromFly=true; quatro partículas, sem efeito de status ou dano explícito.
- **costs:** Sem mana, cooldown do player, item, XP ou charges; conversão substitui a entidade original mediante pedidos não transacionais de spawn/removal. NoFlyDespawn persistido em NBT; conversionTime não salvo nas rotinas adicionais e inicia 0 na construção.
- **integration:** Boundary dimensão/config, contador, solicitação de spawn, estado do mosquito e descarte; não inferir spawn aceito nem duplicar conversão. Comportamento subsequente do mosquito independente. NO_MUTATION.

EntityFly.<init> Code e43d711627d6cc8c9f4e0f3de979e732cf4de4398cac45741279bc710e520568 inicializa contador 0. CommonConfig.<init> Code d755b2b14f83001d4d4dd78fb8f9a313898d8915daaa1e568a42e530846e4cf8 e AMConfig.bake Code b89468d06d8df2a9b46a400a2d51e6999bea76170216f03fcaf4d8f15b096066 confirmam default e leitura. A factory genérica do host permanece fronteira de criação; o registro, cast e corpo da entidade produzida bastam para este escopo de conversão.

**Validação:** CI 47973045177 SUCCESS no HEAD f855efaf5daa46dc718434d707e0dc36e65ebcbd; artifact 16128994328 ZIP SHA-256 db2c2e2e7c7aa8aa1c44e42e503477dfe525c5a0e095be374e4771cd62a1ed7e / interoperability-followup.json 05e84d3767c660ad809e7284fc25de4f91f83ce4561028a42e1ceb67f8538378; host 16129412078 ZIP 1f55714aa8a5e71ee453c99d8377b136ab0670d7d3a00c34a42e1d737b6609f7 / host-followup.json 3ea9889b02153465df1545d440f98e754274f0396ec31f050b624d211badbb1f. Hashes recalculados. Reproduzir docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output no HEAD indicado. Modlist sibling main d22d60a2fde0d3535769e8797bf95d12edd1ff9f reconfirma #21 2.1.13 e #001 NeoForge 21.1.250. Sem nova inspeção física.
