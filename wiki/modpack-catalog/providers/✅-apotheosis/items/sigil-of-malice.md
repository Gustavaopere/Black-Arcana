# Sigil of Malice — item/mecânica

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** Aplicar a reconciliação 8.8.0, especialmente seleção de afixo, reset obrigatório e RNG; não importar a rota 8.9.0. [Reconciliação e consumidores](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova equivalência binária, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada, escopo stock.**

## Identidade e proveniência

Provider apotheosis, registry minecraft:item, resource ID `apotheosis:sigil_of_malice`. [recipe/MaliceRecipe.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/recipe/MaliceRecipe.java) — blob `aa4c75b758b9a8cbeac003fa8091df1de69a5533`; registro [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java), blob 8d769dc50cccffe83e668564c94b743c0dbbdd35. Minecraft 1.21.1 / NeoForge 21.1.250 de referência / Java 21. Apotheosis-1.21.1-8.9.0.jar SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e, [prova física anterior](../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Modlist e dossiê publicados ainda 8.8.0; não afirmar instalação atual ou paridade binária desta rota.

## Ativação e alvo

Item TooltipItem registrado em Apoth.Items; ação de smithing pela receita apotheosis:malice. MaliceRecipe.matches(SmithingRecipeInput,Level):boolean exige base count=1, adição Sigil of Malice, AffixHelper.canApplyMalice. Alvos internos: AffixHelper.getAffixes(stack) dependente de registry/rarity vinculada; apenas AffixInstance válidas e dependentes de nível; pelo menos 2 e nem todas em >=2.0. Sem seleção manual de qual afixo, alvo entidade, alcance, projétil ou AOE. Custo: uma unidade de sigil e base substituída por cópia modificada no smithing onTake; sem mana, charges ou cooldown.

## Cadeia causal e parâmetros

assemble copia base e põe apotheosis:malice_marker=true. SmithingMenuMixin injeta HEAD onTake e ReactiveSmithingRecipe.onCraft recebe input/player/output; no servidor e output não vazio, applyMalice e remove marker. Shift-click pode fornecer output EMPTY; ItemStackMixin.apoth_tryTickMalice injeta HEAD inventoryTick, servidor + marker presente + Player, executa applyMalice e remove marker. Não acionar nas duas rotas para mesmo stack. Não usa valor boolean true no fallback, usa presença. Sem garantia de transação atômica com mutações externas; marcador persiste até o tick apropriado.

AffixHelper.applyMalice(Player,ItemStack):void revalida alvos e retorna se inválido. RNG SingleThreadedRandomSource a partir de int persistente ReforgingMenu.REFORGE_SEED. MALICE_LEVEL=Affix.MAX_LEVEL=2.0 (STANDARD_MAX_LEVEL=1.0); FINAL_MALICE_CHANCE=0.033F, não 1/3 apesar de comentário upstream. Se resta exatamente um alvo <2, ele é escolhido; nextFloat>=.033 seleciona outro alvo uniforme para reset; caso contrário nenhum reset. Se há pelo menos dois abaixo de 2, escolhe dois índices distintos uniformes da lista completa (inclui afixos já maximizados), primeiro buff, segundo reset, portanto não garante upgrade de um afixo abaixo de 2. Builder.upgrade usa max(current,clamp(level,0,2)); reset builder.put(...,0) mantém identidade do afixo com nível zero, não remove. Persiste AFFIXES, incrementa touched_by_malice em 1, renova seed do jogador com player.getRandom().nextInt, produz mensagem e som no craft (pitch .8+.4*nextFloat). Consequências concretas em dano/atributos dependem das fichas dos afixos; nível zero pode ter efeito não nulo, nível 2 não é necessariamente dobro do nível 1. Não é fonte de dano autônoma.

## Estado e interoperabilidade

AFFIXES, MALICE_MARKER e TOUCHED_BY_MALICE persistentes/sincronizados conforme Apoth.Components; cache de afixos dependente de AFFIXES/RARITY. Authority do smithing e do jogador no servidor; seed e alteração de resultado são fronteiras observáveis. Não alterar seed ou rerrolar por cliente; preservar consumo, ordem, deduplicação e nível máximo. NO_MUTATION.

## Validação e limites

- [affix/AffixHelper.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixHelper.java) — blob `63ccb553164728a43601f16cf4a0dcaabb2a9772`
- [affix/Affix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/Affix.java) — blob `b0dc35dd2df590eb4516b315990f9ac6ff241922`
- [affix/ItemAffixes.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/ItemAffixes.java) — blob `b45d01a37eb8112757ffcdef01c3c9ddd8a22a62`
- [mixin/ItemStackMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/mixin/ItemStackMixin.java) — blob `4b91ab4dee42d052c77d728d49ef16cd5a30b41e`

[Dossiê de recipes, consumers host, revisões, inventário e reprodução](../EVIDENCE-8.9.0-ITEM-ACTIONS.md). Reuso de evidência estática, sem nova execução física, sem alegação de igualdade de configs/datapacks ou paridade binária. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Fail-closed.

## Contraste de versão — 8.8.0 declarada na modlist

A fonte oficial 8.8.0 não contém a regra terminal descrita acima. [MaliceRecipe.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/recipe/MaliceRecipe.java) (blob `3b6f3d4beb8ac640ca010943ad1fe4a1b1c0fc03`) exige base count=1, sigil e pelo menos dois afixos válidos dependentes de nível, inclusive quando todos estão no máximo. [AffixHelper.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixHelper.java) (blob `50ac0fa4a9fbe99f241c9b114f2703ed6f3fe3ed`) usa XoroshiroRandomSource(seed), seleciona dois índices distintos na lista filtrada, promove o primeiro para nível 2 e SEMPRE reseta o segundo para nível 0. Não há chance de preservar o segundo, nem preferência pelo último abaixo de 2, nem bloqueio de item completamente maximizado. O comentário histórico que cita 1.5 e remoção não corresponde às instruções do método. O contador touched_by_malice aumenta em 1, seed é renovado e a mensagem inclui o buff e o afixo resetado com seu nível anterior. A rota de marker/craft/tick e builder possui blobs iguais entre as duas fontes (ItemStackMixin `4b91ab4dee42d052c77d728d49ef16cd5a30b41e`, SmithingMenuMixin `4de80f0a6016901c9eaabb86a9488d3fedb9410d`, ItemAffixes `b45d01a37eb8112757ffcdef01c3c9ddd8a22a62`); os componentes marker e contador também têm declarações iguais em Apoth.java 8.8.0 (`7a26c869e82ba1376746dffa7c5a4822d19fd3f2`).

Para perks, não importar chance 0.033, restrição terminal nem sequência RNG 8.9.0 para a 8.8.0. Evidência diferencial de fonte, não nova identidade binária ou certificação integral 8.8.0. Preserva o certificado 8.9.0 existente e NO_MUTATION.

## Versão declarada 8.8.0 — contrato estático ativo

MaliceRecipe e AffixHelper 8.8.0 lidos; seção de contraste delimita escolha de dois índices distintos, níveis 2/0 e inexistência da exceção 8.9.0. Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Prova `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; histórico 8.9.0 preservado em `baef61e`. Não promove equivalência binária, hook mutador nem QA física. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
