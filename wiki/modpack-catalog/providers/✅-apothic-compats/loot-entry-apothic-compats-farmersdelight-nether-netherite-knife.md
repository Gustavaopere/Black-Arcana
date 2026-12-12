# Loot Entry Apothic Compats Farmersdelight Nether Netherite Knife

**Estado:** ✅ contrato técnico estático de fonte; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária não comprovados. ID `apothic_compats:farmersdelight/nether/netherite_knife`, [recurso JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affix_loot_entries/farmersdelight/nether/netherite_knife.json), blob `f31c23f1314bfa20f4ca02dbeec241825eb3060e`. Gerador `farmersdelight/FarmersDelightAffixLootProvider.java` (blob `ca7aa41efad82f4944713a60dc496153276ccc94`), generate/addEntry/addNetherEntry. Entrada de loot, não item/feitiço independente do terceiro. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## Parâmetros exatos

| Campo | Valor declarado |
|---|---|
| `neoforge:conditions` | `[{"type":"neoforge:mod_loaded","modid":"farmersdelight"}]` |
| `type` | `"apotheosis:affix_loot_entry"` |
| `constraints` | `{"dimensions":["minecraft:the_nether"]}` |
| `stack` | `{"count":1,"id":"farmersdelight:netherite_knife"}` |
| `weights` | `{"summit":{"quality":1,"weight":5},"pinnacle":{"quality":2,"weight":25}}` |
| `rarities` | omitido (default vazio do codec) |

## Ativação, causalidade e efeitos

Gate NeoForge no carregamento; AffixLootRegistry.validateItem exige categoria não NONE. Na rota contextual, AffixLootRegistry.getRandomItem(GenContext) filtra Constraints e TieredDynamicRegistry sorteia pelo peso efetivo max(0, weight+Math.round(luck*quality)); quality omitida = 0, tier omitido em mapa = peso zero. Peso único aplica a todos os tiers. LootController.createRandomLootItem retorna EMPTY sem seleção; caso haja entrada, seleciona raridade se caller não forneceu e modifica cópia da stack pelas regras da categoria. Rotas explícitas de pool/modifier podem ignorar constraints da entrada e substituir raridade; consultar evidência compartilhada. Não é chance absoluta de drop nem garantia de afixo.

## Autoria, estado, custos e interoperabilidade

Autoridade Apotheosis sobre registry, RNG, contexto, categoria, raridade e componentes da stack; item-base e atributos do target pertencem ao mod alvo. Não há mana, custo de cast, cooldown, entidade/projétil ou estado de caster próprio. Pontos observáveis: AffixLootEntry.weights/constraints/stack/rarities, LootCategory.forItem, LootController.createLootItem. Não são hooks homologados. Registry e categoria stock comprovados em fonte; não inferir carregamento efetivo nem overrides do ambiente.

## Validação

[Evidência compartilhada](EVIDENCE-AFFIX-LOOT-0.2.4.2.md) com classes, blobs e limites. JSON reconstruído do gerador na revisão fixa; SHA-1 do blob calculado e idêntico à árvore oficial. Certificação estática de fonte, NO_MUTATION / fail-closed, hook não verificado, QA não testado.

## Fechamento do contrato de fonte — target declarado

Farmer's Delight 1.3.4 source dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259; ModItems.java 2c7bf9305f25d9d85ae9d183486ad28edba66f6b registra item KnifeItem; KnifeItem.java 33c4f11deda83678ae34777c23da60a04ee3f83d expõe canPerformAction e KNIFE_ACTIONS contendo SWORD_DIG. Apoth.java 7a26c869e82ba1376746dffa7c5a4822d19fd3f2 e LootCategory.java ad198894e7937b776f5cb21f4724fef94f4073f9 demonstram categoria stock apotheosis:melee_weapon e precedência de overrides. [Evidência](EVIDENCE-LOOT-TARGET-CATEGORIES-0.2.4.2.md). Não afirmar categoria efetiva sob configuração externa, paridade binária, hook ou QA. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
