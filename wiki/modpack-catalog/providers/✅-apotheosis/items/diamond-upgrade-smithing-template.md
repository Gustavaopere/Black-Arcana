# Diamond Upgrade Smithing Template — apotheosis:diamond_upgrade_smithing_template

## Identidade
Apotheosis 8.9.0, release pinada `7dd7cec26830074f1745529eb8f1f533092733d0`, SHA-1 do artefato físico previamente registrado `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. Modlist publicada ainda indica 8.8.0; sem nova prova de paridade binária. Item registrado em Apoth.Items como template de upgrade vanilla de material; serializer `apotheosis:sized_upgrade_recipe`. Nove receitas stock distintas parametrizam esta ação de progressão.

## Comportamento
Na mesa de ferraria, combina template, item base exato e stack de adição com quantidade suficiente. `SizedUpgradeRecipe.matches(SmithingRecipeInput,Level):boolean` testa os três ingredientes e `SizedIngredient.test(ItemStack)` exige a tag e count >= 4. Transformação herdada de SmithingTransformRecipe: base copiada para item/tamanho de saída, aplicando alterações de componentes da receita; não é geração ou reroll de afixos. A cópia de componentes não é prova de validade de todo componente em qualquer material, categoria ou datapack.

## Parâmetros
Ferramentas: minecraft:golden_{sword,pickaxe,axe,shovel,hoe} → minecraft:diamond_{sword,pickaxe,axe,shovel,hoe}. Armaduras: minecraft:golden_{helmet,chestplate,leggings,boots} → minecraft:diamond_{helmet,chestplate,leggings,boots}. Adição: tag `c:gems/diamond`, count=4, saída count=1. Sem fórmula de dano, chance, duração ou cooldown próprio.

## Alvos e efeitos
ItemStack base vanilla correspondente, uma das nove receitas registradas; não qualquer item da categoria de loot. Produz item do material de destino. Dano, durabilidade, atributos, afixos, sockets e encantamentos resultantes dependem dos componentes e consumidores reais; nenhuma garantia de reset de durabilidade, preservação universal ou valor de combate final.

## Custos
Craft stock do template: 1 apotheosis:luminous_crystal_shard, 2 apotheosis:gem_fused_slate e 4 minecraft:stone → 2 templates. Na transformação: 1 template, 1 base e 4 unidades da adição. O callback reativo reduz count-1 (3) no slot 2 antes da redução nativa de uma unidade em cada slot. Não há custo de mana ou XP próprio nesta receita.

## Integração e estado
`SizedUpgradeRecipe.onCraft(Container,Player,ItemStack):void`, `SmithingMenuMixin.onTake` HEAD, `ReactiveSmithingRecipe`, `SmithingTransformRecipe.assemble`, índices TEMPLATE=0, BASE=1, ADDITION=2. Autoridade da receita/menu nativos. NO_MUTATION: não invocar callback fora da operação, simular consumo ou aplicar componentes por conta própria. Hooks mutadores NOT_VERIFIED; QA física NOT_TESTED.

## Validação
[Registro](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java), [datagen](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/data/ApothRecipeProvider.java), [receita do template](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/recipe/diamond_upgrade_smithing_template.json) (blob `267cbd1f754d3d787636201374e67d3bb43fa43f`), [exemplo de transformação](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/recipe/smithing/upgrade_golden_sword_to_diamond_sword.json) (blob `4f837afe1c0898de29d8a9ccddb981b00d3339e5`). [Dossiê de cadeia causal](../EVIDENCE-8.9.0-SIZED-SMITHING-UPGRADES.md). Contrato estático da fonte; não comprova estado instalado.

## Contrato na fonte 8.8.0 declarada na modlist

Release `e825cd9dcb9a6fff5e163659812ff32390e343a6`, artefato oficial de referência Apotheosis-1.21.1-8.8.0.jar SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`, SHA-256 `11848e1129595d1e9ac302679128364d2fedf2085d9539797c808a9929abf972` medido anteriormente. Comparação de árvores oficiais confirma os dez JSONs desta ação (template + nove transformações), os cinco arquivos Java compartilhados e as declarações pertinentes de registro entre releases. Logo os requisitos, transformações, count=4, consumo reativo count-1 seguido do consumo nativo, e limites de cópia de componentes acima são também o contrato da **fonte 8.8.0** no host 1.21.1/NeoForge 21.1.250 de referência. [Evidência diferencial com blobs individuais e reprodução](../EVIDENCE-8.9.0-SIZED-SMITHING-UPGRADES.md#contrato-de-fonte-880--confirmação-diferencial-delimitada). Certificado ativo 8.8.0 de fonte pinada, com identidade 8.9.0 preservada em revisão histórica; sem nova prova binária ou execução. NO_MUTATION.
