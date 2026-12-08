# Spectre

**Estado:** ⚠️ PARTIAL — raiz mecânica observada, contrato N2 ainda não certificado.

## Identidade e versão

Publisher Alex's Mobs Continued 2.1.13, Minecraft 1.21.1, NeoForge, mod ID alexsmobs, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registro `alexsmobs:spectre`, @627–638, bootstrap #230. Classe EntitySpectre SHA-256 `7f898ee6e087228ab5c08e9538cc1e6ee48aaae42edeccbbb3ad1bd8ac090b05`.

## Comportamento, parâmetros, targeting, custos e estado

**Mecânica:** tração do detentor de leash e redução de queda. tick()V Code a7d41c2f78b4a86e9e87e4073ad28b2fe95279b237a89355308f7a40d4c53eb0 seta noPhysics=true, resolve getLeashHolder; se não nulo e não LeashFenceKnotEntity, d=distanceTo(holder). Se d>10, para cada eixo u=(spectreCoord−holderCoord)/d, soma copySign(.4*u²,u) ao delta do holder. Zera fallDistance do holder mesmo se d<=10; se deltaY<0 multiplica por .699999988079071 (X/Z1). Se shift, dropLeash(true,true). amTickLeash(F)V ce43b95bddc9ac6d62a48ccb7983ec2ef7fdc9d73eee8edd0f36b3549d99a56d: distância parâmetro>30, fórmula simétrica u=(holderCoord−spectreCoord)/d e adiciona copySign(.4*u²,u) ao Spectre; se próprio ou holder morto, dropLeash(true,true). Não há side guard nesses corpos; sem prova de dano ou queda efetivamente cancelados. Não cria custo/mana por tick, targeting é detentor de leash, não necessariamente Player/owner. Falta handleLeashAtDistance e dispatch real de amTickLeash, aquisição/limites de leash e persistência nativa. Boundary candidato tração e fallDistance, sem aplicar impulso duplicado.

## Validação e integração

[CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053) SUCCESS no HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`, ambos recalculados. Grupos candidate_gameplay_roots e registry_census; reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Modlist sibling main d1de8f878c48240b12764cde34a7679d51fa5cbc registra #21 2.1.13; sem inspeção física atual. Autoridade permanece do provider, `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`. Não adicionar ao ledger N2 antes do fechamento material; objeto amplo, não nova magia estrita.

## Complemento causal — 08/12/2026

`handleLeashAtDistance(Entity,F)Z` 6db941fd1cdad58db489bfcf6944858ba4362488dca5f2de7c0994956cd3def6: se holder passenger ou LeashFenceKnotEntity retorna true sem chamar amTickLeash; senão chama amTickLeash(distance) e retorna false. `causeFallDamage(FF)Z` 42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e retorna false; `checkFallDamage` 149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d vazio, ambos relativos ao Spectre, não ao holder. registerGoals bd5435eda5db28b2b298e20bc0cc24efbbc485b438c6053e55b9c891cffd936d: TemptHeartGoal priority1 SOUL_HEART speed1, FlyGoal2. Classe herda Animal; nenhuma declaração própria canBeLeashed, mobInteract, save/read. Restam gate host de aquisição e dispatch de leash; não confundir retorno do callback com resultado genérico de rompimento.

**Proveniência:** CI [47973045177](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47973045177) SUCCESS, artifact 16128994328, publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, ZIP `db2c2e2e7c7aa8aa1c44e42e503477dfe525c5a0e095be374e4771cd62a1ed7e`, interoperability-followup.json `05e84d3767c660ad809e7284fc25de4f91f83ce4561028a42e1ceb67f8538378`, hashes recalculados. Grupos candidate_gameplay_followup, candidate_gameplay_roots e residual_contracts; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output`. Estado PARTIAL preservado, `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`.

## Complemento residual — 08/12/2026

Host SHA-exato artifact 16133419696: Mob declara getLeashData, setLeashData, canBeLeashed, dropLeash e leashTooFarBehaviour, e descriptor de Leashable$LeashData demonstra fronteira da interface. Code de canBeLeashed 0f67a57dec4e06a20cb8078fa6826213779978c7b10dc6b21a6230c5fb02e70c; checkAndHandleImportantInteractions bdf46c05e7490d08073365f10df5f7f1061b1cb56d6a3d711e500239cc284f1a. Apenas declarações nesse artefato, não inferir corpo/dispatch. Próxima extração limitada a Leashable, Mob e chamada de tick; PARTIAL.

**Evidência complementar:** CI 47979244081 SUCCESS, HEAD 593a909ac2d3853bf9cedc5625c3e9d227db4683, artifact 16133531857, ZIP SHA-256 4725cc2a8ff1b664a5361ad3144bda95793d19f8ff1dc98671cab60472c00817, interoperability-followup.json SHA-256 e7983acfb3a3b1c8049fc7ceae1e4bb2ce51a40b321dfe837e66d69cd97a4fb8; host 16133419696 ZIP 8b83878320bdd7011496f7126e73babdf0dfc9965df7eafd22df53f22a03efcf / JSON 3ea9889b02153465df1545d440f98e754274f0396ec31f050b624d211badbb1f. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED; sem novos certificados neste complemento.
