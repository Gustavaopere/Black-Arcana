# Devils Hole Pupfish

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Registry `alexsmobs:devils_hole_pupfish` em AMEntityRegistry.<clinit> @1613–1624, bootstrap288, Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`; classe SHA-256 `69e766c382af955efc28741dc622a994d1cc9ddff7cf9f5fb1ec43728e6e11de`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Raiz de recompensa de alimentação e criação: `getFoodLoot(EntityDevilsHolePupfish)List` Code `4d57f3ee22e6bed8b2d1402b711f18b1729fc9bb26e7179cceeddfe2c18fd28a` resolve PUPFISH_REWARD por AMCompat.lootTable, constrói LootParams ServerLevel com THIS_ENTITY=this e PIGLIN_BARTER, retorna getRandomItems; argumento não usado nesse corpo. `spawnBabiesWith` Code `11839c6b727b9bb63b7b658592b62c3dd9e539aa552b49df786856fa2136268f` cria uma entidade DEVILS_HOLE_PUPFISH via AMCompat.create, copyPosition(this), escala .65f+nextFloat*.35f, babyAge=-24000, solicita addFreshEntity (bool ignorado), argumento não usado. `tick` Code `af502f7be6fb92ba3d7df7f334a9c6eb1f7b9708d42d0f22afbdfe0fc0bd2e92` decrementa chaseCooldown positivo, progride feedProgress quando feedingTime>0, incrementa babyAge se isBaby, lê FEEDING_POS opcional e condiciona orientação/efeito ao feedingTime. `mobInteract` Code `27aabe93f389a2182dc2131f71a9209e86f0fa8c11abc89a7b60743239c98313` delega bucket/super. Loot resource data/alexsmobs/loot_table/gameplay/pupfish_reward.json e tag pupfish_eatables presentes no censo (não presumir conteúdos). Restam callers/AI de alimentação e acasalamento, gatilho de settlement e loot exato, custo/cooldown, attributes/estado/bucket/NBT e targeting do bloco e parceiro.

## Evidência e integração

CI [48680423449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48680423449) SUCCESS, HEAD `11dce62daffdcdb210a1906dcee08f57b0ecacd6`, [artifact 16471829135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48680423449/artifacts/16471829135), ZIP SHA-256 `902199bc41f758d148fda6eee137dfc68565cb6f65db63d5fabb84654a8b8eb4`, JSON SHA-256 `fcbd1ba70b7b758633398515c22613d773b73c19a6bc1c23435cd6edbf291dd9`, grupo remaining_pickup_and_disposition. Ambos hashes recalculados e fingerprint 2.1.13 conferido. Reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Host artifact 16472351598, ZIP `ac0326c3b66a22abffc22dd6d0859ac0287c6d3c46a01798a2c3e0691657e157`, JSON `b2908f63eef7b84c586f2d9c32212cbbd3db4722592ebbdcd8775154a9a08625` idêntico ao JSON host anterior.

PARTIAL; NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Provider/host controlam os efeitos e settlement; não reexecutar consumo, criação ou dano. Sem certificado novo nesta ficha. Universo integral aberto.
