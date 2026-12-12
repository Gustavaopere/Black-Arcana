# Configuração e sincronização do gerador

**Apothic Spawners 1.4.0** · `apothic_spawners:config` · parâmetros globais e payload de configuração · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Interpretação técnica da equipe. O servidor determina o preço de coleta, o conteúdo do bloco coletado, a chance de obter ovos e o tempo de proteção contra despawn. O cliente recebe dois dos cinco valores para consulta.

## Origem e consumidores

[`ApothicSpawners.setup(FMLCommonSetupEvent)`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ApothicSpawners.java#L35-L52) enfileira `lambda$setup$0` em ambos os lados. Chama [`ASConfig.load()`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASConfig.java) em @15 e registra o provider de mensagens em @41. Placebo 9.9.2 resolve `Configuration(String)` em `FMLPaths.CONFIGDIR/apothic_spawners.cfg`. As chaves oficiais abaixo ficam em `general`. Os offsets são as gravações estáticas em `load`.

| Chave e campo | Padrão e domínio solicitado | Consequência |
|---|---|---|
| Spawner Silk Level · `spawnerSilkLevel` @30 | 1, inteiro de −1 a 127 | −1 desliga a via nativa de [coleta](silk-touch.md). 0 dispensa nível positivo. Nos demais casos comparar o nível efetivo com o limiar. |
| Spawner Silk Damage · `spawnerSilkDamage` @48 | 100, inteiro de 0 a 100.000 | `playerDestroy` pede desgaste adicional de D − 1 na mão principal apenas se elegível e D > 1. D = 0 não reembolsa desgaste do host. |
| Capturing Drop Chance · `capturingDropChance` @66 | 0,005, float de 0,001 a 1 | [Capturing](../enchantments/capturing.md) compara amostra em [0,1) com nível × valor. O produto pode exceder 1, sem remover os filtros de alvo e ovo. |
| Spawners Drop Empty · `spawnersDropEmpty` @80 | falso, booleano | Se verdadeiro, `getDrops` limpa potenciais, próximo spawn e atraso na rota qualificada antes de salvar o item. |
| Entity Despawn Delay · `entityDespawnDelay` @100 | 600 ticks, inteiro de 0 a 24.000 | [Despawn](despawn.md) testa idade ≤ limite, condicionado à origem e à exceção em pacífico. Zero ainda inclui idade zero. |

Os leitores de Placebo limitam os inteiros e os floats finitos, devolvendo o padrão em erro de conversão. `Property.getBoolean` usa o padrão para texto inválido. A validação numérica não deve supor que todo float é finito. Se o literal `NaN` alcançar `Float.parseFloat`, a conversão o aceita, `Floats.constrainToRange` por min/max preserva NaN e `fcmpg/ifge` em `handleCapturing` exclui o sucesso. O arquivo efetivo é **NÃO VERIFICADO**. `hasChanged()` condiciona `save()` em @111. Limitar o retorno não garante reescrever na mesma hora o valor textual fora da faixa.

## Reload e rede

- No servidor, `Placebo.serverReload(AddReloadListenerEvent)` instala o listener que publica `ResourceReloadEvent`. [`ASEvents.reload`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASEvents.java#L147-L166) verifica o lado e chama `load` em @10. As próximas consultas veem os campos atuais. O reload não reverte itens obtidos ou sorteios já processados.
- Em `OnDatapackSyncEvent`, `ASEvents.sync` usa `PacketDistributor.sendToPlayer` (@22) para o jogador presente, senão `sendToAllPlayers` (@39). Novo `ConfigPayload()` captura nível Silk e chance, nessa ordem. Em `<clinit>`, ID local `config` @4, `VAR_INT` @15, `FLOAT` @23 e composição @36.
- `ASConfig$ConfigPayload$Provider` define protocolo PLAY, fluxo CLIENTBOUND e versão textual 2. Placebo `PayloadHelper.registerPayload` rejeita duplicata ou registro tardio. `registerProviders` encaminha ao registro de rede e fecha a fase. Defaults de `PayloadProvider` são obrigatório e MAIN. `PayloadHelper$PayloadHandler.handle` verifica fluxo e protocolo e agenda o handler. O `Provider.handle(ConfigPayload,IPayloadContext)` escreve só esses dois campos estáticos em @4 e @11, sem autorização de ação ou atualização C2S. [JEI](inspection.md) consulta esses valores ao registrar informações. Atualização visual de uma tela já aberta é NÃO VERIFICADO.

## Contrato para perks

O alvo da configuração é a instância do mod, sem owner, vínculo por dimensão, NBT por jogador ou duração individual. Os campos de custo, chance e tempo são **globais**. Origem de dano, projétil, área, mana e cooldown próprios são N/A no carregamento. Os eventos de reload e sync são fronteiras reais para observação. Escrever campos globais para uma perk local afetaria outros usuários. Uma hipótese de extensão precisaria resolver o jogador no consumidor nativo por operação e deduplicar Mastery no RPG Skill Tree. Black Arcana preserva a autoridade do servidor e Enshrouded só exibe dados confirmados.

Conferir os dois JARs pelo [roteiro](../EXACT-1.4.0-N2-SCOPE.md) e [manifesto](../EXACT-1.4.0-N2-EVIDENCE.json). Repetir `javap -p -c -s -classpath "$PLACEBO" dev.shadowsoffire.placebo.config.Configuration`, em especial `getInt` @58/74/88 e `getFloat` @61/72/94 nas sobrecargas de sete argumentos. Em servidor, testar login isolado, reload com dois jogadores, valores extremos, cliente divergente e reabertura de JEI.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
