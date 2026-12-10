# Toucan

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registry `alexsmobs:toucan` @1290–1301 / bootstrap269; classe SHA-256 `71e7b4f8b78c678d0779c06090e53e3eb9fc6744308e97cb34894a97ed3d19c2`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Transformação de alimento em estado de sapling e alimentação especial. `mobInteract(Player,InteractionHand)InteractionResult` Code `bdc9a9ae9a2ab8b60d265ae53a71948f25afe933b5db560e7e6b71f188ecc343`: após Animal.mobInteract, getSaplingFor(stack)!=null, saplingTime<=0, mão vazia → peck, cópia count1 à mão, usePlayerItem, SUCCESS; não presumir novo débito fora do helper. `tick()V` Code `eee3c6724d7da858eb8e1549685554acfc0daf58e4869f5fe5c04939815ab554` @334–511: mão não vazia heldItemTime++, >10 e canTargetItem → zera timer, heal4, evento EAT/som, spawn crafting remainder se houver; tag TOUCAN_GOLDEN_FOODS seta goldenTime12000, senão tag TOUCAN_ENCHANTED_GOLDEN_FOODS seta goldenTime=-1 e enchanted=true. Atribui getSaplingFor(stack) a sapling state, eatItemEffect e shrink1. Mão vazia zera contador. @20–47 servidor decrementa goldenTime positivo, não decrementa -1. `peckBlockEffect()V` Code `aff361c596e6891a20f29399d4139e5352e3a2fd8012d3dd53c8d7ff38154e33`: cliente, bloco sob entidade não ar e fluido vazio, gera partículas; não demonstra plantio. Atribuição de sapling state é produção de estado, não prova de alteração física de bloco. Não afirmar bônus golden ou encantado sem consumidor. Lacunas: mapping getSaplingFor, goal/consumidor de sapling e golden/enchanted, aquisição, tempo, tags e NBT. Sem mana/XP próprio observado; evitar duplicar consumo e heal. PARTIAL.

## Evidência e limites de interoperabilidade

[CI 48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350) SUCCESS, HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, JSON SHA-256 `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage` e registry_census; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Pontos observáveis não equivalem a hooks homologados. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
