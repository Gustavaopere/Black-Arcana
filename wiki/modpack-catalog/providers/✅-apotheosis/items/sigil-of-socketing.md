# Sigil of Socketing — item/mecânica

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada, escopo stock.**

## Identidade e proveniência

Provider apotheosis, registry minecraft:item, resource ID `apotheosis:sigil_of_socketing`. [socket/AddSocketsRecipe.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/AddSocketsRecipe.java) — blob `52f1a72135469db490b5ef7802d22f8a13e0bb1c`; registro [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java), blob 8d769dc50cccffe83e668564c94b743c0dbbdd35. Minecraft 1.21.1 / NeoForge 21.1.250 de referência / Java 21. Apotheosis-1.21.1-8.9.0.jar SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e, [prova física anterior](../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Modlist e dossiê publicados ainda 8.8.0; não afirmar instalação atual ou paridade binária desta rota.

## Ativação, alvo e custo

Item registrado como TooltipItem. Receita stock apotheosis:sigil_add_sockets, serializer apotheosis:add_sockets; input apotheosis:sigil_of_socketing, max_sockets=2. AddSocketsRecipe.matches(SmithingRecipeInput,Level):boolean requer LootCategory.forItem(base) != NONE, SocketHelper.getSockets(base)<max e Ingredient.test(addition). ApothSmithingRecipe usa template vazio e base elegível; indices template=0, base=1, addition=2. Não exige raridade nem verifica se base tem gemas. Custo no onTake nativo: decrementa 1 de cada input não vazio; devolve stack resultante, não um socket separado. N/A mana, cooldown, charges, dano, projétil, AOE ou alvo vivo.

## Efeitos e fórmula

assemble copia base, vazio → EMPTY; calcula n=SocketHelper.getSockets(out)+1 e chama setSockets(out,n). Codec max_sockets 0..16; stock max=2 é gate de matches, não clamp do resultado do evento. SocketHelper.getSockets lê Components.SOCKETS default 0, publica GetItemSocketsEvent e usa retorno do evento; setSockets grava clamp(n,0,16). Portanto quantidade efetiva consultada após evento pode diferir da persistida, e modifiers externos podem afetar decisão ou resultado; não equivale a desbloquear 16 via sigil. Não insere gemas nem altera os seus conteúdos. getGemsImpl usa quantidade efetiva, retorna EMPTY se <=0/stack vazio/categoria NONE; limita leitura aos slots efetivos, GemInstance validada por holder/categoria/pureza/slot. Consumidores de atributos, dano, status e loot são SocketedGems.streamValidGems, conforme [dossiê das gemas](../GEMS-CORE-8.9.0.md), não efeito ofensivo inerente ao sigil.

## Estado e interoperabilidade

Components.SOCKETS persistente Codec.intRange(0,16) e network VarInt; SOCKETED_GEMS independente e persistente. Cache getGems depende de sockets e componentes. O proprietário é o jogador que realiza a transação, sem owner de dano. GetItemSocketsEvent é evento real de consulta, não autorização para modificar o resultado ou duplicar o consumo. AddSocketsRecipe.matches/assemble e SocketHelper.get/setSockets são fronteiras observáveis; eventual alteração de max_sockets, capacidade ou custo exige preservar comportamento e limite do provider.

## Validação e limites

- [socket/SocketHelper.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketHelper.java) — blob `66da47c3a2ab43a6ac575c4a6f21e263bd2e24c0`
- [util/ApothSmithingRecipe.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/util/ApothSmithingRecipe.java) — blob `927fdbbfea238af95fd7b8ddf5003352bfed3818`
- [socket/SocketedGems.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketedGems.java) — blob `86db132aeaa8a1bc0a6916463e211a2b0b62fe25`

[Dossiê de recipes, consumers host, revisões, inventário e reprodução](../EVIDENCE-8.9.0-ITEM-ACTIONS.md). Reuso de evidência estática, sem nova execução física, sem alegação de igualdade de configs/datapacks ou paridade binária. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Fail-closed.

## Versão declarada 8.8.0 — contrato estático ativo

AddSocketsRecipe, SocketHelper, ApothSmithingRecipe, SocketedGems invariantes; receita stock idêntica, registro item e ADD_SOCKETS confirmado em Apoth.java 8.8.0. Gate de categoria tem prova própria 8.8.0. Efeitos posteriores seguem gemas/afixos dessa versão.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
