# Hammerhead Shark

## Identidade e evidência

ID `alexsmobs:hammerhead_shark`; AMEntityRegistry.<clinit> @270–281, bootstrap 209; Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7. EntityHammerheadShark SHA-256 9363f4c93b5c271a65656ce251760c1e312418560b102fc47514d1d3d9babd1d.

Publisher 2.1.13, Minecraft 1.21.1/NeoForge, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes; SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd; SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; não alegar fingerprint local. Evidência 48654038711 SUCCESS no HEAD b7859ed211aab6dae4c7210ecf72f6f7fc224faa, [artifact 16461571566](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48654038711/artifacts/16461571566), ZIP SHA-256 617c1cef78f229a65d7305b82162cd6d0dc718a7504b5efb3aea0318e2d8f4cb, JSON SHA-256 880ec3593c0cb3e60e57b40e1f31e5b2e254ed7b7434dc157c283aa7214f1ada; grupo recent_fauna_consumers, registry_census e resources. Complemento 48629656350 SUCCESS, HEAD ddda2a5f978fd5f0d05dc4f5b401a932e4a339da, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5, JSON SHA-256 e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f; grupo remaining_fauna_triage. Digests recalculados. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output nos respectivos HEADs.

## Contrato técnico observado

**Comportamento:** CirclePreyGoal (classe interna SHA-256 ed5c14d2e5eb07152ff7d100bfd697c6d56b0093432ec0cb6f7547b72b2be611). canUse/canContinueToUse Code 88521e068b1951479808f0f823aec64eed72c7eaed6eb5b42124f6e500e97931 exige alvo não nulo. start/stop reinicializam ciclo; duração máxima 360+nextInt(80), raio 5+nextFloat()*5, sentido sorteado. tick Code ca5e25f2650c28c1c239979de5c08df5fb7ee917ce98158b82205d5640600fb2: antes do limite e distância <=25 incrementa circlingTime, navega à posição circular válida a 0.6; fora dessa distância aproxima a 0.8. Após limite aproxima a 1.5, distância <2 solicita AMCompat.doHurtTarget, ignora retorno; nextFloat()<0.3 solicita spawn de SHARK_TOOTH (um item), independente da aceitação do dano, e reinicializa ciclo. getSharkCirclePos Code a9aa165f1cbfee7bb09c8442b02b028d85271ab093a4bb4624509d45534ec283: ângulo ±circlingTime*0.017453292, x/z do alvo +0.5 + raio*sin/cos, Y do tubarão; só aceita posição cujo fluido pertence a WATER.
**Targeting:** registerGoals Code f8a37b538797dfdbd7bcd57af65dfa2667dc43b50274d2cdb1ba20858a436ff9 prioridade 1 CirclePreyGoal; HurtByTargetGoal prioridade 1; LivingEntity com INJURED_PREDICATE e Squid (intervalos 50), MimicOctopus (80) prioridade 2, AbstractSchoolingFish (70) prioridade 3. Evita Guardian a 8. Não inferir filtro de ferimento pelo nome.
**Lacunas:** atributos/dano efetivo, INJURED_PREDICATE, AMCompat.doHurtTarget e criação efetiva do item; confirmar estado/persistência. Sem débito autônomo comprovado.

## Interoperabilidade

Provider mantém autoridade sobre execução, estado, custos, targeting e settlement. Pontos conceituais são parâmetros observáveis; não constituem hooks homologados. NO_MUTATION / fail-closed. Sem duplicar efeitos, consumo, dano ou spawn.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
