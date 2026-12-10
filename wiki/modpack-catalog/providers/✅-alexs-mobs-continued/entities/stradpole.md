# Stradpole — transformação

**Estado:** ⚠️ PARTIAL — transformação por interação própria, N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge/Java21, mod ID alexsmobs. Modlist #021: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Registry `alexsmobs:stradpole`, AMEntityRegistry.<clinit> @814–825 bootstrap241 Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`; EntityStradpole SHA-256 `dbbc4d4b5b213bb29d9507fa36b91eb92182fca3236af24ee37dc4d2b79e23cc`. Independente do [lançamento por Straddler](straddler.md): interação de item própria, mesmo sem ataque em curso.

## Gatilho, custo e liquidação

mobInteract(Player,InteractionHand)InteractionResult Code `5189ee647c9ecb3b6536b3a93fdb1ba3384514e29a414618bd7f4d90cef217c8`, @0–111: item da mão em tag STRADPOLE_GROWABLES → shrink1 salvo player.isCreative; sorteia nextFloat<.45f (probabilidade nominal de 45% por chamada do ramo). Se sorteio favorável cria STRADDLER via AMCompat.create, copia posição; servidor addFreshEntity(new). Só se retorno true solicita remover Stradpole DISCARDED. Sem rollback de shrink no caso de falha/sorteio desfavorável, sem transferência explícita de dono, estado, NBT ou HP nesse trecho, sem finalizeSpawn explícito. Retorna AMCompat.sidedSuccess(isClientSide) em todo ramo, inclusive falha. Sorteio/criação preliminares não estão guardados explicitamente por servidor; não atribuir dupla cobrança nem garantir execução única no pack. Tag publisher `data/alexsmobs/tags/item/stradpole_growables.json` SHA-256 `02a3d0dc7da5fea1c153e0427e4b2e8cc705b693f7ee754c73881c0eba290921` comprovado por censo, conteúdo não retido. Dossiê menciona Crimson Mosquito Larva, não prova que seja o único membro ou tag efetiva.

## Captura em balde e limite

@112–213: LAVA_BUCKET e isAlive → ENTITY_INTERACT, som de coleta, getBucketItemStack, saveToBucketTag, ItemUtils.createFilledResult(held,player,result,false), setItemInHand. Servidor aciona FILLED_BUCKET; discard no fim, sidedSuccess. Fora desses ramos WaterAnimal.mobInteract. Não contar outro cast pelo transporte em balde. Persistência no bucket, tag efetiva e helper create são fronteiras ainda não fechadas para certificar o recorte delimitado. N/A dano/targeting ofensivo da transformação: ela tem a própria entidade interagida como alvo e nenhum dano solicitado; ataque de projétil permanece no Straddler. Pontos observáveis: tag, shrink, sorteio, resultado addFreshEntity e discard. Nenhuma mutação homologada; preservar débito e seleção nativos.

## Evidência e pendências

CI [48436934710](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48436934710) SUCCESS, HEAD `df03cbc1fe2366885e7883843a64ea3871ca3341`; artifact 16351424027 ZIP SHA-256 `8beb99db4c13ab79d25d31478c03b617d47ca5aad80d2ee78477110463b691c4`, JSON SHA-256 `38139b76bded0274783aa7f94a2869b0843de9af0737f69bdea8f428f35e3a64`. Hashes recalculados e digest Actions confrontado; publisher 2.1.13. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` nesse HEAD, grupo newly_observed_roots / registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. PARTIAL até conteúdo da tag, fronteiras de criação/retorno pertinentes e estado do bucket; nenhum teste físico declarado.
