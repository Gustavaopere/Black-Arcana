# Elite Passenger Cloud Cleanup

**✅ Contrato técnico estático — descarte de nuvens passageiras de elite no evento de morte.**

## Identidade e proveniência

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte release 7dd7cec26830074f1745529eb8f1f533092733d0, JAR físico anteriormente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 / SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist #030 ainda declara 8.8.0; corpo do listener também confirmado na fonte 8.8.0. Nenhuma nova prova binária ou QA física. `AdventureEvents.removeCloudsOnDeath(LivingDeathEvent):void`. Marker `Elite.MINIBOSS_KEY = apoth.miniboss`; consumidor Entity.discard():void. Não é nova nuvem nem cast.

## Ativação e estado

ApothMobEvents.trySpawnElite (seleção nativa; ver dossiê de elites) escreve ID string em MINIBOSS_KEY e UUID do jogador em PLAYER_KEY. delayedEliteMobs(EntityJoinLevelEvent) no servidor resolve jogador e perfil e chama Elite.transformMiniboss(ServerLevelAccessor,Mob,GenContext):void; carrega passageiros do NBT de basic_data, tenta adicioná-los e startRiding(mob,true), depois initElite(Mob,GenContext):void sobrescreve apoth.miniboss com boolean true. Distinguir o marker intermediário string de marker final byte: CompoundTag.getBoolean delega getByte()!=0, string não é numérica e retorna false. Se inicialização falhar antes da escrita final, string não ativa o cleanup por si.

## Condições, targeting e efeitos

Listener LivingDeathEvent @SubscribeEvent(receiveCanceled=true), prioridade default. Se getBoolean(MINIBOSS_KEY) é true, percorre passageiros diretos de e.getEntity().getPassengers() e chama discard() somente para instanceof AreaEffectCloud. Não procura nuvens por distância, owner ou mundo; não recorre à árvore de passageiros; não descarta os demais tipos. Não exige que a nuvem tenha sido criada por Apotheosis. Listener não verifica isCanceled(): pode descartar passageiros mesmo se o evento de morte tiver sido cancelado por outro listener. A chamada descarta a entidade, não causa dano, cura, status, loot ou novo projétil; não remove efeitos já aplicados a terceiros. Nenhum custo, chance, cooldown, alcance ou duração independente. Quantidade é número de passageiros diretos elegíveis; sem valor fixo.

## Authority e validação

Manter decisão de morte no host, não chamar die/discard paralelamente, não presumir limpeza global de nuvens. Identidade do jogador de inicialização não equivale a autoria de dano. Marker persistente, sem inventar estado de rede adicional. [Dossiê](../EVIDENCE-8.9.0-BOSS-PROTECTION-DESPAWN-CLOUDS.md). PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Versão declarada 8.8.0 — contrato estático ativo

AdventureEvents 8.8.0 a932667f, removeCloudsOnDeath inalterado; ApothMobEvents e Elite invariantes, marker string/boolean e passageiros diretos preservados. Registro listener confirmado em Apotheosis.java; nenhum novo cast.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
