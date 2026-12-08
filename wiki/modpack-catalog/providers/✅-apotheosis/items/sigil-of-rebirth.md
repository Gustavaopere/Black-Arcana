# Sigil of Rebirth — apotheosis:sigil_of_rebirth

## Identidade
Apotheosis 8.9.0; revisão `7dd7cec26830074f1745529eb8f1f533092733d0`; SHA-1 do artefato físico previamente registrado `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. A modlist publicada ainda indica 8.8.0. Contrato do código da release 8.9.0, não confirmação da instalação ou equivalência binária nova. Insumo de reforja, não magia de combate. A mesa simples e completa são variantes da mesma operação de reforja.

## Comportamento
ReforgingMenu recebe um item de categoria diferente de NONE, material de raridade admitida pela receita/mesa e sigils. Três previews usam XoroshiroRandomSource com seed `playerSeed ^ (hashDoIdDoItem + índice)`; seed persistente apoth_reforge_seed é renovado ao retirar resultado e inicializado quando zero. GenContext captura tier, luck e contexto do jogador. LootController.createLootItem copia o item, esvazia AFFIXES, define raridade e executa as regras de loot; se não há afixos retorna cedo; caso contrário gera nome e remove TOUCHED_BY_MALICE. Socket rule aumenta capacidade quando o sorteio supera a existente; regra de durabilidade pode sobrescrever valor. Não garante afixo diferente, manutenção de todo componente em datapack customizado, nem resultado superior.

## Parâmetros e custos
Receitas stock (material, sigil, nível-base): common (1,0,2), uncommon (2,1,5), rare (2,2,15), epic (2,4,30), mythic (3,5,50). As três primeiras permitem mesa simples e completa; epic/mythic somente completa. Cada custo multiplica por i+1 para índice i=0,1,2. mayPickup exige receita, item e recursos/nível suficientes; criativo ignora custos. onTake esvazia entrada, reduz materiais/sigils, cobra pontos de XP via ApothMiscUtil.getExpCostForSlot(levelCost,i) = soma de f(levelCost-j), j=0..i, menos 1, onde f é XP por nível do Placebo; boolean de chargeExperience não é usado. Renova seed. Nenhum mana, carga ou cooldown de magia.

## Alvos e efeitos
Um item do slot de entrada; resultado do slot escolhido. Não seleciona entidade, bloco de ataque ou área. Modifica o equipamento e regras de raridade, não inflige dano direto nem aplica buff com duração. Consumidores de afixos e gemas são contratos próprios.

## Integração e estado
`ReforgingMenu.ReforgingResultSlot.mayPickup/onTake`, `ReforgingTableTile.getRecipeFor`, `LootController.createLootItem`, `LootRule.execute`, `ApothMiscUtil.getExpCostForSlot`. Autoridade do menu e do jogador; tile conserva inventário em NBT. O seed de preview não é uma garantia de idempotência. NO_MUTATION. Nenhum hook mutador homologado; nenhuma QA física executada. A operação deve permanecer sob autoridade do menu/receita nativos; nunca simular clique, duplicar consumo, escrever componentes ou executar efeito a partir desta ficha.

## Validação
[Menu](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/reforging/ReforgingMenu.java), [receita](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/reforging/ReforgingRecipe.java), [tile](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/reforging/ReforgingTableTile.java), [LootRule](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/LootRule.java), [recursos stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/recipe/reforging/). [Dossiê](../EVIDENCE-8.9.0-ITEM-PROGRESSION.md).

## Versão declarada 8.8.0 — contrato estático ativo

ReforgingMenu, ReforgingRecipe, ReforgingTableTile, LootController, LootRule e ApothMiscUtil invariantes; cinco receitas iguais. Diff AffixHelper restrito a Malice; Placebo 9.9.2 EnchantmentUtils blob f9510c23212d7eaf934421a252a40c67932ff393 igual ao 9.9.4. Nome/resultado de sorteio não prometem identidade de versão: pools e NameHelper podem divergir.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
