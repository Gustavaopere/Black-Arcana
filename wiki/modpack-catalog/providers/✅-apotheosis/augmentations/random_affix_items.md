# Random Affix Items — Augmentation

**✅ Contrato técnico estático — fonte da versão exata, sem nova paridade binária comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

[JSON stock da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_augments/random_affix_items.json), blob Git `e15c4d2cc4751c4d6be172ae66d6b07555ae9287`, idêntico ao histórico. JAR físico previamente observado: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0, Placebo 9.9.4. Chance stock 0,12 e condições Monster, exclusão SPAWNER/TRIAL_SPAWNER permanecem. ApothMobEvents, Augmentation e EntityModifier não mudaram; Invader pode substituir o spawn antes da augmentation. O fallback de curseBossItems no Invader não modifica a chance própria da augmentation. O pool de afixos pode mudar. [Dossiê diferencial](../GEMS-DIMENSIONAL-RARITIES-8.9.0.md). Os parâmetros e a cadeia abaixo são a prova histórica reutilizada, sujeita às ressalvas atuais acima; não constituem nova leitura binária. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e proveniência

Apotheosis 8.8.0, modid apotheosis; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. JAR `Apotheosis-1.21.1-8.8.0.jar`, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, [modlist física declarada #030](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Fonte fixada `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. Sem nova leitura física ou equivalência binária comprovada. Registry dinâmico `apothic_augments` (AugmentRegistry), ID `apotheosis:random_affix_items`, codec `apotheosis:augment`, modifier `apotheosis:random_affix_item`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_augments/random_affix_items.json), blob `e15c4d2cc4751c4d6be172ae66d6b07555ae9287`. [AugmentationProvider](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/data/AugmentationProvider.java) gera apenas essa entrada stock. Comportamento: pode equipar um mob com item afixado gerado pelo pipeline nativo.

## Ativação e targeting

[ApothMobEvents.finalizeMobSpawns(FinalizeSpawnEvent):void](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/ApothMobEvents.java) prioridade LOW; retorna se cancelado ou spawn cancelado, requer jogador mais próximo sem limite de distância explícito (-1), cria GenContext com RNG do nível, tier/luck do jogador, dimensão/bioma/stages. Se invader substituir o spawn retorna antes da Augmentation. tryAugmentations aplica TierAugments MONSTERS, marca attachment TIER_AUGMENTS_APPLIED, percorre cada Augmentation carregada (não uma única seleção exclusiva) e aplica se canApply e nextFloat<=chance. Reajusta HP do mob pela fração de vida anterior. Depois tenta Elite; a Augmentation não garante que o item sobreviva a modificações posteriores.

[Augmentation.canApply(ServerLevelAccessor,Mob,MobSpawnType,GenContext):boolean](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/types/Augmentation.java) testa constraints e condições; stock sem constraints adicionais. [SpawnCondition](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/util/SpawnCondition.java): AND entre condições, NotCondition inverte SpawnTypeCondition; exclui SPAWNER e TRIAL_SPAWNER, exige mob instanceof Monster. Não confundir Monster com qualquer LivingEntity ou com todos os spawns naturais; outras modalidades não são excluídas pelo JSON. O alvo é o mob do evento, não o jogador que fornece contexto.

## Parâmetros e cadeia causal

| Campo | Valor stock |
|---|---|
| application_chance | 0.12 (sorteio por entrada elegível, não chance absoluta de drop) |
| rarities / entries | conjuntos vazios por default |
| quantidade | tentativa de um ItemStack, sem novo projétil ou AOE |
| source / owner | sem caster de spell; jogador de contexto, receptor mob |
| cooldown / mana | N/A, geração no evento de spawn; não é cast |

[EntityModifier.RandomAffixItemModifier.apply(Mob,GenContext):void](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/util/EntityModifier.java) chama LootController.createAffixItemFromPools; se EMPTY, retorna sem efeito. Com pools vazios, [LootController](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/LootController.java) sorteia LootRarity.randomFromHolders com conjunto vazio (registry inteiro, fallback da variante com pool), depois createRandomLootItem que busca AffixLootEntry conforme constraints e pesos (pode retornar EMPTY). [AffixLootRegistry.getRandomItem(GenContext)](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/AffixLootRegistry.java) usa Constraints.eval(ctx). A raridade pré-selecionada não é novamente limitada ao pool da entrada nesse ramo; createLootItem reseta AFFIXES, define RARITY, executa LootRules da raridade e categoria; se não houver afixos retornará o stack mesmo assim. Não garantir distribuição idêntica à loot table de baús.

Se não vazio, marca componente FROM_MOB=true, resolve LootCategory, encontra primeiro slot compatível por EquipmentSlot.values()/EquipmentSlotCompat.fromVanilla, fallback MAINHAND; setItemSlot substitui equipamento no slot e setGuaranteedDrop marca o drop nativo. Não há validação local de slot vazio ou emissão de item anterior; eventual comportamento especial de subclasses é fronteira host/provider.

[MobEntity no espelho Yarn 1.21.1](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/MobEntity.java) (blob `f139ac5281d9d07518d9374bab88022f2276ccb1`), linhas 637–652/997–1026, mostra o caminho de drop garantido com chance 2.0 e persistência; dropEquipment exige stack não vazio, ausência de PREVENT_EQUIPMENT_DROP, causedByPlayer ou chance original >1, RNG < chance após eventual ajuste do atacante. A flag evita dano aleatório de durabilidade no ramo garantido. Não garante entrega a um jogador, nem ignora regras externas de loot/drop/cancelamento. Item, slot, componentes e flags de mob são estados host, não magia persistente própria.

## Integração e validação

Pontos observáveis: chance e condições do JSON, GenContext, pools, LootRule, seleção de slot e drop nativo. Não duplicar o spawn, criar segundo drop ou alterar afixos por uma segunda pipeline. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`; hook `NOT_VERIFIED`; QA física `NOT_TESTED`. Reproduzir a cadeia pelos recursos e blobs no [dossiê](../WORLD-TIERS-8.8.0.md); o espelho host é evidência complementar de terceiro, sem nova prova binária. Datapacks e modificação final por outros providers não verificados.
