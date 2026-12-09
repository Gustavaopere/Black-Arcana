# Loot Entry Apothic Compats Ars Nouveau Arcanist Leggings

**Estado:** ✅ contrato técnico estático de fonte; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária não comprovados. ID `apothic_compats:ars_nouveau/arcanist_leggings`, [recurso JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affix_loot_entries/ars_nouveau/arcanist_leggings.json), blob `baaa16b18509831812cec3b492592b20ef6ac3a6`. Gerador `ars_nouveau/ArsAffixLootProvider.java` (blob `ec0584f953da4ef49985e42a00d0701c79cac106`), generate/addEntry. Entrada de loot, não item/feitiço independente do terceiro. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## Parâmetros exatos

| Campo | Valor declarado |
|---|---|
| `neoforge:conditions` | `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]` |
| `type` | `"apotheosis:affix_loot_entry"` |
| `constraints` | `{"dimensions":["minecraft:overworld"]}` |
| `stack` | `{"count":1,"id":"ars_nouveau:arcanist_leggings"}` |
| `weights` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":5}}` |
| `rarities` | omitido (default vazio do codec) |

## Ativação, causalidade e efeitos

Gate NeoForge no carregamento; AffixLootRegistry.validateItem exige categoria não NONE. Na rota contextual, AffixLootRegistry.getRandomItem(GenContext) filtra Constraints e TieredDynamicRegistry sorteia pelo peso efetivo max(0, weight+Math.round(luck*quality)); quality omitida = 0, tier omitido em mapa = peso zero. Peso único aplica a todos os tiers. LootController.createRandomLootItem retorna EMPTY sem seleção; caso haja entrada, seleciona raridade se caller não forneceu e modifica cópia da stack pelas regras da categoria. Rotas explícitas de pool/modifier podem ignorar constraints da entrada e substituir raridade; consultar evidência compartilhada. Não é chance absoluta de drop nem garantia de afixo.

## Autoria, estado, custos e interoperabilidade

Autoridade Apotheosis sobre registry, RNG, contexto, categoria, raridade e componentes da stack; item-base e atributos do target pertencem ao mod alvo. Não há mana, custo de cast, cooldown, entidade/projétil ou estado de caster próprio. Pontos observáveis: AffixLootEntry.weights/constraints/stack/rarities, LootCategory.forItem, LootController.createLootItem. Não são hooks homologados. Registro e categoria stock comprovados em fonte; não inferir carregamento efetivo nem overrides do ambiente.

## Validação

[Evidência compartilhada](EVIDENCE-AFFIX-LOOT-0.2.4.2.md) com classes, blobs e limites. JSON reconstruído do gerador na revisão fixa; SHA-1 do blob calculado e idêntico à árvore oficial. Certificação estática de fonte, NO_MUTATION / fail-closed, hook não verificado, QA não testado.

## Fechamento do contrato de fonte — target declarado

Ars Nouveau 5.14.0, revisão `a4070672b58183e0a59dd86f3e20ad45dda07d24`: `ItemsRegistry.java` blob `2461ddae2e29b0bc88e49ada365bee77fd2c0e9b` e `LibItemNames.java` blob `d5723f848439c98910b3f51c61b769dd5b2df63c` vinculam `ars_nouveau:arcanist_leggings` ao construtor `AnimatedMagicArmor.medium` para o slot leggings. `AnimatedMagicArmor.java` blob `e82fecd811ee4b2551cebce629f88e93ec7b2bee` estende ArmorItem. No host 8.8.0, `Apoth.java` blob `7a26c869e82ba1376746dffa7c5a4822d19fd3f2` define `apotheosis:leggings` por slot; `LootCategory.java` blob `ad198894e7937b776f5cb21f4724fef94f4073f9` resolve override antes de predicados. Categoria stock sustentada pelo tipo/slot; configuração e ordem efetiva do modpack não demonstradas. A entrada não duplica a armadura nem seus efeitos de combate. JSON, peso, gate e cadeia de geração comprovados no escopo de fonte. Sem paridade binária, hook mutador ou QA físico. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
