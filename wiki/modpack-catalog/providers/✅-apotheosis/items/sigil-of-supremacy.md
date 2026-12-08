# Sigil of Supremacy — item/mecânica

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada, escopo stock.**

## Identidade e proveniência

Provider apotheosis, registry minecraft:item, resource ID `apotheosis:sigil_of_supremacy`. [recipe/SupremacyRecipe.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/recipe/SupremacyRecipe.java) — blob `f2d221662370184177381138fe7540d32176f5ac`; registro [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java), blob 8d769dc50cccffe83e668564c94b743c0dbbdd35. Minecraft 1.21.1 / NeoForge 21.1.250 de referência / Java 21. Apotheosis-1.21.1-8.9.0.jar SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e, [prova física anterior](../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Modlist e dossiê publicados ainda 8.8.0; não afirmar instalação atual ou paridade binária desta rota.

## Ativação, alvo e custo

Item TooltipItem em Apoth.Items. Smithing apotheosis:supremacy, SupremacyRecipe.matches exige base count=1, adição Sigil of Supremacy e AffixHelper.hasAffixes(base) (mapa resolvido não vazio, depende de rarity vinculada e registry). Não testa se já está acima de 1.5 ou se todos os afixos são level-independent. Template vazio; onTake consome uma unidade de sigil e substitui base pelo resultado. Sem mana, charges, cooldown, alvo vivo, projétil, dano ou AOE próprio.

## Efeito e parâmetros

assemble copia base, AffixHelper.applySupremacy(ItemStack):void lê Components.AFFIXES ou EMPTY; se vazio retorna; para cada chave no mapa de affixes armazenado (não somente stream de válidas), Builder.upgrade(affix,1.5F) usa merge max com clamp 0..Affix.MAX_LEVEL=2.0. Assim L'=max(L,1.5), não redução de L>1.5 nem multiplicação de valor por 1.5. Níveis independentes podem receber número armazenado sem mudar seu efeito. Não escolhe afixo novo, não altera rarity/gemas, não usa seed de reforge, não grava touched_by_malice. AFFIXES persistente/networked; cache de consumidores lê AFFIXES/RARITY. Efeitos finais dependem de cada contrato e de configuração; extrapolação da curva do afixo não é linear por definição. onCraft toca som MALICE com pitch .8+.4*nextFloat, não altera stack adicionalmente; rota normal ou quickmove usa o assemble já modificado.

## Autoria, estado e interoperabilidade

Jogador opera smithing; nenhum owner de ataque novo. SupremacyRecipe.matches/assemble, AffixHelper.applySupremacy, ItemAffixes.Builder.upgrade são fronteiras observáveis; nível mínimo, custo e consumidores individuais podem ser relevantes à progressão. Não promover capacidade acima do máximo e não aplicar novamente efeitos após transformação. NO_MUTATION.

## Validação e limites

- [affix/AffixHelper.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixHelper.java) — blob `63ccb553164728a43601f16cf4a0dcaabb2a9772`
- [affix/ItemAffixes.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/ItemAffixes.java) — blob `b45d01a37eb8112757ffcdef01c3c9ddd8a22a62`
- [affix/Affix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/affix/Affix.java) — blob `b0dc35dd2df590eb4516b315990f9ac6ff241922`

[Dossiê de recipes, consumers host, revisões, inventário e reprodução](../EVIDENCE-8.9.0-ITEM-ACTIONS.md). Reuso de evidência estática, sem nova execução física, sem alegação de igualdade de configs/datapacks ou paridade binária. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Fail-closed.

## Versão declarada 8.8.0 — contrato estático ativo

SupremacyRecipe e ItemAffixes invariantes; receita stock igual, registro confirmado. Comparação direta AffixHelper 50ac0fa→63ccb55 mostra alterações apenas Malice, não applySupremacy: mínimo 1.5, cap 2, sem reset ou seed Malice.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
