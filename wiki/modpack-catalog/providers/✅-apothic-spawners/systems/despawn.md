# Proteção temporária contra desaparecimento

**Apothic Spawners 1.4.0** · `apothic_spawners` · regra de ciclo de vida · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Descrição editorial da opção oficial `general / Entity Despawn Delay`. O servidor pode impedir a remoção normal de um mob jovem cuja origem registrada é um gerador. A regra é um listener do barramento de jogo, sem ResourceLocation ou efeito de status próprio.

## Da origem ao teste de idade

1. No [ciclo normal][cycle], `ApothSpawnerTile$SpawnerLogicExt.serverTick` envia `MobSpawnType.SPAWNER` para `EventHooks.finalizeMobSpawnSpawner` depois do teste de posição. O booleano de finalização exige que o composto de entidade tenha exatamente uma chave e ela seja `id` do tipo string. O hook publica `FinalizeSpawnEvent` e só chama `mob.finalizeSpawn` se o evento não tiver sido cancelado e o booleano for verdadeiro. A tentativa de adicionar a entidade ao mundo é outra etapa.
2. A implementação base de `Mob.finalizeSpawn` grava o tipo recebido. NBT mais rico, cancelamento da finalização ou um override que não chegue à base podem deixar a origem ausente ou conservar uma origem carregada. O fluxo de [instabilidade](instability.md) chama `loadEntityRecursive` e tenta inserir sem essa finalização explícita. Não inferir a origem pelo local de criação, por passageiros ou pelo efeito visual.
3. No caminho normal do `ServerLevel`, a consulta de desaparecimento precede o tick da entidade. `Mob.checkDespawn()` começa por `EventHooks.checkMobDespawn(this)`, que publica `MobDespawnEvent` no servidor lógico. Uma classe que substitua essa rotina sem delegar pode não alcançar o evento.
4. [ASEvents.onDespawn(MobDespawnEvent)][event] sai sem alterar o resultado se a dificuldade for `PEACEFUL` **e** `mob.shouldDespawnInPeaceful()` retornar verdadeiro. `ASEvents.<clinit>` resolve esse método protegido em `Mob` via reflexão e `MethodHandle`. O resultado base de `Mob` é falso e o de `Monster` é verdadeiro. O listener não força a remoção nesse ramo.
5. Nos demais casos, `MobSpawnType.isSpawner(mob.getSpawnType())` aceita **SPAWNER e TRIAL_SPAWNER**. Tipo nulo, natural, de ovo ou de comando não passa. O teste não exige um gerador Apothic, posição original, proximidade de jogador, dono ou flag `modified`. Se passar e `mob.tickCount ≤ ASConfig.entityDespawnDelay`, o listener escreve `DENY`. Nos outros casos deixa intacto o resultado recebido.

A [configuração][config] pede inteiro de **0 a 24.000 ticks**, padrão **600** (30 s nominais a 20 TPS). Com esse valor, idades 599 e 600 entram, 601 sai. Com zero, o teste ainda inclui idade zero. A quantidade de consultas depende do processamento do servidor. `ServerLevel.tickNonPassenger` e `tickPassenger` incrementam a idade ao processar o tick. O teste não mede tempo real nem ticks desde a primeira consulta.

## Resultado final e concorrência

| Resultado após os listeners | Efeito no host NeoForge 21.1.250 |
|---|---|
| `DENY` | `setNoActionTime(0)` e retorno antecipado de `Mob.checkDespawn`. Zera a inatividade e preserva `tickCount`. |
| `ALLOW` | `discard()` e retorno antecipado. |
| `DEFAULT` | Prossegue no teste de pacífico e nas regras normais de persistência, distância e inatividade. |

A expiração não ordena o desaparecimento. No caminho base, para mob sem persistência obrigatória ou especial e com jogador encontrado, a distância quadrática acima do limite da categoria pode permitir remoção imediata por `removeWhenFarAway`. Categorias originais usam 128 blocos, exceto `WATER_AMBIENT` com 64. Há outra tentativa com `noActionTime > 600`, sorteio `nextInt(800) == 0`, distância acima de 32 blocos e o mesmo predicado. Distância abaixo de 32 zera a inatividade. São contadores distintos. A proteção não impede morte, descarte explícito, regras de outras classes ou descarregamento de chunk.

Um consumidor concorrente verificável é `dev.shadowsoffire.apotheosis.AdventureEvents.despawn` no [Apotheosis 8.8.0](https://cdn.modrinth.com/data/rqFWfVlz/versions/nEWTeHFF/Apotheosis-1.21.1-8.8.0.jar), SHA-256 `11848e1129595d1e9ac302679128364d2fedf2085d9539797c808a9929abf972`. Em `@6–94` pede `ALLOW` para `AbstractGolem` com idade **> 12.000**, marca persistente `apoth.boss`, jogador mais próximo encontrado e distância superior à de desaparecimento da categoria. As janelas de idade não coincidem no padrão de 600. Se o limite do provider for elevado acima de 12.000 e o mob também cumprir os demais requisitos, ambas as escritas podem ocorrer. O resultado depende da ordem final dos listeners.

## Persistência, autoria e integração

`Mob.addAdditionalSaveData` grava `neoforge:spawn_type` pelo nome quando presente. `readAdditionalSaveData` usa `MobSpawnType.valueOf` e remove a chave do composto se a leitura lançar exceção. `Entity.saveWithoutId/load` não persistem `tickCount` nessa rota base. Reconstruir uma instância com a mesma origem pode reabrir a janela de idade. A transferência de dimensão que cria outra entidade via `restoreFrom` também passa por save/load. O resultado do modpack após transferência ou reload é **NÃO VERIFICADO**.

A [configuração](configuration.md) é lida em cada evento pelo campo estático. O reload do servidor pode alterar o limiar para mobs existentes. `ConfigPayload` não sincroniza esse campo com o cliente. Custo, nível, chance própria, área, dano, projétil, cooldown e autoria de jogador são N/A para uma decisão automática por mob. Nenhum contador de Mastery é criado.

`MobDespawnEvent` é API real. O campo de configuração é global. Um eventual ajuste por perk dependeria de autoria separada, limitação de população, política de mundo e observação do resultado final, sem prolongar repetidamente a proteção em cada consulta. Black Arcana não deve reproduzir o teste nativo. RPG Skill Tree mantém a progressão, sem crédito por tick ou por sobrevivência inferida. Enshrouded pode apresentar uma estimativa condicionada à idade observada.

## Evidência e ensaios

[Reprodução comum](../EXACT-1.4.0-N2-SCOPE.md) · [Selo](../EXACT-1.4.0-N2-EVIDENCE.json). Desmontagem `javap -p -c -s` do provider em `serverTick@705/712`, `ASEvents.<clinit>@56–79`, `onDespawn@14–40/42–48/51–65`, `ASConfig.load@84–100`. No host, conferir `Mob.finalizeSpawn@88`, `Mob.checkDespawn@1`, `MobSpawnType.isSpawner@1/8`, `EventHooks.checkMobDespawn@20/65/76`.

Ensaiar 0, 600, 601 e 24.000 ticks, pacífico com mob passivo e hostil, gerador comum e de prova, origem nula, finalização omitida, reload de configuração, reconstrução de chunk, viagem entre dimensões e resultado divergente de outro listener. `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.

Para conferir as chamadas, defina `JAR` com o caminho da distribuição 1.4.0 e execute o comando abaixo.

```bash
javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.ASEvents' 'dev.shadowsoffire.apothic_spawners.ASConfig' 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'
```

[cycle]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L408-L424
[event]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASEvents.java#L176-L188
[config]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASConfig.java#L35-L48
