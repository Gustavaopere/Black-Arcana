# Raccoon

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registry `alexsmobs:raccoon` @474–485 / bootstrap221; classe SHA-256 `740d4dcd3aa57254a631287efcc71c109ed6007e76a301c30874a93febd335c5`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Lavagem e domesticação por item, independentes do bonding já documentado em Blue Jay. `RaccoonAIWash` SHA `e8302ddb5b4fb2d08ba827393f3ab862b1e5a2998d565dd46f8c1fee22ff4f78`; tick Code (ver método no artifact citado abaixo): calcula d² ao centro de waterPos; d²>2 e washing limpa flag; d²<=1 orienta yaw/head/body ao centro X/Z, para navegação, seta washing, WashPos e lookForWaterBeforeEatingTimer=0. A cada 10 washTime emite BLOCK_ACTIVATE/som, incrementa contador; washTime>100 ou (holdingSugar e >20) chama stop, se não sugar chama onEatItem, depois postWashItem(mainHandItem), solicita crafting remainder se houver, shrink1 do stack. Fora de d²<=1 moveTo waterPos speed1.2. `EntityRaccoon.postWashItem(ItemStack)V` Code `c12e1746692379d4aa2b7bf87ab3e7f29aa79962fba0fc25ff4a5b40e6ffcce5`: RACCOON_TAMEABLES, eggThrowerUUID!=null, !tame e nextFloat<.3 → AMCompat.setTame(true), setOwnerUUID, trigger TAME_ANIMAL se Player resolvido é ServerPlayer, evento7; falha evento6. O consumo ocorre no produtor, não reexecutar postWashItem nem shrink; sem mana/XP próprio. Restam aquisição do item e autoria eggThrowerUUID, canUse/continue/stop e seleção da água, atributos, outras interações materiais, tags e persistência.

## Evidência e limites de interoperabilidade

[CI 48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350) SUCCESS, HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, JSON SHA-256 `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage` e registry_census; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Pontos observáveis não equivalem a hooks homologados. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
