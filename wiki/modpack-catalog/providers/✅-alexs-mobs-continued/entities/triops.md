# Triops

## Identidade e evidência

ID `alexsmobs:triops`; AMEntityRegistry.<clinit> @1970–1981, bootstrap 309; Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7. EntityTriops SHA-256 f08373641911cc1b2b05836324847b7818a62ca77b483fb143b14dcd5a2a6121.

Publisher 2.1.13, Minecraft 1.21.1/NeoForge, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes; SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd; SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; não alegar fingerprint local. Evidência 48654038711 SUCCESS no HEAD b7859ed211aab6dae4c7210ecf72f6f7fc224faa, [artifact 16461571566](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48654038711/artifacts/16461571566), ZIP SHA-256 617c1cef78f229a65d7305b82162cd6d0dc718a7504b5efb3aea0318e2d8f4cb, JSON SHA-256 880ec3593c0cb3e60e57b40e1f31e5b2e254ed7b7434dc157c283aa7214f1ada; grupo recent_fauna_consumers, registry_census e resources. Complemento 48629656350 SUCCESS, HEAD ddda2a5f978fd5f0d05dc4f5b401a932e4a339da, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5, JSON SHA-256 e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f; grupo remaining_fauna_triage. Digests recalculados. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output nos respectivos HEADs.

## Contrato técnico observado

**Raiz independente:** alimentação e estado de reprodução customizado com BreedGoal e LayEggGoal, não simples reprodução vanilla. bakeAttributes Code 68b4cca79368db453ed8d85055dee4c2335b9e827254114a044efbbe1d0b71ca: MAX_HEALTH=4, MOVEMENT_SPEED=0.25. registerGoals Code d783694c9a4e981e2f039e80f460280de853602774a217140be94526417ab904: BreedGoal prioridade 0, LayEggGoal prioridade 1, CreatureAITargetItems(false,10) target prioridade 1.
**Alimentação/custo:** canTargetItem Code 4c36f11df2c5f28726751a22f83da2d6f8587bf9a03f6fa6149f0ae8c4f4d16c exige TRIOPS_BREEDABLES ou MOSQUITO_LARVA e !fedCarrot. Tag item/triops_breedables.json (SHA-256 e1826e5a053ace20163909126a8329b4150af704f1f0ffaafc8dbef2c6da4701) minecraft:carrot e #c:crops/carrot; resolução de tag em runtime não comprovada. mobInteract Code a41359d400c65101a7cd0b856c00898f63a95485708f6cfae73c64b3f02647a5: após super sem consumesAction e filtro válido, shrink(1) salvo instabuild, evento EAT, heal(5), se stack ainda corresponde a BREEDABLES seta fedCarrot; evento 67 só no servidor com cooldown=0. Caso contrário delega Bucketable.bucketMobPickup. onGetItem Code d0b8179d43420b8963e8fd3f2fa312145d94827709154843665d56804c091378: exige edible e FoodProperties !=null, heal(5), no servidor cooldown=0 e !fedCarrot seta fedCarrot e evento 67. Consumo de ItemEntity pertence ao goal, não duplicar.
**Estado:** isSearchingForMate Code 51ed73c4fab16a413c44e6fe7e6aaae57c38afdc9ffdc81265221a5876b1379c: alive, inWaterOrBubble, fedCarrot, breedCooldown<=0; tick Code e6f6885a726f40c8fc184a760d0160629a34c05c3bf99eac875b1f8036ebfd98 @125–142 decrementa cooldown positivo. Loot table blocks/triops_eggs.json SHA-256 119036b36f2b3a45f64740bbd778861ff0d6fbf89b480cc733b85a3092fe50c0 declara um item alexsmobs:triops_eggs por roll.
**Lacunas:** corpo BreedGoal/LayEggGoal, consumidor de ovos/hatch, settlement de pickup, duração do cooldown e persistência. Não afirmar postura/número de filhotes até comprovar.

## Interoperabilidade

Provider mantém autoridade sobre execução, estado, custos, targeting e settlement. Pontos conceituais são parâmetros observáveis; não constituem hooks homologados. NO_MUTATION / fail-closed. Sem duplicar efeitos, consumo, dano ou spawn.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
