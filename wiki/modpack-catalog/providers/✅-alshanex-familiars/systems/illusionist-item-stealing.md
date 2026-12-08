# Illusionist Item Stealing

**⚠️ contrato técnico estático certificado — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `IllusionistPetEntity.registerGoals()V`, class SHA-256 `203cf5a066ebbb3c95eccc2d5ce1f7607e13dbdb9e36d8d583d325d5ea4f0c2e`, code SHA-256 `47b78521ac070fcb4560c422f929baa05b962fa730cee1bba6b7734b72f64222`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@29–44 registra FamiliarGoals$StealItemsWhenNotWatchedGoal(AbstractSpellCastingPet,double) com argumento 3,0, prioridade 3. Independente do DecoyGoal prioridade 2. Sem prova de unidade do double, alvo, inventário, cooldown, chance, aquisição ou destinação; o consumidor pertence à FamiliarsLib 2.1 e precisa de replay. Não supor furto sempre bem-sucedido.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.

## Consumidor localizado — replay 47891099803

FamiliarsLib 2.1 FamiliarGoals$StealItemsWhenNotWatchedGoal: construtor `995481e1143b8d57d7275a7a27f495c7eb9d8bead8b200cf1264e699d3d334d5` grava searchRadius=3 e STEALING_DURATION=20; flags MOVE/LOOK. canUse()Z `01c2a00af520c58488d74327ae6d9a99187cf7135f5f21ee8e781b00124d715e`: movimento habilitado e não imóvel, ItemEntity na AABB do pet inflada 3, isDesirableItem (vivo, stack.is(ModTags.ILLUSIONIST_STEALS), hash `88b769b065de22bf90b07a015a8e62d1041c9e7364868a116bbcd35146c0127c`), ninguém observando, mínimo por distanceToSqr. isAnyPlayerWatching `2b0956c82280a059593cc86e652253f0ce292dd89d4b73d08c82d2c7e4758601`: Player vivo não espectador na AABB ±16 em cada eixo; isInPlayerFieldOfView `d5a420bb0ce15428f171709337acc8205ea768a47e76290e337ca511b1c0815b`: vetor de visão normalizado e vetor olhos→pet, distância²<4 considera observado, caso contrário dot>−0,1 e hasLineOfSight. start zera contador; canContinueToUse exige alvo vivo, ninguém observando e contador<20. tick `9fb8f0353782fc6faa8b511b5e3b4abddd7b1b766df058983d91954d8e7e9ee1` olha alvo, incrementa; >=20 toca ITEM_PICKUP, descarta ItemEntity e limpa alvo. Não insere stack em inventário; é descarte nativo de entidade de item. stop limpa alvo e zera. Sem custo/cooldown explícito, 20 chamadas tick do goal. Tag identificada como familiarslib:illusionist_steals; conteúdo stock pendente. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135).

## Fechamento da tag stock — replay 47897813014

FamiliarsLib 2.1, data/familiarslib/tags/item/illusionist_steals.json, SHA-256 ff179c5323b3e5c65a67e1ce118119841de3555e324875c52737ba87d6eb1318, replace=false, values minecraft:gold_nugget e minecraft:emerald. A seleção nativa limita-se a ItemEntity elegível por tag; datapacks podem expandir o conjunto. A cadeia já demonstrada não credita stack a jogador/familiar: descarta entidade de item inteira quando completa o goal. Pontos candidatos: filtro de tag, seleção, contador e descarte; não implementar coleta ou atribuição de ganho. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251) (saída ALSHANEX_51_NEXT/RESOURCE/REFERENCE/EVENT_METADATA). Contrato estático concluído; execução física não testada.
