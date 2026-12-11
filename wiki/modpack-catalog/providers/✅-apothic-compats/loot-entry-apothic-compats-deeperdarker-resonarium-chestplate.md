# Loot Entry Apothic Compats Deeperdarker Resonarium Chestplate

**Estado:** ✅ contrato técnico estático de fonte; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária não comprovados. ID `apothic_compats:deeperdarker/resonarium_chestplate`, [recurso JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affix_loot_entries/deeperdarker/resonarium_chestplate.json), blob `64ec0b311a70e19607a84f39238568218f5c719a`. Gerador `deeperdarker/DeeperDarkerAffixLootProvider.java` (blob `1677527c73563dc46ca1dbf279b6521a053731f2`), generate/addEntry. Entrada de loot, não item/feitiço independente do terceiro. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## Parâmetros exatos

| Campo | Valor declarado |
|---|---|
| `neoforge:conditions` | `[{"type":"neoforge:mod_loaded","modid":"deeperdarker"}]` |
| `type` | `"apotheosis:affix_loot_entry"` |
| `constraints` | `{"dimensions":["deeperdarker:otherside"]}` |
| `stack` | `{"count":1,"id":"deeperdarker:resonarium_chestplate"}` |
| `weights` | `{"ascent":{"weight":5},"summit":{"weight":10}}` |
| `rarities` | omitido (default vazio do codec) |

## Ativação, causalidade e efeitos

Gate NeoForge no carregamento; AffixLootRegistry.validateItem exige categoria não NONE. Na rota contextual, AffixLootRegistry.getRandomItem(GenContext) filtra Constraints e TieredDynamicRegistry sorteia pelo peso efetivo max(0, weight+Math.round(luck*quality)); quality omitida = 0, tier omitido em mapa = peso zero. Peso único aplica a todos os tiers. LootController.createRandomLootItem retorna EMPTY sem seleção; caso haja entrada, seleciona raridade se caller não forneceu e modifica cópia da stack pelas regras da categoria. Rotas explícitas de pool/modifier podem ignorar constraints da entrada e substituir raridade; consultar evidência compartilhada. Não é chance absoluta de drop nem garantia de afixo.

## Autoria, estado, custos e interoperabilidade

Autoridade Apotheosis sobre registry, RNG, contexto, categoria, raridade e componentes da stack; item-base e atributos do target pertencem ao mod alvo. Não há mana, custo de cast, cooldown, entidade/projétil ou estado de caster próprio. Pontos observáveis: AffixLootEntry.weights/constraints/stack/rarities, LootCategory.forItem, LootController.createLootItem. Não são hooks homologados. Registro e categoria stock comprovados em fonte; não inferir carregamento efetivo nem overrides do ambiente.

## Validação

[Evidência compartilhada](EVIDENCE-AFFIX-LOOT-0.2.4.2.md) com classes, blobs e limites. JSON reconstruído do gerador na revisão fixa; SHA-1 do blob calculado e idêntico à árvore oficial. Certificação estática de fonte, NO_MUTATION / fail-closed, hook não verificado, QA não testado.

## Fechamento do contrato de fonte — target declarado

Deeper and Darker 1.4.1, revisão `f7ba235d078411a1165a8cac184adfe0ccc8cebe`: `DDItems.java` blob `a085e2f5d4ea77a961f272d6258fc825ef6c89fd` vincula `deeperdarker:resonarium_chestplate` ao construtor ResonariumArmorItem com slot chestplate; `ResonariumArmorItem.java` blob `5e9cf9b466bef782744171598707c7052355a303` estende ArmorItem. Host 8.8.0: `Apoth.java` blob `7a26c869e82ba1376746dffa7c5a4822d19fd3f2` define `apotheosis:chestplate` por slot; `LootCategory.java` blob `ad198894e7937b776f5cb21f4724fef94f4073f9` resolve override antes de predicados. Categoria stock sustentada pelo tipo/slot; configuração e ordem efetiva do modpack não demonstradas. Entrada não duplica a armadura nem efeitos de combate. JSON, peso, gate e cadeia de geração comprovados no escopo de fonte. Sem paridade binária, hook mutador ou QA físico. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
