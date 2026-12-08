# Cosmaw

**Estado:** ⚠️ PARTIAL — raiz mecânica observada, contrato N2 ainda não certificado.

## Identidade e versão

Publisher Alex's Mobs Continued 2.1.13, Minecraft 1.21.1, NeoForge, mod ID alexsmobs, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registro `alexsmobs:cosmaw`, @1273–1284, bootstrap #268. Classe EntityCosmaw SHA-256 `8401e9a31be089806e77f9d200445ba9f71edeb9adca3627765217d47739ce29`.

## Comportamento, parâmetros, targeting, custos e estado

**Mecânica:** resgate/transporte de dono, não simplesmente ataque genérico. registerGoals()V Code 7594643a58b67cfbacd104c56c1eaa7367d16a99595658fbb7a74e318551be62 @77 instancia EntityCosmaw$AIPickupOwner (goal registrado junto de AIAttack, FlyingAIFollowOwner, SitWhenOrderedToGoal). positionRider(Entity,Entity.MoveFunction)V 2f45239ba8d1a96414692c1b3c071c588135f25a7079218ba04d92a454d08bc6 calcula posição de passageiro e chama Entity.setPos; não prova seleção ou sucesso de resgate. tick 8f15c3d51cea9a2f93a0eb1a594e0aecdf8351f1f592c26b1d291274256e1344 contém ataque nativo separado a getTarget, hurt com mobAttack(this) e atributo ATTACK_DAMAGE (@310–329), retorno não garante dano. mobInteract 20c1cfa1927a54699fb6319079b7267f02f915c95775cb35db1be1fe9e808218 contém canTargetItem, shrink e ciclo de command. Save/read 78c8ab74a4838547033a4087063da6f29bd58cfa0f1279b27995ad45c640a373 / 743828fd13c76da3112d500ba180f664c95bf7c4ea861c2a52482a1f87caaa12 guardam CosmawSitting e Command. Custo, alcance, condição de queda/void, posição de resgate, relação de dono/passageiro, AI e lifecycle ainda não certificados. Boundary candidato AIPickupOwner/positionRider; coletar corpo do goal e dispatch antes de concluir. Não afirmar imunidade a void.

## Validação e integração

[CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053) SUCCESS no HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`, ambos recalculados. Grupos candidate_gameplay_roots e registry_census; reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Modlist sibling main d1de8f878c48240b12764cde34a7679d51fa5cbc registra #21 2.1.13; sem inspeção física atual. Autoridade permanece do provider, `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`. Não adicionar ao ledger N2 antes do fechamento material; objeto amplo, não nova magia estrita.
