# Boss Spawner

**✅ Contrato técnico estático — escopo da fonte pinada.**

## Identidade e proveniência

Provider apotheosis, `apotheosis:boss_spawner` (Block e BlockEntityType server ticking), Apotheosis 8.9.0 / MC 1.21.1 / NeoForge / Java 21. Fonte release `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; identidade física anterior SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada ainda 8.8.0. [Dossiê](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md).

## Ativação e parâmetros

`BossSpawnerBlock.BossSpawnerTile.serverTick(Level,BlockPos,BlockState)` verifica `ticks++ % 40 == 0` (primeiro tick e cada 40 ticks). Busca EntityType.PLAYER em AABB de bloco inflado em (8,8,8), filtro NO_CREATIVE_OR_SPECTATOR, usa primeiro stream, não distância euclidiana mínima. Sem jogador não consome bloco. Registro de bloco strength(-1,3600000), requiresCorrectToolForDrops, noLootTable; tipo ticking SERVER.

## Efeitos, estado e consumidores

Ao jogador elegível, substitui bloco por AIR antes de sortear invader. `GenContext.forPlayerAtPos` usa RNG do nível, tier/luck/stages do jogador e biome da posição; se holder item não bound seleciona `InvaderRegistry.getRandomItem(ctx)`, caso contrário usa holder explicitamente definido (sem novo filtro). Null registra erro e retorna com bloco já consumido. `Invader.createBoss(ServerLevelAccessor,BlockPos,GenContext)` cria entidade ou montaria; tile chama setTarget(player), setPersistenceRequired e ServerLevel.addFreshEntityWithPassengers; não testa sucesso desse método. Não promete persistência de todos passageiros ou seleção de todos alvos. NBT boss_item string do holder, save/load; ticks não persistido neste código. `setBossItem(DynamicHolder<Invader>)` parametriza seleção, sem hook de perk homologado. Ver fichas de invaders para stats/gear/loot. Ativação distinta de Boss Summoner e spawn natural.


## Interoperabilidade e validação

Não é conjuração do jogador; custos, mana, cooldown de perk, dano ou status próprios: não aplicáveis. Authority do servidor/provider e host; intervenção conceitual em parâmetros de geração/ativação, não API mutadora homologada. Não duplicar spawn nem loot. `NO_MUTATION`, fail-closed, `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova inspeção binária, confirmação de overrides ou execução. Reproduzir pelas classes e recursos fixados no [dossiê](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md).

## Versão declarada 8.8.0 — complemento de fonte

O tile e sua ativação mantêm o mesmo corpo. Na 8.8.0 Invader.initBoss pode lançar NPE se rules nulo no ramo de slot garantido; bloco já consumido, sem rollback demonstrado. A 8.9.0 corrige este acesso. Ver [prova diferencial](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md#complemento-880--fronteira-causal-de-worldgen-e-spawner). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática de certificado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; não prova equivalência binária ou configuração instalada.
