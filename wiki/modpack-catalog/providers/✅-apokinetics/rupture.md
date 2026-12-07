# Rupture

**✅ Contrato técnico estático individual concluído (Nível 2).** Machine Gem de dano por contato, quebra e processamento. Não é magia autônoma.

Provider: Create: Apokinetics (`apokinetics`), 1.0.6, Minecraft 1.21.1 / NeoForge / Java 21. JAR oficial CF 1606442/8790422, 1.323.324 bytes, SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`, SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`. Mesma identidade registrada no dossiê físico da modlist #029. [Evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md) · [job Java 21](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47587885399/job/145887135337).

## Identidade e magnitude

`content.MachineGem.RUPTURE`, enum ordinal 11, defaultStrength=0,5 (`<clinit> @199–215`), `id()=rupture`, `gemId()=apokinetics:rupture`. Recurso data/apokinetics/gems/rupture.json (SHA-256 21bd367ec0a52242afbd3aaf97421d76ada0bab8522ec988d20ee9ded320e8b8) declara bônus apokinetics:machine e valores de pureza [0,375; 0,525; 0,6375; 0,75; 0,9; 1,125]. **Não são automaticamente valores efetivos:** MachineGemEffects.configuredValue(MachineGem,Purity,ItemStack):double lê AKConfig.gemValue e fator Rotation sem Quanta; AKConfig.defaultGemValue usa defaultStrength × defaultPurityScale, não o JSON, para não-recipe gems. Escalas declaradas 0,5/0,7/0,85/1/1,2/1,5 dão defaults runtime de 0,25/0,35/0,425/0,5/0,6/0,75 antes de strengthMultiplier e Rotation. A configuração efetiva do pack não foi lida.

`MachineGemEffects.bonus(BlockEntity,MachineGem):double @0–40` resolve target, confere compatibilidade, lê attachment AKRegistries.MACHINE_SOCKETS; overload (BlockState,MachineSocketData,MachineGem):double verifica enable e tipo não-recipe, coleta stacks ativos, combina valores e aplica eficácia da máquina. `combineGemValues(Iterable,MachineGem):double @37–264` filtra identidade, multiplica gemValue pela Rotation sem Quanta, soma saturante para Rupture (só Precision usa ramo chance, Ignition possui pesos próprios), aplica clamp. `applyMachineEffectiveness(BlockState,MachineGem,double):double` multiplica por MachineEffectiveness.forState (default 1 quando ausente), e aplica clamp novamente. AKConfig.clampCombinedEffect retorna 0 para NaN, <=0 ou teto<=0; caso contrário max(min(minConfig,maxConfig),min(maxConfig,x)).
`MachineCompatibility.accepts(BlockState,MachineGem):boolean @0–97` exige sistema de sockets e gem habilitados, bloco não desabilitado e presença da gem no conjunto configurado para o bloco. A lista exata default de máquinas e slots ainda exige interpretação do config e dos produtores do socket.

## Contato: trigger, filtros, dano e cooldown

`content.socket.MachineGemGameplayEvents.onEntityTick(EntityTickEvent.Post):void @22–353` filtra LivingEntity no servidor, socket system e Rupture enabled, base positiva, tickCount módulo intervalo=0, cooldown persistido <= gameTime. Inflaciona AABB da vítima em parâmetro configurado, enumera BlockPos.betweenClosed entre floor dos mínimos/máximos XYZ. Só consulta posições carregadas. `ruptureBonus(BlockEntity):double @0–45` exige KineticBlockEntity com velocidade diferente de zero, compatibilidade, e lê bonus Rupture. Para o primeiro candidato com B>0: solicita dano generic() de min(Float.MAX_VALUE,base×(1+B)), sem owner de jogador, via LivingEntity.hurt @323. Se aceito, grava ApokineticsRuptureCooldown=gameTime+cooldown em persistentData @329–349. Retorna após primeira tentativa mesmo se rejeitada (@352), não seleciona maior bônus nem soma todos os blocos. Não há projeção, mana, seleção por equipe ou cast nessa rota.

| AKConfig (<clinit> PC) | Default | Intervalo |
|---|---:|---|
| rupture.contactCheckIntervalTicks (1191–1202) | 5 ticks | 1–72000 |
| rupture.baseContactDamage (1214–1225) | 1 HP | 0–1000000 |
| rupture.contactDamageCooldownTicks (1237–1249) | 20 ticks | 0–72000 |
| rupture.contactBoundsInflation (1261–1274) | 0,08 bloco | 0–16 |

Para B=0,5 e defaults, pede 1,5 HP antes de mitigação/aceitação do host. Dano efetivo não é garantido. Cooldown zero não elimina cadence do tick.

## Demais efeitos e consumidores

`MachineGemRuntime.adjustRuptureDamage(BlockEntity,float):float`, `adjustMovingRuptureDamage(MovementContext,float):float`, `adjustCrusherRuptureDamage(BlockEntity,float):float`, `adjustBlockBreakSpeed(BlockEntity,float):float` e `adjustMovingBlockBreakSpeed(MovementContext,float):float` mantêm input quando fonte nula/base<=0; caso contrário passam base e fator 1+B ao scaleSigned, usando bonus de bloco, movimento ou par crusher.
`adjustCrusherCrushingSpeed(BlockEntity,float):float @0–108` preserva input não positivo, percorre crusherWheels; roda overstressed retorna 0; obtém maior abs(theoreticalSpeed)/50, usa caminho de escala com 1+bonus(VELOCITY)+bonus(RUPTURE). `mixin.CrushingWheelControllerBlockEntityMixin.apokinetics$combinePairVelocity(F)F @0–8` chama adjustCrusherCrushingSpeed; `apokinetics$applyRuptureToCrusherDamage(F)F @0–8` chama adjustCrusherRuptureDamage. Necessário distinguir processamento, dano de contato fallback e dano do crusher; não atribuir a jogador pelo socket.

## Interoperabilidade e pendências

Apokinetics controla bonus/cooldown/solicitação de contato; Create possui máquinas e callbacks nativos; Minecraft liquida hurt. Perks podem consultar B, geometria e cadence, mas risco de double-processing nos caminhos nativos e fallback. Falta conferir binding de eventos/mixins, scaleSigned, agregação crusherBonus, movingContextBonus, configuração default de slots e consumer de quebra/movimento. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Não promover certificado sem fechar esses pontos materiais.

## Bindings de dano e quebra confirmados — quarta passagem

Job 145889777709: DrillBlockMixin envolve Entity.hurt(DamageSource,F)Z em lambda$entityInside$0; SawBlockMixin em lambda$entityInside$1, ambos require=0. Preservam entidade, DamageSource e retorno booleano, modificam somente float via adjustRuptureDamage @18. BlockBreakingMovementBehaviourMixin.damageEntities envolve mesmo hurt via adjustMovingRuptureDamage @19; getBlockBreakingSpeed RETURN cancellable modifica retorno @6–12. BlockBreakingKineticBlockEntityMixin.getBreakSpeed RETURN cancellable usa adjustBlockBreakSpeed @9–15. CrushingWheelControllerBlockEntityMixin.tick ModifyArg index=1 do hurt, require=0 expect=1; velocidade do crusher é leitura ordinal 1 do campo crushingspeed:F. Ver [Velocity](velocity.md) para par, deduplicação e fórmula de processamento.

Job 145887135337: movingContextBonus(MovementContext,MachineGem)D @0–33 retorna 0 se blockEntityData ausente/gema desabilitada, senão lê socketsFromBlockEntityData e usa bonus(context.state,data,gem). socketsFromBlockEntityData @0–81 tenta decodeSocketAttachment do composto raiz, depois de cada composto filho imediato; primeiro resultado válido vence, não busca recursiva arbitrária. Assim o contexto móvel depende da cópia de NBT e BlockState do movimento, não de BE de uma posição arbitrária atual. O dano nativo não é o fallback genérico do tick e não compartilha necessariamente o cooldown ApokineticsRuptureCooldown. Não deduzir soma efetiva (hurt e imunidade do host). Matriz default aceita mechanical_drill, mechanical_saw e crushing_wheel. Falta a prova de annotation/registro do evento EntityTick no job novo e fechamento de decodeSocketAttachment. Estado ainda parcial; não alterar comportamento.

## Decodificação do attachment móvel — quinta passagem

Job 145887135337, `MachineGemRuntime.decodeSocketAttachment(CompoundTag):MachineSocketData @0–95`: tenta primeiro tag direta `apokinetics:machine_sockets`, usa MachineSocketData.CODEC.parse(NbtOps.INSTANCE,tag).result().orElse(null); somente se a tag direta estiver ausente procura a chave homônima no composto `neoforge:attachments`. Tag direta presente mas inválida resulta null nessa chamada, sem tentar o composto aninhado nessa mesma chamada. O consumidor socketsFromBlockEntityData acima tenta raiz e compostos filhos imediatos separadamente. Decodificação não inventa slots e não consulta owner de jogador. Resta prova do binding de evento no job de evidência; não promover certificado até fechamento.

## Evento compartilhado — sexta passagem

[job 146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326) confirma corpo de MachineGemGameplayEvents.onEntityTick(EntityTickEvent.Post)V e a assinatura JVM (Lnet/neoforged/neoforge/event/tick/EntityTickEvent$Post;)V. Antes do ramo LivingEntity de Rupture, @18 despacha ItemEntity para MomentumProcessing.tickMomentumItem. ANNOTATIONS contém net.neoforged.bus.api.SubscribeEvent. A coleta filtrada não mostra inscrição da classe no event bus, de modo que a anotação sozinha não confirma registro automático no runtime. Permanecem independentes o dano nativo modificado e o fallback de contato; não inferir dupla aplicação aceita por Minecraft. Sem promover certificado até provar o vínculo material restante.

## Registro do evento e fechamento estático

Job 145889777709, bloco CLASS com.fishguy129.apokinetics.Apokinetics: construtor (IEventBus,ModContainer)V @73–78 lê NeoForge.EVENT_BUS, carrega MachineGemGameplayEvents.class e chama IEventBus.register(Object)V. Job 146198363326 confirma SubscribeEvent e onEntityTick(EntityTickEvent.Post)V, fechando a lacuna de registro. O ramo ItemEntity é Momentum, não novo efeito de Rupture. A rota LivingEntity, servidor, interval/cooldown, AABB e primeira tentativa de dano estão comprovados; o resultado de hurt determina gravação de cooldown, não promessa de dano aceito. A autoridade das outras rotas permanece no host, via modificadores de argumentos/retornos e dados do contexto móvel; a fórmula de crusher e agregação por par estão em [Velocity](velocity.md), a matriz e settlement de slots/clamps na [evidência comum](EXACT-1.0.6-CAUSAL-EVIDENCE.md). Não há mana, cast, owner pessoal obrigatório ou custo transacional adicional inerente ao bônus passivo; operação e custos das máquinas são nativos. A certificação cobre o contrato original e não a composição física com outros mods, nem autoriza alterações de mundo. Futuros pontos candidatos: B, dano base, cadence, inflação e chamadas de quebra, sempre com deduplicação/atribuição e fail-closed. As lacunas históricas de binding e decode foram resolvidas nas passagens acima. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
