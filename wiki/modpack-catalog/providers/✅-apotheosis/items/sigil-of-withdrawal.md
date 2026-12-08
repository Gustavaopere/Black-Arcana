# Sigil of Withdrawal — item/mecânica

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada, escopo stock.**

## Identidade e proveniência

Provider apotheosis, registry minecraft:item, resource ID `apotheosis:sigil_of_withdrawal`. [socket/WithdrawalRecipe.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/WithdrawalRecipe.java) — blob `272b5ff7e152514e0106f6f0ef3166462c88c33e`; registro [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java), blob 8d769dc50cccffe83e668564c94b743c0dbbdd35. Minecraft 1.21.1 / NeoForge 21.1.250 de referência / Java 21. Apotheosis-1.21.1-8.9.0.jar SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e, [prova física anterior](../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Modlist e dossiê publicados ainda 8.8.0; não afirmar instalação atual ou paridade binária desta rota.

## Ativação, alvo e custo

Item registrado TooltipItem. Receita resource ID apotheosis:widthdrawal (grafia literal no JSON), serializer apotheosis:withdrawal. WithdrawalRecipe.matches(SmithingRecipeInput,Level):boolean exige base count=1, adição Sigil of Withdrawal e pelo menos uma GemInstance válida em SocketHelper.getGems(base). Validade: holder bound, getBonus(category,purity) presente, slot != -1. Não exige que todas as gemas estejam válidas. Template vazio, uma unidade de sigil e base substituída na transação nativa. Sem mana, cooldown, charges, dano, alvo vivo ou AOE.

## Efeito e ordem de processamento

assemble copia a base, vazio → EMPTY; setGems(out,SocketedGems.EMPTY) grava componente SOCKETED_GEMS vazio, não remove SOCKETS nem AFFIXES. Não devolve itens na prévia. SmithingMenuMixin injeta HEAD onTake e chama ReactiveSmithingRecipe.onCraft(Container,Player,ItemStack) antes de decremento nativo dos inputs; lê a base ainda presente, percorre SocketHelper.getGems(base), para cada gemStack não vazio chama player.addItem(stack), se falso Block.popResource no bloco do jogador. Iteração inclui também gems não vazias inválidas se existem no recorte de slots; só o gate inicial requer uma válida. getGemsImpl retorna EMPTY se categoria NONE/stack vazio/slots<=0, lê até min(slots efetivos, slots armazenados) e fixa count1. Slots armazenados fora do limite efetivo não são enumerados; limpar componente pode perder conteúdo oculto. Por fim limpa gems também no input para evitar repetição infinita. A rota de quickmove independe de output ser EMPTY porque usa input. Não afirmar transação atômica ou garantia de coleta; inventário cheio pode resultar drop.

## Autoria, estado e interoperabilidade

Jogador da mesa recebe gems; sem autoria de dano. Sockets e gemas têm componentes persistentes/networked separados; cache usa componentes e sockets efetivos (GetItemSocketsEvent). Remoção interrompe despacho futuro de SocketedGems conforme novo estado; efeitos já aplicados não são explicitamente revogados pelo Withdrawal. Fronteiras observáveis: matches/assemble/onCraft, SmithingMenuMixin, SocketHelper.setGems/getGems. Preservar ordem antes do decremento, custo e deduplicação; não usar assemble como gatilho de restituição. NO_MUTATION.

## Validação e limites

- [socket/SocketHelper.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketHelper.java) — blob `66da47c3a2ab43a6ac575c4a6f21e263bd2e24c0`
- [socket/gem/GemInstance.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemInstance.java) — blob `00b33e48e98d35b37e45968592ac8f51e05f7232`
- [socket/SocketedGems.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketedGems.java) — blob `86db132aeaa8a1bc0a6916463e211a2b0b62fe25`

[Dossiê de recipes, consumers host, revisões, inventário e reprodução](../EVIDENCE-8.9.0-ITEM-ACTIONS.md). Reuso de evidência estática, sem nova execução física, sem alegação de igualdade de configs/datapacks ou paridade binária. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Fail-closed.

## Versão declarada 8.8.0 — contrato estático ativo

WithdrawalRecipe, SocketHelper, GemInstance, SocketedGems e SmithingMenuMixin invariantes; receita widthdrawal idêntica e registros confirmados. Contratos de categoria e gemas 8.8.0 preservam gate/retirada, sem pressupor paridade dos bônus.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
