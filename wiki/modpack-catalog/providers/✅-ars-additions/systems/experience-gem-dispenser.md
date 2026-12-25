# Experience Gem Dispenser

## 1. Identidade e proveniência

Adaptação provider-owned do comportamento de dispenser dos itens host `ars_nouveau:experience_gem` e `ars_nouveau:greater_experience_gem`; não há novo resource ID de item, novo spell ou XP Jar. Ars Additions 21.3.0, Minecraft 1.21.1 / NeoForge / Java 21; `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 histórico `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 publisher `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`. [Proveniência oficial da tag e limites](../RELEASE-PROVENANCE-21.3.0.md). Fonte fixada `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`. Contrato estático certificado no ledger.

## 2. Ativação e causalidade

[ArsAdditions.post(FMLLoadCompleteEvent)](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/ArsAdditions.java) chama enqueueWork e registra DispenserExperienceGemBehavior para ItemsRegistry.EXPERIENCE_GEM e GREATER_EXPERIENCE_GEM. [execute(BlockSource,ItemStack):ItemStack](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/common/util/DispenserExperienceGemBehavior.java) lê FACING, usa DispenserBlock.getDispensePosition, separa 1 unidade via split(1), chama spawnItem(level, itemStack, 6, direction, position) e retorna stack restante. Nenhuma verificação explícita de stack vazio ou sucesso de inserção neste override; chamada é delegada ao dispenser vanilla.

## 3. Efeitos

Cria ExperienceOrb vanilla com valor ExperienceGem.getValue() e tenta world.addFreshEntity. Diferente do uso manual host, não chama ExperienceGem.use ou repairPlayerItems. Não entrega XP diretamente ao jogador nem seleciona recipient; coleta/merge/Mending pertencem ao consumidor vanilla. Sem dano, cura de entidade, mana, Source ou cast.

## 4. Parâmetros e fórmulas

Fonte histórica do host `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157` (gradle.properties mod_version 5.13.1): [ItemsRegistry](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/setup/registry/ItemsRegistry.java) getValue=3 para experience_gem e 12 para greater_experience_gem; [LibItemNames](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/lib/LibItemNames.java) confirma os IDs. [ExperienceGem](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/items/ExperienceGem.java) declara abstract int getValue(). Na saída do dispenser, y reduz 0.125 se eixo Y, senão 0.15625. g=U[0,1)*0.1+0.2; velocidade x/z triangle(step*g,0.0172275*6), y triangle(0.2,0.0172275*6). Custo de uma gem por chamada, sem refund explícito se addFreshEntity falhar. Cadência de redstone do dispenser pertence ao Minecraft; sem cooldown adicional do addon.

## 5. Grafo técnico

FMLLoadCompleteEvent -> enqueueWork -> DispenserBlock.registerBehavior -> DefaultDispenseItemBehavior.execute override -> stack.split(1) -> spawnItem(Level,ItemStack,int,Direction,Position):void -> new ExperienceOrb -> setDeltaMovement -> addFreshEntity. XP Jar permanece contrato separado de conversão de itens e atribuição direta: [XP Jar](xp-jar.md).

## 6. Autoria, estado e persistência

O dispenser e o stack são fonte da operação; orb sem UUID de owner/caster explícito no construtor usado. Consumo no stack original; orb é entidade vanilla. Sem SavedData ou componente addon próprio; sem XP de RPG/Mastery presumido. Não reter estado paralelo.

## 7. Interoperabilidade

Eixos: quantidade/valor de XP, consumo, tentativa de spawn, cadência do dispenser e coleta. Não creditar XP RPG por spawn de orb, não duplicar conversão nem assumir equivalência ao uso manual. Sem hook mutador homologado.

## 8. Validação

[Conferência do JAR 21.3.0 e do host Ars Nouveau 5.14.0](../HOST-GLYPH-IDS-EXACT-5.14.0.md). `ArsAdditions.lambda$post$1` @0–23 registra os dois comportamentos. `execute` @22 separa uma unidade. Em 5.14.0 `ItemsRegistry$8/$9.getValue` devolvem 3/12. `spawnItem` lê o valor @78 e descarta o retorno de inserção @177–180. Medir origem do orb, sobra da pilha e coleta separadamente.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
