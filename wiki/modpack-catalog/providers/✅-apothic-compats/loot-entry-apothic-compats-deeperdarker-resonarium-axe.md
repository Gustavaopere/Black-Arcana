# Loot Entry Apothic Compats Deeperdarker Resonarium Axe

**Estado:** ✅ contrato técnico estático de fonte; categoria stock delimitada; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária não comprovados. ID `apothic_compats:deeperdarker/resonarium_axe`, [recurso JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affix_loot_entries/deeperdarker/resonarium_axe.json), blob `716a76f89a5f6c31afe47f680357ab29a579b12a`. Gerador `deeperdarker/DeeperDarkerAffixLootProvider.java` (blob `1677527c73563dc46ca1dbf279b6521a053731f2`), generate/addEntry. Entrada de loot, não item/feitiço independente do terceiro. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## Parâmetros exatos

| Campo | Valor declarado |
|---|---|
| `neoforge:conditions` | `[{"type":"neoforge:mod_loaded","modid":"deeperdarker"}]` |
| `type` | `"apotheosis:affix_loot_entry"` |
| `constraints` | `{"dimensions":["deeperdarker:otherside"]}` |
| `stack` | `{"count":1,"id":"deeperdarker:resonarium_axe"}` |
| `weights` | `{"ascent":{"weight":5},"summit":{"weight":10}}` |
| `rarities` | omitido (default vazio do codec) |

## Ativação, causalidade e efeitos

Gate NeoForge no carregamento; AffixLootRegistry.validateItem exige categoria não NONE. Na rota contextual, AffixLootRegistry.getRandomItem(GenContext) filtra Constraints e TieredDynamicRegistry sorteia pelo peso efetivo max(0, weight+Math.round(luck*quality)); quality omitida = 0, tier omitido em mapa = peso zero. Peso único aplica a todos os tiers. LootController.createRandomLootItem retorna EMPTY sem seleção; caso haja entrada, seleciona raridade se caller não forneceu e modifica cópia da stack pelas regras da categoria. Rotas explícitas de pool/modifier podem ignorar constraints da entrada e substituir raridade; consultar evidência compartilhada. Não é chance absoluta de drop nem garantia de afixo.

## Autoria, estado, custos e interoperabilidade

Autoridade Apotheosis sobre registry, RNG, contexto, categoria, raridade e componentes da stack; item-base e atributos do target pertencem ao mod alvo. Não há mana, custo de cast, cooldown, entidade/projétil ou estado de caster próprio. Pontos observáveis: AffixLootEntry.weights/constraints/stack/rarities, LootCategory.forItem, LootController.createLootItem. Não são hooks homologados. Registro e categoria stock confrontados em fonte, com limites do espelho vanilla e de overrides abaixo; não inferir configuração efetiva.

## Validação

[Evidência compartilhada](EVIDENCE-AFFIX-LOOT-0.2.4.2.md) com classes, blobs e limites. JSON reconstruído do gerador na revisão fixa; SHA-1 do blob calculado e idêntico à árvore oficial. Certificação estática de fonte, NO_MUTATION / fail-closed, hook não verificado, QA não testado.

## Fechamento do contrato — fallback MELEE_WEAPON

Deeper and Darker 1.4.1, ID deeperdarker:resonarium_axe; registro como AxeItem vanilla direto, argumentos de createAttributes e tier pinados em [evidência de categorias](EVIDENCE-LOOT-TARGET-CATEGORIES-0.2.4.2.md). DEFAULT_AXE_ACTIONS não satisfaz PICKAXE_DIG/SHOVEL_DIG/SWORD_DIG. No espelho vanilla 1.21.1 pinado (não prova binária) DiggerItem.createAttributes mapeado a MiningToolItem.createAttributeModifiers produz dois ADD_VALUE MAINHAND: ataque e velocidade. ItemAttributeModifiers.compute mapeado a applyOperations percorre todos os modificadores daquele slot, sem filtrar o atributo; host getDefaultModifiers(...).compute(1,MAINHAND)=1+5+3−3=6, portanto >1 no stack stock e categoria MELEE_WEAPON. A soma não é dano efetivo. NeoForge 21.1.250 não altera os dois corpos por patch da árvore consultada. Data map e outras categorias/modificações externas podem preceder ou alterar resolução real. Reusar blobs e paths da evidência compartilhada; sem SHA-256, QA, launch ou hook. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
