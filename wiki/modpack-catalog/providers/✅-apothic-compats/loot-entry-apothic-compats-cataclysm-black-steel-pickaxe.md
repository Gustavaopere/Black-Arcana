# Loot Entry Apothic Compats Cataclysm Black Steel Pickaxe

**Estado:** ✅ contrato técnico estático de fonte; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária não comprovados. ID `apothic_compats:cataclysm/black_steel_pickaxe`, [recurso JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affix_loot_entries/cataclysm/black_steel_pickaxe.json), blob `4fc41f036b78e1e06d3de6a2a5d71189fb72e4e1`. Gerador `cataclysm/CataclysmAffixLootProvider.java` (blob `afa72b733526b4756665edd7e2740cf9e8c483cb`), generate/addEntry. Entrada de loot, não item/feitiço independente do terceiro. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## Parâmetros exatos

| Campo | Valor declarado |
|---|---|
| `neoforge:conditions` | `[{"type":"neoforge:mod_loaded","modid":"cataclysm"}]` |
| `type` | `"apotheosis:affix_loot_entry"` |
| `constraints` | `{"dimensions":["minecraft:overworld"]}` |
| `stack` | `{"count":1,"id":"cataclysm:black_steel_pickaxe"}` |
| `weights` | `{"ascent":{"weight":5},"summit":{"weight":10}}` |
| `rarities` | omitido (default vazio do codec) |

## Ativação, causalidade e efeitos

Gate NeoForge no carregamento; AffixLootRegistry.validateItem exige categoria não NONE. Na rota contextual, AffixLootRegistry.getRandomItem(GenContext) filtra Constraints e TieredDynamicRegistry sorteia pelo peso efetivo max(0, weight+Math.round(luck*quality)); quality omitida = 0, tier omitido em mapa = peso zero. Peso único aplica a todos os tiers. LootController.createRandomLootItem retorna EMPTY sem seleção; caso haja entrada, seleciona raridade se caller não forneceu e modifica cópia da stack pelas regras da categoria. Rotas explícitas de pool/modifier podem ignorar constraints da entrada e substituir raridade; consultar evidência compartilhada. Não é chance absoluta de drop nem garantia de afixo.

## Autoria, estado, custos e interoperabilidade

Autoridade Apotheosis sobre registry, RNG, contexto, categoria, raridade e componentes da stack; item-base e atributos do target pertencem ao mod alvo. Não há mana, custo de cast, cooldown, entidade/projétil ou estado de caster próprio. Pontos observáveis: AffixLootEntry.weights/constraints/stack/rarities, LootCategory.forItem, LootController.createLootItem. Não são hooks homologados. Registry e categoria stock comprovados em fonte; não inferir carregamento efetivo nem overrides do ambiente.

## Validação

[Evidência compartilhada](EVIDENCE-AFFIX-LOOT-0.2.4.2.md) com classes, blobs e limites. JSON reconstruído do gerador na revisão fixa; SHA-1 do blob calculado e idêntico à árvore oficial. Certificação estática de fonte, NO_MUTATION / fail-closed, hook não verificado, QA não testado.

## Fechamento do contrato de fonte — target declarado

Cataclysm 3.33 source 025834103d897b723de7e56b890313949606bb98, ModItems.java bd09b758f1e217a52a42b5207330655822cdf624 registra ID em PickaxeItem vanilla direto. Parâmetros/tier e fonte NeoForge 21.1.250 em [evidência](EVIDENCE-LOOT-TARGET-CATEGORIES-0.2.4.2.md). Patch canPerformAction e DEFAULT_PICKAXE_ACTIONS comprovam PICKAXE_DIG; Apoth.java 7a26c869e82ba1376746dffa7c5a4822d19fd3f2 satisfaz apotheosis:breaker, LootCategory.java ad198894e7937b776f5cb21f4724fef94f4073f9 consulta override antes dos predicados. Categoria stock e gate comprovados, não categoria efetiva/config. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
