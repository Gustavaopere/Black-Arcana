# Initial Health · Vida Inicial

**Apothic Spawners 1.4.0** · `apothic_spawners:initial_health` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.initial_health` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Escala os pontos de vida já presentes em cada criatura. A finalização da espécie pode substituir o resultado.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `INITIAL_HEALTH` em `<clinit>` @187 no registro `apothic_spawners:spawner_stat`. `PercentageStat(1F)` e `Codec.floatRange(-1,1)`. O fator padrão é 100%. Na direta, `max(0.20, F − 0.05)` e na inversa `min(1.0, F + 0.05)`, em frações da vida atual. Cada fórmula aplica só seu limite. Aritmética float. `PercentageStat.applyModifier` escreve antes de verificar `abs(F antigo − F novo) > 0,0001` (@55). Uma diferença residual pode ser gravada sem sinalizar sucesso. O codec limita os valores serializados. O setter genérico não impõe os dois limites das receitas.

A edição original usa `minecraft:pointed_dripstone` na [receita direta](../modifiers/initial-health.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/initial-health-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:initial_health_spawner_rune` com passo **0,16** em cada sentido, mesmo piso 0,20 e teto 1 nas respectivas direções. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

No [ciclo normal](../systems/spawn-cycle.md), `ApothSpawnerTile$SpawnerLogicExt.serverTick(ServerLevel, BlockPos)` percorre raiz e passageiros já presentes (@558) depois da colisão, leitura da entidade e limite local. O efeito vem **antes** da validação de posição da raiz mob (@639), da finalização (@712) e da tentativa de inserção (@739). Um veto posterior pode descartar a tentativa. No host `ServerLevel.tryAddFreshEntityWithPassengers`, UUID já carregado retorna falso. O retorno verdadeiro após delegar não confirma a admissão de cada passageiro. A [instabilidade](../systems/instability.md) segue outro ciclo.

A rotina `lambda$serverTick$2(Entity)` lê o fator F em @99 e só atua se `F != 1.0F` e o destinatário for `LivingEntity`. Em @130–147 lê `getHealth()`, volta a ler F, usa `fmul` e chama `setHealth(float)`. No host básico, **H gravada = clamp(H atual × F, 0, H máxima atual)**. Exemplo com 8 de 20 pontos e F = 0,5 dá 4. Não há arredondamento inteiro, gasto de absorção, evento de ataque, fonte de dano, estatística de cura, mudança de vida máxima ou autor de abate nessa chamada. Valores negativos válidos para o codec, se obtidos externamente, levam a zero no setter básico. Isso não prova a execução de uma morte com drops.

A escrita em `DATA_HEALTH_ID` é sincronizada pela entidade. `LivingEntity.addAdditionalSaveData/readAdditionalSaveData` persistem `Health` como float. O multiplicador do bloco não acompanha o mob. A leitura posterior ou cópia de NBT usa a vida resultante, sem nova multiplicação por esse stat.

Um caso em que o valor pode ser perdido é `Slime.finalizeSpawn` @55 no host. Para NBT de entidade contendo só o id textual, se o evento permitir a finalização padrão, chama `setSize(j, true)` com j em 1, 2 ou 4. O setter ajusta a base de vida máxima para j² e @84 chama `setHealth(getMaxHealth())`. Assim, a leitura depois do spawn pode divergir do valor em @147. O próprio evento de finalização também pode influir.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:initial_health` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Uma perk de vida inicial teria de definir o momento da leitura, preservar o clamp e inspecionar a vida final, especialmente em entidades que recalculam atributos. Não converter redução de HP em dano, XP ou Mastery de ataque. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L379-L432) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Testar vida parcial via NBT, limites do fator, saturação com float próximo do piso, passageiros, slime com id isolado e com dados adicionais. Medir antes e depois da finalização e após reload.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
