# Contrato do altar manual de Alshanex’s Familiars 5.1

A evidência cobre o caminho da receita declarada até a pilha de saída no núcleo manual, incluindo geometria, custo, duração, partículas e persistência. Os offsets abaixo são posições de instrução JVM no publisher 5.1. As fichas de Archmage, Dragon Warrior e Druid acompanham a saída tipada até a tentativa de eclosão. A ficha de Duplicate Identity Vessel acompanha a cópia do componente e seu uso nativo na FamiliarsLib 2.1. [Archmage Shard](rituals/archmage-shard.md) · [Dragon Warrior Shard](rituals/dragon-warrior-shard.md) · [Druid Shard](rituals/druid-shard.md) · [Duplicate Identity Vessel](rituals/duplicate-identity-vessel.md) · [Inventário 5.1](PUBLISHER-5.1-INVENTORY.md)

## Artefatos e reprodução

| Artefato | Bytes | SHA-1 | SHA-256 |
|---|---:|---|---|
| [Alshanex’s Familiars 5.1](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) | 27068800 | `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` | `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2` |
| [Iron’s Spells 3.16.4](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) | 13900016 | `6a3758ab1861176cebe5fb0b3b536a0b3f678213` | `c4db1ace9dc8b7440e53186c1f481d967af23a936abbcca372f6317cd354f9fd` |
| [FamiliarsLib 2.1](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) | 817995 | `01bc16e87f101c609e00c62d232470eb6eea1443` | `473ea6eafbdaa70b56c323667d055d6960cea3336deadf15df8d47e71d6ae10d` |

Execute na raiz com Java 21 e os três JARs indicados. [Sonda](../../../../docs/qa/alshanex_51_ritual_altar.py) · [Manifesto](EXACT-5.1-RITUAL-ALTAR.json)

```bash
python3 docs/qa/alshanex_51_ritual_altar.py \
  --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify
```

## Registro e montagem

- `RecipeRegistry.<clinit> @25–51` registra o tipo e o serializer com o ID `alshanex_familiars:ritual_recipe`. `RitualRecipeType$Serializer.lambda$static$0` lê `central_item` por `Ingredient.CODEC`, `inputs` por lista de `RitualIngredient.CODEC` e `result` por `ItemStack.CODEC @42`. A partícula usa o registry de tipos e o valor padrão ASH. A inicialização do serializer também vincula os codecs de rede de ingredientes, lista, pilha e partícula.
- `RitualIngredient.lambda$static$0 @1–50` lê `ingredient`, `count` com padrão 1 e `consume` com padrão verdadeiro. Os 19 recursos stock têm quatro requisitos periféricos, cada um com contagem declarada 1. As receitas stock exigem os quatro requisitos mesmo quando algum tem `consume=false`.
- `RitualHelper.getSurroundingPedestals @8/16/24/32` consulta quatro estátuas de familiar a dois blocos do núcleo, na mesma altura e nas direções norte, sul, leste e oeste. `isValidRecipe @17–34` exige as quatro estátuas e uma receita correspondente. `findMatchingRecipe @17–87` recolhe cópias das pilhas não vazias, percorre as receitas do tipo, filtra por `matches` e escolhe a primeira aprovada. Nas quatro receitas certificadas, os quatro ingredientes são distintos e podem trocar de posição entre as estátuas. A ordem do array no JSON registra a declaração do recurso.
- `RitualCorePedestal.useItemOn @1–145` processa a troca no servidor, devolve ou solta a pilha anterior, copia a entrada da mão em `@100`, limita a cópia a uma unidade em `@116` e reduz a pilha da mão em uma em `@129`. `RitualCorePedestalEntity.setHeldItem @2–44` aceita a pilha recebida e reinicia contador e flags. O setter também recebe a pilha produzida na conclusão.

## Verificação de ingredientes e consumo

- `RitualRecipeType.matches(Input, Level) @8` testa o ingrediente central. Em `@96–172`, copia as pilhas periféricas e exige que a soma das quantidades observadas seja igual à soma das quantidades pedidas. Em `@312–357`, distribui a quantidade de cada requisito entre as cópias elegíveis usando `Ingredient.test`, o mínimo disponível e `ItemStack.shrink`.
- `RitualHelper.clearItemsFromPedestals @32` consulta novamente a receita. A rotina pula requisitos com `consume=false` em `@143–149`. Para cada requisito consumível, procura um pedestal com a quantidade completa no mesmo stack em `@192–213`. O ramo aprovado limpa a pilha desse pedestal em `@228` e retira o pedestal da busca local em `@254`. A validação aceita alocação entre cópias. O débito procura uma pilha por requisito e limpa essa pilha inteira. As quatro receitas certificam uma unidade de cada um dos quatro itens distintos. Druid exige e conserva a Spore Blossom. Duplicate conserva o vaso preenchido, Arcane Rune e Sculk Catalyst e gasta uma Timeless Slurry. Os casos com quantidades maiores, ingredientes sobrepostos ou pilhas introduzidas por outros setters precisam de prova própria.
- O `matches` também trata os vasos de identidade. Em `@20–54`, um centro com `FAMILIAR_IDENTITY` é rejeitado quando há requisito não consumível que aceita um vessel. Em `@268–302`, um vessel periférico vazio é excluído da alocação para esse requisito. `assemble @4` copia a pilha de resultado e, para a saída Identity Vessel em `@9–21`, transfere o componente do primeiro periférico que o contenha em `@24–83`. Essa regra compõe a saída da duplicação a partir do vaso periférico preenchido na montagem stock. O núcleo substitui o vaso central vazio por uma unidade preenchida.

## Duração, saída e persistência

- `RitualCorePedestalEntity.tick @1–10` separa o tick visual do cliente. No servidor, a receita é revalidada em `@44–55`. A perda de validade zera o contador em `@59–67`. O caminho válido incrementa o contador em `@91–106` e chama `completeRitual @122` no limiar de **100 ticks processados**. Uma troca de validade marca o bloco em `@80`. A 4.0.3 histórica pausava o contador ao perder somente os periféricos. [Altar histórico 4.0.3](EXACT-4.0.3-ARCHMAGE-RITUAL.md)
- `completeRitual @6` pede a saída a `getResultStackForRecipe`, cujo mapeamento chama `RitualRecipeType.assemble`. O núcleo rejeita `ItemStack.EMPTY` em `@24–27`. Quando há resultado, chama a partícula Blastwave do Iron’s em `@87`, com cor de Evocation e escala visual `6,0`, enfileira o evento de bloco da partícula em `@112`, pede o débito periférico em `@117` e põe a pilha completa no núcleo em `@129`. O centro recebe a pilha de saída em lugar do insumo anterior. O método limpa o contador e as flags em `@148–160`.
- Para os ovos tipados, a saída do altar preserva o ID `familiarslib:familiar_egg`, a quantidade e o componente `familiarslib:familiar_type`. O código 4.0.3 reconstruía a saída a partir do item. `triggerEvent` resolve o tipo de partícula no cliente, com fallback ENCHANT, e chama `completionBurst @66`. Efeitos visuais precedem o débito e a instalação da saída no código.
- `writeNBT` e `readNBT` serializam a pilha por `ItemStack.save` e `ItemStack.parseOptional`, `itemInRecipe`, `isValidRitual`, `counter` e `AutomatorQueue`. `setChanged @1/28` marca a entidade de bloco e envia atualização de nível. O incremento normal do contador ocorre sem essa chamada naquele ramo. Salvar, recarregar a região e reiniciar o servidor com um ritual em curso exigem teste em jogo.

## Autoria, integração e alcance da prova

- O núcleo manual valida a receita, altera as pilhas e atualiza o bloco. Sua conclusão opera sobre o nível e o bloco, sem informação do jogador que colocou o insumo.
- `EntityRegistry.<clinit> @30–40` registra `archmage_pet`, `@94–104` registra `druid_pet` e `@219–229` registra `dragon_warrior_pet`. Os vínculos JVM apontam às fábricas de `ArchmagePetEntity`, `DruidPetEntity` e `DragonWarriorPetEntity`. A FamiliarsLib registra `FAMILIAR_TYPE` como componente persistente e sincronizado de ResourceLocation e lê esse tipo via registry de `ENTITY_TYPE` em `FamiliarEggItem.familiarType @1–25`.
- `FamiliarEggItem.useOn @122–197` executa no servidor, grava o UUID do jogador no ovo tipado ao colocá-lo na cama e reduz a pilha em uma unidade. A cama salva `Egg` e `EggPlaced`. O progresso compara o tempo do mundo com o instante de colocação e usa um prazo nominal de 6.000 ticks. A rotina consulta a tentativa a cada 20 ticks processados pela cama.
- `FamiliarEggHatching.tick @198–331` exige dono online no mesmo nível, capacidade de domesticação e menos de dez familiares invocados. `hatchNew @42–163` cria a entidade do tipo esperado, atribui o dono e solicita inserção no mundo. O método descarta o retorno dessa tentativa. Se `tryAddTamedFamiliar @198` retornar falso, o ramo descarta a entidade e recoloca o ovo na cama com prazo já cumprido. Os 100 ticks do altar, a colocação do ovo e o registro do familiar correspondem a etapas distintas.

## Identity Vessel e limite da automação

- `FItemRegistry.<clinit> @78–88` vincula `familiarslib:identity_vessel` a `IdentityVesselItem`. O componente `familiarslib:familiar_identity` tem codec persistente e sincronizado. Os vínculos dos dois codecs apontam aos campos `entityType` e `colors` e ao construtor que copia a lista. São os únicos campos de instância no record.
- `FamiliarIdentityHandler.onEntityInteract` recebe a interação no game bus com prioridade `HIGHEST`. Valida alvo, item e UUID do dono. Em `@106` define o resultado da interação antes dos ramos de alteração que exigem `ServerPlayer`. `extract` grava o tipo e cinco camadas se houver cor definida. `pour` exige o mesmo tipo, aplica ou mistura as cores não negativas e remove o componente. `finish` atualiza os dados do familiar e solicita sincronização e descoberta no compêndio.
- `RitualAutomatorBlockEntity.performCollection @17–23` compara a pilha central com `result()` pelo item e pelos componentes. A saída montada da duplicação carrega a identidade, e o molde declarado chega vazio à comparação. `performCleanup @17–47` também testa o ingrediente central pelo tipo do item. Os dois métodos usam predicados diferentes da seleção da receita, que consulta os componentes do vaso. O selo reproduz essas condições estáticas. A seleção, o agendamento e a entrega do Automator exigem validação própria.

Para a integração com RPG e Enshrouded, os pontos de observação do altar são a correspondência do conjunto de insumos, a transição de validade, o débito de cada pedestal e a pilha final no núcleo. A autoria da eclosão fica com o fluxo do ovo. A fonte, o proprietário e a liquidação de um ritual em automação exigem verificação dos caminhos próprios de turno, abastecimento e coleta.

O contrato é `STATIC_TECHNICAL_CATALOG_ONLY` com `NO_MUTATION`, hooks mutadores `NOT_VERIFIED`, QA físico `NOT_TESTED` e `provider_universe_closed=false`. A cópia instalada, reload, multiplayer, proteção de servidor, interação com o Automator e a aceitação da entidade na eclosão continuam pendentes. [Inventário 5.1](PUBLISHER-5.1-INVENTORY.md)
