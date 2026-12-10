# Seagull

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registry `alexsmobs:seagull` @1188–1199 / bootstrap263; classe SHA-256 `0894cead9c6cf69aab9ba18f4c82369b43998e79b7da2011134da935946ef30b`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Roubo de inventário de jogador, raiz própria. `SeagullAIStealFromPlayers` SHA `1c62f96685a32f53736babe5370263b6d912b0482acc15f3aec1539d51d3679e`; `getFoodItemFrom(Player)ItemStack` Code `5488b92c2bba7f107d6247f6d29a0eb7f5d0ad2913691007206c3d659acc4401`: varre slots0–8; AMCompat.isEdible e !isBlacklisted → lista de stacks; vazia EMPTY; tamanho1 índice0; tamanho>1 nextInt(size−1), último candidato nunca escolhido nesse ramo. `tick()V` Code `63c2c1efc3b193e8dbd4493750c41c81503b6e8a6fdaaaaead31b4329dff563e`: seta flying, moveControl alvo x,eyeY,z speed1.2000000476837158, d<2 e mão vazia, hasFoods(target), stack selecionado !empty: copia stack, shrink1 do original, cópia count1, peck, seta main hand, fleeTime60, stealCooldown1500+nextInt(1500)=1500–2999; trigger SEAGULL_STEAL se ServerPlayer. Sem custo adicional visível; preserve débito único. Se sem comida/stack vazia stop. FleeTime>0 resolve getBlockInViewAway(target.position,4), se vetor não nulo voa speed1.2 e recalcula se d²<5; decrementa fleeTime. Não presumir gate de creative/blacklist até fechar predicados. Há também goal SeagullAIRevealTreasure; restam seleção, custo/efeito de revelação, canUse/continue/stop, NBT e tags/config. Não reexecutar roubo nem inventar garantia de loot.

## Evidência e limites de interoperabilidade

[CI 48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350) SUCCESS, HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, JSON SHA-256 `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage` e registry_census; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Pontos observáveis não equivalem a hooks homologados. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
