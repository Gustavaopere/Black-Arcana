# Boss Summoner — item/mecânica

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada, escopo stock.**

## Identidade e proveniência

Provider apotheosis, registry minecraft:item, resource ID `apotheosis:boss_summoner`. [item/BossSummonerItem.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/item/BossSummonerItem.java) — blob `55435217053b08e1a274174c02f599111885d96d`; registro [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java), blob 8d769dc50cccffe83e668564c94b743c0dbbdd35. Minecraft 1.21.1 / NeoForge 21.1.250 de referência / Java 21. Apotheosis-1.21.1-8.9.0.jar SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e, [prova física anterior](../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Modlist e dossiê publicados ainda 8.8.0; não afirmar instalação atual ou paridade binária desta rota.

## Ativação, alvo e custo

Item registrado em Apoth.Items.BOSS_SUMMONER. BossSummonerItem.useOn(UseOnContext):InteractionResult é ação de bloco, não cast. Cliente retorna SUCCESS sem gerar. No servidor, obtém ctx.getPlayer (não há guarda explícita null nesta rota), GenContext.forPlayer(player) usa RNG, world tier, luck, dimensão, bioma na posição do jogador e stages. InvaderRegistry.getRandomItem(ctx) filtra Constraints e peso efetivo max(0,w+round(luck*q)); pool sem candidato retorna FAIL sem consumir. Não é o fluxo ApothMobEvents.trySpawnInvader: não chama explicitamente a chance natural, BasicBossData.canSpawn, superfície ou cooldown por cluster.

Posição inicial clickedPos.relative(clickedFace); testa world.noCollision com AABB declarativa do perfil deslocada até a posição. Se falhar tenta uma posição um bloco acima; segundo teste negativo retorna FAIL. Não é raycast além do uso do host, não busca radial, não garante dimensões reais do mob ou posição de passageiros. Sem mana, charges ou cooldown próprio. Uma unidade do stack é retirada com shrink(1) após tentativa de inserção, sem guarda de creative no método; não há teste do resultado de inserção antes do consumo.

## Efeitos, parâmetros, autoria e estado

Invader.createBoss(ServerLevelAccessor,BlockPos,GenContext):Mob delega a overload com raridade null, carrega NBT do tipo, sorteia raridade e stats, equipamento/afixos, vida e loot anexado. Posiciona centro X/Z +.5, Y do bloco; yaw RNG, eventual montagem conforme basicData. Não finaliza spawn nem suporta entidades auxiliares nessa rota (TODO upstream). Reutilizar [contratos de Invaders](../INVADERS-RANGED-8.9.0.md) e [inventário](../INVADERS-8.9.0.md). Chama boss.setTarget(player) e addFreshEntityWithPassengers(boss) antes do consumo; alvo pode ser recusado/substituído pelo host/eventos e Brain não é necessariamente Mob target comum. Não cria vínculo owner/domesticação ou atribuição de dano ao usuário. O perfil selecionado é uma identidade independente já catalogada; o Summoner é a ação de invocação manual separada, sem duplicar ficha de boss. Sem dano direto, projétil, duração ou AOE de ataque próprio. Estado persistente do invader fica sob seu contrato original.

## Interoperabilidade

Fronteiras observáveis: useOn, GenContext, InvaderRegistry, createBoss, setTarget e inserção; candidatos conceituais de parâmetros: seleção, geometria de tentativa e custo do item. Não contornar autoridade de spawn, colisão, eventos ou consumo; não autorizar spawn sem custo nem supor rollback. Sem hook mutador homologado.

## Validação e limites

- [tiers/GenContext.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/GenContext.java) — blob `a0c86979a54a3ecc34ce4d36b02b2049f618e103`
- [mobs/registries/InvaderRegistry.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/mobs/registries/InvaderRegistry.java) — blob `7b70853d9a59f547cd625e9799b49e03b30d1287`
- [mobs/types/Invader.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/mobs/types/Invader.java) — blob `0ec3e90b6d59db937c62139c388231cecf41ea66`

[Dossiê de recipes, consumers host, revisões, inventário e reprodução](../EVIDENCE-8.9.0-ITEM-ACTIONS.md). Reuso de evidência estática, sem nova execução física, sem alegação de igualdade de configs/datapacks ou paridade binária. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Fail-closed.

## Versão declarada 8.8.0 — contrato estático ativo

Registro BOSS_SUMMONER confirmado em Apoth.java 8.8.0; BossSummonerItem e GenContext/InvaderRegistry iguais. Invader.java 8.8.0 blob 6f46c81c3a3fb517702fb5af2f69f34f5abd2f50: initBoss chama rules.cursed() sem guarda de null; se rules ausente no ramo guaranteed, falha antes de marcar boss, setTarget, inserção e shrink do Summoner. Não confundir com Boss Spawner, que já consumiu o bloco. Seleção e equipamentos seguem pools 8.8.0, não os novos registros 8.9.0.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
