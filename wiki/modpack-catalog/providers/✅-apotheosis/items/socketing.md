# Socketing — apotheosis:socketing

## Identidade
Apotheosis 8.9.0; revisão `7dd7cec26830074f1745529eb8f1f533092733d0`; SHA-1 do artefato físico previamente registrado `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. A modlist publicada ainda indica 8.8.0. Contrato do código da release 8.9.0, não confirmação da instalação ou equivalência binária nova. Receita de smithing para inserção de gema. Independente do Sigil of Socketing (que amplia capacidade) e do Sigil of Withdrawal (que extrai). Não é um novo item.

## Comportamento
`SocketingRecipe.matches` delega ao `SocketHelper.canSocketGemInItem(ItemStack,ItemStack):boolean`; `UnsocketedGem.of` resolve holder e pureza efetiva limitada pelo mínimo. Exige gema vinculada, slot vazio/inválido, CanSocketGemEvent não cancelado, e Gem.canApplyTo: categoria suportada, bônus que suporta pureza e, se unique, ausência de outra gema válida da mesma identidade. Restrição dimensional de geração não é gate adicional da inserção. `socketGemInItem(ItemStack,ItemStack):ItemStack` revalida e retorna EMPTY se falhar. Copia base, força count=1, escolhe primeiro slot vazio/inválido, atualiza lista com GemInstance e grava SOCKETED_GEMS. Publica ItemSocketingEvent, cujo output pode ser substituído por cópia não vazia; não assume resultado original quando listener modifica. A leitura subsequente getGemsImpl normaliza count de gema a 1.

## Parâmetros e alvos
Base com capacidade disponível e gema no slot de adição; sem template. Seleção do primeiro índice livre; capacidade vem de SOCKETS e do caminho de leitura nativo. Pureza, categoria, unique e validade do holder são gates; bônus efetivo depende da ficha da gema. Nenhum alvo vivo, alcance, área, dano, duração ou cooldown próprios.

## Custos
Uma unidade de base e uma gema na retirada nativa do resultado, não na prévia. A base resulta em equipamento socketed, não destruição sem resultado. Nenhum mana/charge. Não emitir efeitos irreversíveis em assemble/preview: eventos podem ocorrer mais de uma vez durante recálculo.

## Integração e estado
`SocketingRecipe.matches/assemble`, `SocketHelper.canSocketGemInItem/socketGemInItem/getGemsImpl`, `Gem.canApplyTo`, `CanSocketGemEvent` (cancelável) e `ItemSocketingEvent` (output modificável). O estado persistente é SOCKETED_GEMS; consumidores posteriores de bônus permanecem no provider. NO_MUTATION. Nenhum hook mutador homologado; nenhuma QA física executada. A operação deve permanecer sob autoridade do menu/receita nativos; nunca simular clique, duplicar consumo, escrever componentes ou executar efeito a partir desta ficha.

## Validação
[SocketingRecipe](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketingRecipe.java), [SocketHelper](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketHelper.java), [Gem](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Gem.java), [receita JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/recipe/socketing.json). [Dossiê](../EVIDENCE-8.9.0-ITEM-PROGRESSION.md) e [contrato dos eventos/host](../EVIDENCE-8.9.0-ITEM-ACTIONS.md).

## Versão declarada 8.8.0 — contrato estático ativo

SocketingRecipe, SocketHelper, Gem, GemInstance, SocketedGems e eventos invariantes; receita stock igual e serializer SOCKETING confirmado. Gate de categoria 8.8.0 certificado; usar bônus 8.8.0, sem prometer equivalência de efeitos novos 8.9.0.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
