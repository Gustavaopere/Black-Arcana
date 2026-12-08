# Sigil of Enhancement — apotheosis:sigil_of_enhancement

## Identidade
Apotheosis 8.9.0; revisão `7dd7cec26830074f1745529eb8f1f533092733d0`; SHA-1 do artefato físico previamente registrado `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. A modlist publicada ainda indica 8.8.0. Contrato do código da release 8.9.0, não confirmação da instalação ou equivalência binária nova. Item de consumo do Augmenting Table; duas ações do mesmo sistema, não dois itens.

## Comportamento
`AugmentingMenu.clickMenuButton(Player,int):boolean` seleciona um afixo da lista válida ordenada por ID (`computeItemAffixes`), com índice derivado do botão; UPGRADE=0 e REROLL=1. Item vazio, lista vazia ou seleção acima do limite rejeitam. UPGRADE exige afixo dependente de nível e nível < 1.0; mantém identidade e aplica nível min(L+0.25,1.0). REROLL remove o afixo escolhido e sorteia alternativa do mesmo tipo, elegível para categoria/raridade, compatível com afixos restantes, diferente da original e com peso positivo no tier/luck. Pool vazio rejeita. Usa sorteio ponderado; fallback uniforme se o sorteio não retorna valor. Nível novo é nextFloat(), [0,1); builder.upgrade exige valor positivo, portanto zero exato não garante inclusão. Não há garantia de melhorar o valor do afixo.

## Parâmetros
Incremento 0.25; cap padrão 1.0 (cap global do armazenamento 2.0 não autoriza ultrapassar o padrão). Peso de geração max(0,w+round(luck*q)); contexto GenContext.forPlayer. A configuração de custo aceita sigils 0–64 e níveis 0–65536. Valores stock, não config do pack.

## Alvos e efeitos
Um ItemStack elegível no slot de item, um afixo válido selecionado; o slot limita stack a 1. Sem alvo de entidade, alcance, projétil, área, dano direto, duração ou cooldown próprio. Efeitos posteriores dependem do afixo efetivamente armazenado e de seu consumidor catalogado.

## Custos
Upgrade: 2 sigils e requisito de nível 225; reroll: 1 sigil e nível 175. Consumo de XP em pontos equivalente ao XP total desde nível zero até o nível configurado, não subtração literal de 225/175 níveis do nível corrente. Criativo dispensa custos. A rotina reduz sigils e chama chargeExperience, cujo boolean não é usado pelo menu; não há promessa de atomicidade.

## Integração e estado
`AffixHelper.applyAffix(ItemStack,AffixInstance)`, `setAffixes(ItemStack,ItemAffixes)`, `LootController.getAlternativeAffixes`, `ItemAffixes.Builder.upgrade`, componente AFFIXES, inventário do menu e contexto de jogador. Reroll publica RerollResultPayload, sincroniza alterações e marca tile alterado. NO_MUTATION. Nenhum hook mutador homologado; nenhuma QA física executada. A operação deve permanecer sob autoridade do menu/receita nativos; nunca simular clique, duplicar consumo, escrever componentes ou executar efeito a partir desta ficha.

## Validação
Fonte pinada: [AugmentingMenu](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/augmenting/AugmentingMenu.java), [AdventureConfig](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/AdventureConfig.java), [LootController](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/LootController.java), [Placebo EnchantmentUtils](https://github.com/Shadows-of-Fire/Placebo/blob/c3646b6bfd8473bdf2318dbdf5a8cdbf24d811b2/src/main/java/dev/shadowsoffire/placebo/util/EnchantmentUtils.java). Blobs, fórmulas e limites no [dossiê](../EVIDENCE-8.9.0-ITEM-PROGRESSION.md).

## Versão declarada 8.8.0 — contrato estático ativo

AugmentingMenu, AdventureConfig, LootController e ItemAffixes invariantes no diff completo; AffixHelper comparado diretamente (50ac0fa→63ccb55): mudanças restritas a Malice e RNG dessa ação, não applyAffix/setAffixes. Placebo 9.9.2 EnchantmentUtils blob f9510c23212d7eaf934421a252a40c67932ff393 idêntico ao 9.9.4. Pools elegíveis são os 8.8.0; custos stock, não config efetiva.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
