# Mantis Shrimp

**Estado:** ⚠️ PARTIAL — raiz mecânica observada, contrato N2 ainda não certificado.

## Identidade e versão

Publisher Alex's Mobs Continued 2.1.13, Minecraft 1.21.1, NeoForge, mod ID alexsmobs, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registro `alexsmobs:mantis_shrimp`, @695–706, bootstrap #234. Classe EntityMantisShrimp SHA-256 `cb4268776f9c1455da502a5afced888d105c2decd0074054a64d5652fa449500`.

## Comportamento, parâmetros, targeting, custos e estado

**Mecânica:** golpe específico e funções de trabalho da criatura. registerGoals Code 1f160888a000c3fa120cf3fce39dd287be8e813fd8553265c8bc753692de3ed6 @5/21 instancia MantisShrimpAIFryRice e MantisShrimpAIBreakBlocks, além de goals de ataque, dono e água; presença de goal não prova efeito. doHurtTarget(Entity)Z Code 969070117e31fa54b21dfa58602720a97e0064e16df628d8f8bc14c4b07c39ce chama punch()V, não o hurt genérico diretamente. tick()V 6fc3f1dc6c6c680fe571c4806fad5b52fcab569d3b22a18c40754356435c703d contém fronteiras setAirSupply, moistureAttackTime, setCommand, hurt(dryOut), LEVITATION e setDeltaMovement; não confundir dano de secura com punch. mobInteract 94b8856cbfa0e96941c98d2aeeb5844fc61c025b7e825c66647a33183c8131d4 contém fishFeedings, heal/health checks, shrink, command_3. Save/read ba27393a5654945c69c41453132b47c25ac6252cb61124589443a665f30c27f0 / 7ab5db88c6853e7c2a41ae5abe465815db12dbb700c99218d3d979e0ec2fe89f: MantisShrimpSitting, Command, Moisture, Variant. Necessário fechar punch/aiStep, custos, dano/targeting, condições e efeitos de block break/fry rice; se raízes independentes comprovadas, separar sem duplicar mecânica de entidade. Boundary candidato punch, trabalho e command.

## Validação e integração

[CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053) SUCCESS no HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`, ambos recalculados. Grupos candidate_gameplay_roots e registry_census; reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Modlist sibling main d1de8f878c48240b12764cde34a7679d51fa5cbc registra #21 2.1.13; sem inspeção física atual. Autoridade permanece do provider, `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`. Não adicionar ao ledger N2 antes do fechamento material; objeto amplo, não nova magia estrita.
