# Spawner Chain — proteção de item e progressão

> **Histórico — não aplicável à versão 8.8.0 declarada.** HISTÓRICO 8.9.0 — **a proteção adicional contra fogo/explosão**, e não a identidade do item, é exclusiva da versão posterior. O ID existe na 8.8.0 declarada como `TooltipItem`; não utilizar o contrato de proteção como ativo nessa versão.

**✅ Contrato técnico estático — escopo stock de fonte pinada Apotheosis 8.9.0.**

## Identidade e proveniência

Provider apotheosis, registry minecraft:item, ID `apotheosis:spawner_chain`, classe `dev.shadowsoffire.apotheosis.item.SpawnerChainItem` estende TooltipItem. Registro `Apoth.Items.SPAWNER_CHAIN`. Minecraft 1.21.1, NeoForge, Java 21. Fonte release 7dd7cec26830074f1745529eb8f1f533092733d0; JAR 8.9.0 identificado anteriormente por SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 e SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist publicada ainda 8.8.0, não reconciliada. [Dossiê e blobs](../EVIDENCE-8.9.0-SPAWNER-CHAIN-OPTIONAL-GATEWAYS.md).

## Ativação, condições, efeitos e parâmetros

`canBeHurtBy(ItemStack, DamageSource):boolean` é predicado de dano ao item, não ataque/cast. Retorna true somente se o superclass aceitar e a fonte não pertencer a DamageTypeTags.IS_FIRE nem IS_EXPLOSION. O contrato de IItemExtension documenta false como imunidade da entidade-item, e ItemStack.canBeHurtBy consulta esse predicado antes de FIRE_RESISTANT. Resultado não depende da magnitude de dano, nível, cooldown, alvo de combate ou owner. Não imuniza o jogador, não impede toda remoção, expiração, coleta ou perda por outras fontes. O item não altera os modificadores de spawner diretamente.

## Produção, custo e estado

O override stock apothic_spawners:gameplay/unstable_spawner declara 48–64 rolls uniformes do item, bonus_rolls 0. O consumidor pinado ApothSpawnerTile.detonateUnstable remove spawner, causa explosão e então solicita loot com origem no bloco; spawnUnstableLoot cria ItemEntity por stack não vazia com dispersão X/Z triangular de até 2 blocos em relação ao centro e Y de .5 a 1 bloco relativo à base. Velocidade horizontal em [-.2,.2), vertical [.2,.5). Sem owner atribuído nessa rota. A fonte da explosão é null; não atribuir dano ao portador. Sem garantia de drop em toda quebra; depende de detonação e loot table carregada. Craft 5 chains + 2 gem dust + 2 gem fused slate → 2 spawner runes quando apothic_spawners carregado; consumo posterior em [runas](../EVIDENCE-8.9.0-SPAWNER-RUNES.md). Sem mana, charges ou custo de ativação; nenhuma persistência customizada pela classe. O host mantém estado e lifecycle do item dropado.

## Interoperabilidade e validação

Fronteiras observáveis: predicado canBeHurtBy, ItemStack.canBeHurtBy, loot table override e consumidores de crafting; candidatos conceituais de perks incluem proteção de drops e rendimento de recursos. Não alterar explosão, loot ou pickup diretamente a partir deste contrato. [Fonte oficial](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/item/SpawnerChainItem.java) blob 947f34720766df7e46500c5f5aa82a5da2d3d008; [dossiê](../EVIDENCE-8.9.0-SPAWNER-CHAIN-OPTIONAL-GATEWAYS.md) registra produtores, consumidores, dados, hashes e comandos. A prova de API/patch host é da linha 1.21.1 pinada, não nova inspeção binária do NeoForge físico anterior; configs/datapacks/QA não verificados. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `STATIC_TECHNICAL_CATALOG_ONLY`, `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED`. Fail-closed.

## Contraste de versão — 8.8.0 declarada na modlist

[Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) (blob `7a26c869e82ba1376746dffa7c5a4822d19fd3f2`) registra o mesmo ID `spawner_chain` com TooltipItem::new, enquanto o blob 8.9.0 `8d769dc50cccffe83e668564c94b743c0dbbdd35` usa SpawnerChainItem::new. A classe específica só existe na árvore 8.9.0. Portanto a imunidade adicional a fogo/explosão pelo override de SpawnerChainItem.canBeHurtBy é exclusiva da rota 8.9.0; não afirmar que exista na 8.8.0 ou que toda fonte de proteção externa seja ausente. Identidade do item não é identidade do comportamento. A fonte 8.8.0 comprova esta fronteira de registro, não a totalidade dos consumidores do drop/craft. Sem transferência de certificado, nova inspeção binária ou QA. NO_MUTATION.

A revisão dirigida de 08/12/2026 confirmou também [TooltipItem.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/item/TooltipItem.java), blob `871a0a9200dd90b69df3cd259afd41a612dbed7f`: a classe base só acrescenta descrição ao tooltip; a subclasse GlowyTooltipItem só altera isFoil. O registro 8.8.0 usa a classe base, não a subclasse. Não há override próprio de canBeHurtBy. A inexistência da classe específica 8.9.0 não prova inexistência do item 8.8.0. O papel de insumo das runas e sua rota de loot permanecem componentes do subsistema de progressão; nenhuma nova identidade semântica ou certificação foi adicionada por esta correção.
