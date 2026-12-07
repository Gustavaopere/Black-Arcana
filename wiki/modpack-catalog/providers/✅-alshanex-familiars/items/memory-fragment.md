# Memory Fragment

**✅ Contrato técnico estático certificado — Alshanex 5.1.**

## Identidade

`alshanex_familiars:memory_fragment`, ItemRegistry.<clinit> @551; stack 16; UNCOMMON; binding direto @554 para construtor ()V. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md), identidade física instalada não verificada.

## Ativação e comportamento

use inicia uso, verifica ServerLevel @13–16 e procura estrutura pela tag AFStructureTags.MEMORY_FRAGMENT_LOCATED com posição do player, parâmetro de busca 100 e boolean false @27–37. Se não localizada, retorna consume(stack), sem consumo explícito. Se localizada, cria MemoryFragmentEntity em X/Z do player e Y=getY(0,5), signalTo(pos) @53–76, emite PROJECTILE_SHOOT, solicita addFreshEntity (retorno descartado), trigger USED_ENDER_EYE para ServerPlayer, som, consume(1,player), awardStat e swing. Duração de uso=0. Sem dano comprovado. Trajetória, ciclo de vida e tag de estruturas comprovados abaixo; aquisição ainda exige localizar o produtor. A ação de localização é distinta do uso como ingrediente do Familiar Spellbook.

## Localizadores e autoridade

- `net/alshanex/alshanex_familiars/item/MemoryFragment.<init>()V` — class SHA-256 `b08315a68cb4d6a739594eb7b5ee87772fc628a41c858a7b349f6c3b153d28f4`; code SHA-256 `38d058ebcbcead58844c28e3afb7e30ef74ca7b612fa21303084fd8a18d47310`; offsets 5, 8, 10, 13, 16, 19.
- `net/alshanex/alshanex_familiars/item/MemoryFragment.getUseDuration(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/entity/LivingEntity;)I` — class SHA-256 `b08315a68cb4d6a739594eb7b5ee87772fc628a41c858a7b349f6c3b153d28f4`; code SHA-256 `42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e`; offsets 0.
- `net/alshanex/alshanex_familiars/item/MemoryFragment.use(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder;` — class SHA-256 `b08315a68cb4d6a739594eb7b5ee87772fc628a41c858a7b349f6c3b153d28f4`; code SHA-256 `ce94e6d9cc472b7aea393b44ec092c1be4c88bcdf9f0f19a7393bf3ee66db598`; offsets 2, 9, 13, 16, 20, 27, 31, 34, 36, 37, 44, 53, 57, 60, 64, 67, 76, 80, 85, 89, 92, 98, 101, 103, 106, 110, 115, 122, 126, 129, 134, 136, 138, 146, 150, 154, 157, 160, 163, 166, 171, 173, 177, 181, 184, 189, 190, 195, 201.

[Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Não há hook homologado; NO_MUTATION; physical_qa=NOT_TESTED; provider_universe_closed=false. Manter parcial até fechar a cadeia causal material.

## Trajetória e descarte — 5.1

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. `data/alshanex_familiars/tags/worldgen/structure/memory_fragment_located.json` SHA-256 `f9c8a800810bb8b22ce0957256d9d5c02c5f24ad7b67c6c4d3e43cdc3f5f415f` contém origin_island. Não interpretar o parâmetro 100 da busca como raio euclidiano de 100 blocos.

`net/alshanex/alshanex_familiars/entity/misc/MemoryFragmentEntity.signalTo(Lnet/minecraft/core/BlockPos;)V` code SHA-256 `a0db83817b15b19d5ce19382eaa0ce8f500badc45b1e0648d4ceb68cbd5c3570`: se distância horizontal d>12, tx=x+12(dx/d), tz=z+12(dz/d), ty=y+8; caso contrário usa coordenadas do bloco; life=0. `tick()V`, hash `358247d4cb49476e712094374d827df03f9c4664c7999f3bdc1cc4b7c9861873`: servidor ajusta velocidade horizontal pela interpolação 0,0025; se d<1 aplica 0,8 às componentes de velocidade horizontal escalar e vertical; aproxima velocidade vertical de +1 ou −1 conforme altura por fator 0,014999999664723873. @451 atualiza posição, @456–470 incrementa life, descarta @493 quando life>80 (81 ticks processados desde reset), sem drop nesse caminho. Cliente atualiza setPosRaw e partículas. isAttackable=false. readAdditionalSaveData/addAdditionalSaveData vazios, ambos hash `149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d`; não assumir persistência de tx/ty/tz/life. A documentação oficial descreve Crystal Berry como origem; falta localizar consumidor de alimentação no publisher 5.1. Não certificar aquisição por suposição.

## Produtor localizado — replay 47891099803

`AbstractSpellCastingPet.mobInteract(Player,InteractionHand)InteractionResult` (`3cd6bfacdca443920480297d3d693d23483a6f959810b001ff9e19a60ad3edf7`) ramo servidor/owner @283–310, após integração de consumível PASS: @369 BERRY, @380 shrink(1), @386 ModTags.FRAGMENTS, @389 registry.getTag, @394/402/414 bindings lambda$mobInteract$3,$4,$5, Optional.map/or/map e fallback ItemStack.EMPTY, @459–462 ItemEntity/addFreshEntity sem conferir retorno. Consulta tags familiarslib:crystal_berry e familiarslib:fragments. [Crystal Berry](crystal-berry.md). Falta fechar conteúdo stock e funções de seleção/fallback; não afirmar drop garantido. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135).

## Fechamento da aquisição — replay 47897813014

Tags stock e lambdas do produtor seladas em [Crystal Berry](crystal-berry.md): FRAGMENTS contém alshanex_familiars:memory_fragment (required=false, replace=false), SHA-256 28aece4d788d1e86756ca51ac5c46a522d4e109a752678c1845f4fc0cce392ea. Produtor seleciona primeira entrada, não sorteia, cria stack count 1 e solicita addFreshEntity na posição do familiar; não garante entrega se tags alteradas/ausentes/vazias ou spawn rejeitado. Localização, trajetória e descarte demonstrados acima. Integração: observar consumo e resultado de busca/spawn, não conceder crédito por mera tentativa. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251) (saída ALSHANEX_51_NEXT/RESOURCE/REFERENCE/EVENT_METADATA). Contrato estático concluído no escopo stock.
