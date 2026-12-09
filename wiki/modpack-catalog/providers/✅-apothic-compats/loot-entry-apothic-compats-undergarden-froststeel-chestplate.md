# Loot Entry Apothic Compats Undergarden Froststeel Chestplate

**Estado:** ⚠️ condicionado — Undergarden não localizado por nome na modlist; gate não presumido ativo. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária não comprovados. ID `apothic_compats:undergarden/froststeel_chestplate`, [recurso JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affix_loot_entries/undergarden/froststeel_chestplate.json), blob `b3f4a463020fa1bda67f15e249e247f2d7029603`. Gerador UndergardenAffixLootProvider.java blob 946b35e1d43c688f83d0bea1457d0b5ab8683915. Entrada de loot, não item independente do terceiro. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## Parâmetros exatos

| Campo | Valor declarado |
|---|---|
| `neoforge:conditions` | `[{"type":"neoforge:mod_loaded","modid":"undergarden"}]` |
| `type` | `"apotheosis:affix_loot_entry"` |
| `constraints` | `{"dimensions":["undergarden:undergarden"]}` |
| `stack` | `{"count":1,"id":"undergarden:froststeel_chestplate"}` |
| `weights` | `{"ascent":{"weight":15},"summit":{"weight":25}}` |
| `rarities` | omitido (default vazio do codec) |

## Ativação, causalidade e efeitos

Gate NeoForge no carregamento; AffixLootRegistry.validateItem exige categoria não NONE. Na rota contextual, AffixLootRegistry.getRandomItem(GenContext) filtra Constraints e TieredDynamicRegistry sorteia pelo peso efetivo max(0, weight+Math.round(luck*quality)); quality omitida = 0, tier omitido em mapa = peso zero. LootController.createRandomLootItem retorna EMPTY sem seleção; seleciona raridade se caller não forneceu e modifica cópia da stack pelas regras da categoria. Rotas explícitas de pool/modifier podem ignorar constraints da entrada e substituir raridade. Não é chance absoluta de drop nem garantia de afixo.

## Autoria, estado, custos e interoperabilidade

Autoridade Apotheosis sobre registry, RNG, contexto, categoria, raridade e componentes da stack; item-base e atributos pertencem ao target. Sem mana, custo, cooldown, entidade/projétil ou caster próprios. Pontos observáveis: AffixLootEntry.weights/constraints/stack/rarities, LootCategory.forItem, LootController.createLootItem. Não são hooks homologados. Pendente confirmar registro, categoria e gate do target.

## Validação

[Evidência compartilhada](EVIDENCE-AFFIX-LOOT-0.2.4.2.md). JSON reconstruído do gerador na revisão fixa; SHA-1 Git calculado e idêntico à árvore oficial. Sem certificação, NO_MUTATION / fail-closed, hook não verificado, QA não testado.
