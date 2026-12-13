# Errand Mage · profissão e aquisição

**Profissão de aldeão** · `apprenticecodex:errand_mage`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Fornece itens, consumíveis e acesso a recursos mágicos por comércio.

## Ativação e consumidores

`PoiTypeRegistry.APPRENTICE_DESK` cobre todos os estados da [mesa](../blocks/apprentice-desk.md) com um ticket e parâmetro de alcance 1. `VillagerProfessionRegistry.ERRAND_MAGE` compara a chave do POI tanto para obter quanto manter o posto. `ErrandMageVillageAddition.addErrandMageVillageHouse(ServerAboutToStartEvent)` consulta `Worldgen.ErrandMageVillageHouse.enableInjection` (padrão verdadeiro). O JSON traz cinco pools de casas com peso 3 cada. Ausência de pool ou processador impede aquela adição. Peso é relativo ao total do pool, sem garantia de gerar uma casa.

`ErrandMageVillagerTradesEvent.onVillagerTrades` filtra a profissão. `ErrandMageTradeManager.addTrades` acrescenta ofertas aos níveis existentes. `createListing` sorteia uma opção primária por índice uniforme entre `costs`. `cost_b` é uma exigência simultânea no ramo de venda. Stack de custo ou resultado inválida pode anular a oferta.

## Parâmetros e custos

Dez ofertas básicas. XP refere-se ao comerciante. O preço pago pode mudar com o estado da oferta. A terceira linha oferece duas alternativas equiprováveis na criação.

| Nível | Entrada do jogador | Saída | Usos | XP | Multiplicador |
|---|---|---|---:|---:|---:|
| 1 | 22 × `apprenticecodex:comfort_berries` | 1 × `minecraft:emerald` | 16 | 2 | 0.05 |
| 1 | 32 × `apprenticecodex:rapid_spellcaster_round` | 1 × `minecraft:emerald` | 16 | 2 | 0.05 |
| 2 | 4 × `irons_spellbooks:shriving_stone` ou 3 × `irons_spellbooks:divine_pearl` | 1 × `minecraft:emerald` | 16 | 2 | 0.05 |
| 2 | 1 × `minecraft:emerald` | 8 × `apprenticecodex:basic_spellcaster_round` | 12 | 5 | 0.05 |
| 3 | 7 × `minecraft:emerald` | 1 × `irons_spellbooks:arcane_essence` | 12 | 5 | 0.05 |
| 3 | 3 × `minecraft:emerald` | 1 × `minecraft:potion` (irons_spellbooks:instant_mana_one) | 12 | 5 | 0.05 |
| 4 | 1 × `irons_spellbooks:tarnished_helmet` † | 2 × `minecraft:emerald` | 16 | 2 | 0.05 |
| 4 | 32 × `minecraft:emerald` | 1 × `apprenticecodex:spellstained_arcane_ingot` | 12 | 5 | 0.05 |
| 5 | 1 × `irons_spellbooks:scroll` † + 16 × `minecraft:emerald` | 1 × `irons_spellbooks:common_ink` | 3 | 5 | 0.05 |
| 5 | 64 × `minecraft:emerald` + 1 × `minecraft:writable_book` | 1 × `apprenticecodex:isekai_travel_guidebook` | 3 | 5 | 0.05 |

† `ignore_nbt` alimenta o conjunto de itens de `shouldIgnorePaymentTags`. Em `ItemCostMixin.test` e no preenchimento automático de `MerchantMenuMixin` a seleção usa a identidade do item. Nesses predicados não há nova comparação com a profissão. O teste de quantidade efetiva pertence ao host. `matchesLegacyComfortBerriesPayment` trata a oferta antiga de 22 frutos quando os componentes divergem, compara as propriedades alimentares e retesta após normalização.

## Autoria e ciclo de vida

Os recursos são recarregáveis. Definição carregada, oferta disponível e troca concluída são etapas distintas. O menu e a entidade do servidor controlam consumo e usos. Não há cast, dano, alvo ou cooldown próprios ao negociar.

## Contrato de integração

Para aquisição, reconciliar a oferta, os componentes consumidos e a retirada. Um item recebido não equivale a uma magia lançada ou aprendida e não concede Mastery por si. Observar o resultado sem reescrever o pagamento. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ErrandMageTradeManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/errandmage/ErrandMageTradeManager.java) · `2eee5d2b928ba08e` · [ErrandMageVillagerTradesEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/ErrandMageVillagerTradesEvent.java) · `42a35d5eb1eb19b2` · [ErrandMageTradeHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/ErrandMageTradeHelper.java) · `2c4b993421358842` · [MerchantMenuMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/MerchantMenuMixin.java) · `fc5ac617ec9fd3e3` · [ItemCostMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/ItemCostMixin.java) · `2933bc450108d7af` · [ErrandMageVillageAddition](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/worldgen/ErrandMageVillageAddition.java) · `eb04b14a6bddd928` · [VillagerProfessionRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/VillagerProfessionRegistry.java) · `a4c0e73fb5ba9155` · [PoiTypeRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/PoiTypeRegistry.java) · `78311f4dd844dff1` · [WorldgenServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/WorldgenServerConfig.java) · `ef52e66aa17589d0`

- `data/apprenticecodex/errand_mage_trades/default.json` · SHA-256 `0a92a16f52063bd708ea4b0629aec27774b86d99fdf5db89da3766d761e47e30`
- `data/apprenticecodex/errand_mage_village_houses/default.json` · SHA-256 `7285e567e03eb7472427b5f4c312e034829e1d2c4319b7ddad9d842657ae3460`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.event.errandmage.ErrandMageTradeManager`

**NÃO VERIFICADO em jogo.** Conferir aldeão existente e novo, preço ajustado, dados extras no pergaminho, dois custos, recarga de dados e repetição com outro comerciante.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
