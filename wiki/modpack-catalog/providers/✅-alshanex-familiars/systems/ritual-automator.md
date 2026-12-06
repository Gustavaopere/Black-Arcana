# Ritual Automator

**⚠️ Contrato técnico parcial — Alshanex 5.1; coleta e limpeza demonstradas, agendamento e settlement não fechados.**

## 1. Identidade e proveniência

Bloco de automação de rituais. Classe `net.alshanex.alshanex_familiars.block.entity.RitualAutomatorBlockEntity`. O publisher 5.1 contém também `RitualAutomatorBlock`, receita `data/alshanex_familiars/recipe/ritual_automator.json` e loot table de bloco correspondente. [Inventário CI](../EXACT-5.1-DISCOVERY-ROSTER.md). Minecraft 1.21.1 / NeoForge / Java 21; CurseForge 1171602/9681347, 27.068.800 bytes, SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e`, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Identidade física instalada não demonstrada.

## 2. Ativação e condições

A wiki do desenvolvedor descreve automação com Archmage. Na prova binária 5.1, a coleta compara o item central com o resultado declarado por item e componentes; consulta `RitualAutomatorQueue.isTargeted` antes da alteração do núcleo e da transferência. A limpeza também consulta o ingrediente central por `Ingredient.test`. A nova prova 5.1 identifica a atribuição ao bloco, a fila do núcleo e o settlement de transferência. `assignFamiliar(ServerPlayer,UUID)Z` exige canUse, obtém snapshot pelo roster e verifica isArchmageSnapshot @48–57; desinvoca se entidade presente (@80–95), moveToHouse no SavedData com dimensão/posição (@99–118), remove do roster e registra owner, ownerName, assignedFamiliarId e snapshot (@128–186), marca mudança e sincroniza. `unassignFamiliar(ServerPlayer)Z` exige isOwner e capacidade de tame no roster (@28–50), moveToCarried e limpa atribuição/sincroniza (@81–125). `canUse(Player)Z` permite owner nulo ou UUID igual; `isOwner(ServerPlayer)Z` exige UUID não nulo e igual. A autorização do handler de rede (incluindo distância/menu) continua pendente.

## 3. Efeitos

A receita de duplicação de Identity Vessel monta saída com componente de tipo/cores copiado da fonte. O molde de resultado chega vazio à comparação da coleta; uma saída com componente diferente pode falhar nessa comparação. O teste de ingrediente da limpeza não equivale ao predicate de montagem. Não declarar perda, duplicação ou travamento reproduzidos. [Ficha](../rituals/duplicate-identity-vessel.md) · [Prova compartilhada](../EXACT-5.1-RITUAL-ALTAR.md).

## 4. Parâmetros e fórmulas

Os 100 ticks do altar manual não demonstram a cadência do Automator 5.1. `tick(Level,BlockPos,BlockState)V` @2 processa voo; cliente segue clientTick, servidor atualiza portal e consulta validateAssignment a cada 100 unidades de gameTime. Exige familiar atribuído; contador cooldown positivo decrementa e retorna; recarrega 10 ao consultar (@47–67), portanto uma consulta a cada 11 ticks processados enquanto elegível. Exige recipe ID, lista de voo vazia, core válido, pelo menos quatro pedestais e capability de item handler no bloco abaixo (@71–194). `findCore()V` procura caixa X/Z ±10, Y ±5 e seleciona a menor distSqr estrita, não a primeira posição encontrada. `runTurn` registra/prune na fila, consulta titular do turno, resolve receita, chama coleta/limpeza, calcula necessidades, consulta inventários da equipe e canSupplyAll; abastecimento depende da permissão da fila e da receita selecionada. Quantidades, composição completa do gate de supply, tempo de voo e condições de avanço de turno ainda precisam de prova causal. Não é uma magia adicional; targeting e custo dependem de blocos, fila, itens e autorização, não mana presumida.

## 5. Grafo técnico

Class SHA-256 `ea05bdd583926ba15e5fea0fb256c7168ccc3a8fba77307e490047b8d718f998`.

- `performCollection(Lnet/alshanex/alshanex_familiars/block/entity/RitualCorePedestalEntity;Lnet/alshanex/alshanex_familiars/recipe_types/RitualRecipeType;Lnet/alshanex/alshanex_familiars/util/rituals/RitualAutomatorQueue;)Z`: @17 resultado, @20 comparação item/componentes, @23 ramo de falha, @35 isTargeted, @45 setHeldItem, @71 spawnFlyingItem.
- `performCleanup(Lnet/alshanex/alshanex_familiars/block/entity/RitualCorePedestalEntity;Ljava/util/List;Lnet/alshanex/alshanex_familiars/recipe_types/RitualRecipeType;Lnet/alshanex/alshanex_familiars/util/rituals/RitualAutomatorQueue;Z)Z`: @17–20 resultado/comparador, @27–32 centralItem/Ingredient.test, @47 ramo, @67 tryReclaim.

Métodos no [selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json). Classes `network/ServerboundAssignAutomatorFamiliarPacket` e `network/ServerboundSetAutomatorRecipePacket` presentes; validações de dono/distância não inferidas.

## 6. Estado e autoria

`completeFlight(FlyingItem)V` @1–12 remete retrieval ao armazenamento/drop; supply só insere em estátua ou núcleo com slot vazio (@33–100), registra supplier (@114), caso falhe retorna ao armazenamento/drop (@126). `returnToStorageOrDrop(ItemStack)V` tenta insertItemStacked com simulate=false no inventário abaixo (@12–37); se houver resto ou capability ausente solicita drop em worldPosition Y+1 (@79/116). `processFlyingItems(Level)V` avança o relógio, chama completeFlight apenas no ramo servidor e remove chegados. `saveAdditional` registra RecipeId, FlyingItems via FlyingItem.save, PortalState, PortalTicks, Owner, OwnerName, AssignedFamiliar; `loadAdditional` reconstrói lista e campos e lê FamiliarSnapshot se presente. O núcleo serializa AutomatorQueue; persistência dos campos internos do FlyingItem e validação de owner/removal ainda não fechadas. Autoria de entrega não implica Mastery por jogador. A classe do Automator 4.0.3 tem hash diferente (`9d18980a7544a86d26c252048d343ceda123673021a64e59c825bfc239a9db76`) e os descritores mudaram; não transferir cadência, distâncias ou fallback de drop históricos. [Histórico](../EXACT-4.0.3-ARCHMAGE-RITUAL.md).

## 7. Interoperabilidade

Separar seleção, abastecimento, relógio do altar, saída, coleta e entrega. Não contar transferências como casts, nem premiar Mastery duas vezes. Segurança e autorização pertencem ao provider/host.

## 8. Validação e pendências

Reprodução: `python3 docs/qa/alshanex_51_ritual_altar.py --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify`, pins no dossiê. O selo preserva `ritual_automator=NOT_CERTIFIED`. A descoberta 5.1 do primeiro HEAD deste PR passou em CI, sem reabrir os 19 rituais. A segunda prova [run 47588758355](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588758355/job/145889922915) fechou assign/tick/busca/settlement e parte do NBT. [Âncoras](../EXACT-5.1-EQUIPMENT-CONSUMERS.md#ritual-automator). Próximo: pacotes de seleção/assign e seus gates, fila, computeNeeds/performSupply, FlyingItem e temporizadores. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
