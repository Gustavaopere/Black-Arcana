# Loot Category Resolution

**✅ Contrato técnico estático — classificação nativa de itens e sobrescrita por data map.**

## Identidade e proveniência

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte oficial 7dd7cec26830074f1745529eb8f1f533092733d0; JAR físico anteriormente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist publicada #030 ainda declara 8.8.0, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; o mesmo código de resolução e os mesmos dados stock foram comprovados na fonte 8.8.0 e825cd9dcb9a6fff5e163659812ff32390e343a6. Sem nova equivalência binária. Registry sincronizado `apotheosis:loot_category`, default `apotheosis:none`; data map `apotheosis:loot_category_overrides` no registry ITEM, codec LootCategory.OPTIONAL_CODEC sincronizado obrigatório. Não é novo item, cast ou perk.

## Ativação, parâmetros e seleção

LootCategory.Inner.rebuildSortedValueList():BakeCallback<LootCategory> copia registry e ordena por prioridade inteira ascendente. LootCategory.forItem(ItemStack):LootCategory lança UnsupportedOperationException se lista ainda vazia; depois stack vazia retorna NONE. Consulta data map usando chave do holder do item. Se override não nulo, retorna diretamente, inclusive NONE, sem validar predicado; senão retorna primeira categoria cujo validator aceita a stack, ou NONE. Empates dependem da ordem de iteração do registry (sort estável), não há prioridade alfabética garantida.

| Categoria | Predicado stock | Prioridade | Grupo |
|---|---|---:|---|
| bow | BowItem ou CrossbowItem | 1000 | HAND |
| breaker | PICKAXE_DIG ou SHOVEL_DIG | 1000 | MAINHAND |
| helmet | slot HEAD | 1000 | HEAD |
| chestplate | slot CHEST | 1000 | CHEST |
| leggings | slot LEGS | 1000 | LEGS |
| boots | slot FEET | 1000 | FEET |
| shield | SHIELD_BLOCK | 1000 | HAND |
| trident | TridentItem | 1000 | MAINHAND |
| melee_weapon | SWORD_DIG ou compute(1, MAINHAND)>1 | 2000 | MAINHAND |
| shears | SHEARS_DIG | 2500 | MAINHAND |
| none | sempre falso | 2147483647 | ANY |

Predicado armorSlot exclui carved pumpkin e BlockItem cujo bloco é AbstractSkullBlock; consulta stack.getEquipmentSlot(), se null recorre Equipable.get(stack).getEquipmentSlot() quando existente. Predicado melee usa componente ATTRIBUTE_MODIFIERS (fallback item.getDefaultAttributeModifiers(stack)), não dano observado nem valor de atributo efetivo do player. ItemAttributeModifiers.compute (espelho Yarn applyOperations) inicia d=base=1 e percorre modificadores na ordem da lista, se grupo de slot combina MAINHAND: ADD_VALUE d+=v; ADD_MULTIPLIED_BASE d+=v*base; ADD_MULTIPLIED_TOTAL d+=v*d. Não filtra por identidade de atributo nesse método; qualquer modificador que satisfaça o slot pode influenciar o resultado. Não confundir com a fórmula de AttributeInstance. Ex.: apenas +0,5 de modificador aceito, sem SWORD_DIG, gera 1,5 e passa o limiar, desde que categoria anterior não tenha sido escolhida. Na fonte stock o data map contém iron_sword→melee_weapon e shulker_shell→none. Outros datapacks/addons podem sobrepor entradas; mapa efetivamente carregado não inferido.

## Efeitos, targeting, consumidores e custos

Resultado único LootCategory para a stack, não soma de categorias. AffixHelper/LootController usam categoria na elegibilidade de afixos; Gem.isValidIn e GemInstance.socketed usam categoria na inserção/seleção do bônus, podendo alterar efeito disponível sem mudar o ID da gema. NONE impede caminhos que exigem categoria válida; não implica remover componentes nem desativar toda mecânica do item. LootCategory.CODEC legado normaliza path para namespace apotheosis e rejeita NONE; OPTIONAL_CODEC permite NONE no data map. Sem dano, cura, alvo externo, área, duração, cooldown, mana ou custo de uso próprio; parâmetros dos consumidores mantêm autoridade nativa.

## Estado, integração e validação

Registry e data map sincronizados; lista de categorias reconstruída no bake, classificação consulta stack e mapa a cada chamada (cache somente TODO). Não reclassificar pela string de tooltip ou presumir uma categoria por tipo Java isolado. Pontos observáveis: forItem, data map e getSlots; não homologar mutação de registry ou alterar categorias na aplicação de perks. [Dossiê](../EVIDENCE-8.9.0-LOOT-CATEGORIES-AND-TWILIGHT-BOUNDARIES.md) com revisões, blobs e reprodução. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Versão declarada 8.8.0 — contrato estático ativo

EVIDENCE-8.9.0-LOOT-CATEGORIES-AND-TWILIGHT-BOUNDARIES.md: código, recursos stock e consumidor de resolução iguais; condições e reload Placebo 9.9.2 examinados. Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Prova `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; histórico 8.9.0 preservado em `baef61e`. Não promove equivalência binária, hook mutador nem QA física. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
