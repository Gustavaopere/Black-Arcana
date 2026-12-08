# Spectre

**Estado:** ⚠️ PARTIAL — raiz mecânica observada, contrato N2 ainda não certificado.

## Identidade e versão

Publisher Alex's Mobs Continued 2.1.13, Minecraft 1.21.1, NeoForge, mod ID alexsmobs, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registro `alexsmobs:spectre`, @627–638, bootstrap #230. Classe EntitySpectre SHA-256 `7f898ee6e087228ab5c08e9538cc1e6ee48aaae42edeccbbb3ad1bd8ac090b05`.

## Comportamento, parâmetros, targeting, custos e estado

**Mecânica:** tração do detentor de leash e redução de queda. tick()V Code a7d41c2f78b4a86e9e87e4073ad28b2fe95279b237a89355308f7a40d4c53eb0 seta noPhysics=true, resolve getLeashHolder; se não nulo e não LeashFenceKnotEntity, d=distanceTo(holder). Se d>10, para cada eixo u=(spectreCoord−holderCoord)/d, soma copySign(.4*u²,u) ao delta do holder. Zera fallDistance do holder mesmo se d<=10; se deltaY<0 multiplica por .699999988079071 (X/Z1). Se shift, dropLeash(true,true). amTickLeash(F)V ce43b95bddc9ac6d62a48ccb7983ec2ef7fdc9d73eee8edd0f36b3549d99a56d: distância parâmetro>30, fórmula simétrica u=(holderCoord−spectreCoord)/d e adiciona copySign(.4*u²,u) ao Spectre; se próprio ou holder morto, dropLeash(true,true). Não há side guard nesses corpos; sem prova de dano ou queda efetivamente cancelados. Não cria custo/mana por tick, targeting é detentor de leash, não necessariamente Player/owner. Falta handleLeashAtDistance e dispatch real de amTickLeash, aquisição/limites de leash e persistência nativa. Boundary candidato tração e fallDistance, sem aplicar impulso duplicado.

## Validação e integração

[CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053) SUCCESS no HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`, ambos recalculados. Grupos candidate_gameplay_roots e registry_census; reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Modlist sibling main d1de8f878c48240b12764cde34a7679d51fa5cbc registra #21 2.1.13; sem inspeção física atual. Autoridade permanece do provider, `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`. Não adicionar ao ledger N2 antes do fechamento material; objeto amplo, não nova magia estrita.
