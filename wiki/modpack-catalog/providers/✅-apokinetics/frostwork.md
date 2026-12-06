# Frostwork — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação.

## Identidade e proveniência

- ID `apokinetics:frostwork`; membro `MachineGem.FROSTWORK`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Habilitação de processamento frio por ventilador. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/frostwork.json`, SHA-256 `dad9b2b751aa759420fb2f3e83faad9b8f7992d4c40c85b066a1cbfbe13f9940`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 1 / 2 / 3 / 4 / 5 / 6. DefaultStrength de código: 1 (níveis de receita). Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina.

`MachineGemEffects.recipeLevelValue` (`@0–29`) multiplica valor da pureza configurado pela Rotation sem Quanta. `maxRecipeLevel` (`@0–80`) escolhe maior contribuição e aplica clamp. `wholeRecipeLevel` (`@0–13`) retorna `max(0,floor(x+0,0001))`. `MachineGemRuntime.filterFanProcessingType` (`@0–81`) mantém o tipo se não for Frostwork ou se nível Frostwork>0; caso seja Frostwork sem nível, pesquisa tipos de ventilador do registro Create e retorna alternativa ou null. `adjustFanProcessingTime` (`@0–28`) substitui tempo base por `FrostworkFanProcessingType.processingTicks` quando tipo, stack e level são válidos.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

FrostworkFanProcessingType, AKFanProcessingTypes e AirCurrentMixin: regras de fonte fria, receita, quantidade, ingredientes e settlement ainda precisam dos corpos. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Fonte fria, efeitos de entidade e processamento — segunda passagem

[Job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), blocos CLASS/BINDING do bytecode SHA-exato. `registry.AKFanProcessingTypes.register(IEventBus)V` usa namespace apokinetics e literal frostwork; o tipo de processamento Create e o recipe type têm identidade `apokinetics:frostwork` em registries diferentes (não duas gemas). `content.frostwork.FrostworkFanProcessingType.isColdSourceState(BlockState)Z` @0–60 exige ENABLE_FROSTWORK, aceita AKTags.COLD_SOURCES ou string do ID de bloco presente em COLD_SOURCE_BLOCKS. getPriority()I retorna Integer.MAX_VALUE. AirCurrentMixin envolve FanProcessingType.getAt em rebuild/findAffectedHandlers e filtra por nível; em getFlowLimit, shouldAlwaysPass é estendido por OR com isColdSourceState. Os wrappers de tickAffectedEntities e tickAffectedHandlers instalam contexto do fan e restauram profundidade mesmo em exceção.

### Efeito sobre entidades

`affectEntity(Entity,Level)V` @0–22 rejeita cliente e não-LivingEntity. @23–72, se duration>0, solicita MobEffects.MOVEMENT_SLOWDOWN com amplificador configurado, ambient=false, visible=false; resultado de addEffect descartado, sem garantia de aceitação. Defaults: 25 ticks (1,25 s a 20 TPS), amplificador 0. @73–118, se incremento F>0, grava ticksFrozen=min(ticksRequiredToFreeze, (long)ticksFrozen+F); default 3 por chamada. Não há chamada direta hurt nesse método, e dano posterior por congelamento pertence ao host. Sem teste de equipe ou autoria de jogador no corpo; a geometria é fluxo do fan, não raio radial. O método não revalida nível da gema internamente: depende da seleção prévia do tipo de processamento. Portanto Frostwork não é apenas receita, também afeta entidades vivas.

### Receita e custo temporal

processingTicks(ItemStack,Level)I @0–103 obtém nível, busca receita simples ou tempo de receita participante; se tempo≤0 usa 100. Para tempo t positivo, aplica t×FROSTWORK_PROCESSING_TICKS/100; não finito ou ≥Integer.MAX_VALUE satura nesse máximo, senão max(1,ceil(resultado−1e-9)). Default config 100 (5–72000). findSingleRecipe testa nível, número de inputs e matches; findParticipatingRecipeTicks percorre receitas de múltiplos inputs aptas. collectNearbyInputs usa entidade primária e ItemEntities na AABB inflada pelo raio (default 1,65 bloco); filtro exige vizinho distinto, vivo, stack não vazia. tryApplyMultiIngredientRecipe tem cap default 64 crafts/completion, seleciona match e produz resultados, incluindo Yielding contextual; applyRecipe também adiciona Yielding e process(ItemEntity,ItemStack,Level) adiciona Precision. FanProcessingMixin envolve process para entidade solta e transportada, exigindo revisão de settlement para não duplicar preservação. Ainda faltam confirmar ordem de match, consumo por pilha, catálogo/tag de fontes e comportamento de todos os retornos. Sem certificar por mera existência dos consumidores.

## Settlement de receitas e separação de rotas — terceira passagem

Jobs 145887135337 e 145889777709 (CLASS/BINDING). AKConfig.<clinit>()V @928–962 estabelece coldSourceBlocks default: minecraft:ice, packed_ice, blue_ice, snow_block, powder_snow. A outra via é a tag de blocos do provider (data/apokinetics/tags/block/cold_sources.json, SHA-256 958d151a6b1dd50175a9449c5cb07f4d1860611c510337c30398b28746b45769); não tratar o conjunto default como enum fechado.

`tryApplyMultiIngredientRecipe(ItemEntity,int)List` @71–186 percorre receitas na ordem do RecipeManager, aceita primeira com mais de um ingrediente, nível exigido <= disponível e Match que consome a entidade primária. Sem match encerra. `match(AKProcessingRecipe,List)Match` @0–160 usa IdentityHashMap: para cada Ingredient na ordem da receita reserva uma unidade na primeira AvailableStack compatível com quantidade disponível superior à reservada; falha com null se qualquer ingrediente não casa. Não é busca combinatória ótima. Match não altera inventário até aplicação.

`Match.apply(RandomSource)List` e lambda @0–39: para cada reserva, calcula preservedContextInputRemainder(stack,n,RNG), guarda resultado não vazio e consome n. `AvailableStack.consume(I)V` @0–57 contabiliza consumo da primária em currentConsumed sem mutar sua stack diretamente; para vizinha, shrink(n), descarta entidade se vazia, senão setItem. availableCount()I subtrai currentConsumed apenas da primária; remainder()ItemStack @0–34 devolve somente saldo primário. Depois de cada craft, @194–363 aplica Match, remove entradas esgotadas, copia/mescla saídas, aplica Yielding e agrega sobras Precision. @372–403 retorna null se nenhum craft; caso contrário agrega saldo primário. Cap default 64 limita crafts multi por conclusão, não rota simples.

`process(ItemEntity,ItemStack,Level)List` @0–70 rejeita nível <=0; prioriza simples, gera resultados por unidade e faz uma passagem de Precision; só na ausência de simples chama multi. applyRecipe @0–76 copia resultados para cada unidade e aplica Yielding à lista agregada. FanProcessingMixin.apokinetics$preserveLooseFanInput @0–22 detecta Frostwork e retorna diretamente overload com entidade; @23–53 só para outros tipos chama operação original e addPreservedInput. Rota transportada chama process(ItemStack,Level) (somente receita simples, Optional.orElse(null)), depois addPreservedInput uma vez. addPreservedInput @0–65 preserva null, devolve lista original se resto vazio, senão acrescenta resto. Não duplicar Precision na rota solta Frostwork.

Inventário de recursos: packed_ice_from_ice, slime_ball_to_snowball, snowball_to_snow e water_bucket_to_powder_snow_bucket em data/apokinetics/recipe/frostwork/. Nomes e hashes extraídos, não campos de receita. Pendente verificar quatro JSONs, tag e fronteira de settlement do host; NO_MUTATION.

## Recursos e liquidação do host — quarta passagem

[job 146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326) confirma os quatro recursos simples (snowball→snow, nível 1, 80 ticks; slime_ball→snowball, nível 2, 80; ice→packed_ice, nível 3, 100; water_bucket→powder_snow_bucket, nível 4, 120), cada um produz 1 item. Confirma também receitas multi gem_equilibrium, gem_flowing, gem_ignition, gem_precision e gem_yielding, com insumos, nível, tempo e hashes na [tabela SHA-exata](EXACT-1.0.6-CAUSAL-EVIDENCE.md#receitas-nativas-de-processamento-parâmetros-declarativos). A tag cold_sources tem replace=false e exatamente as cinco entradas default descritas na terceira passagem; datapacks podem estender. Não contabilizar receitas como novos spells.

Host Create FanProcessing.applyProcessing(ItemEntity,FanProcessingType)Z @0–9 exige decrementProcessingTime=0; @10–30 processa e retorna false se resultado null. @31–45 descarta a primária se lista vazia; @46–59 retira primeira stack da lista e substitui item da entidade primária; @60–136 cria entidades para demais stacks na mesma posição, copia movimento e solicita addFreshEntity (boolean descartado); retorna true. Assim o saldo primário e sobras Precision explícitos da rota multi são parte da lista liquidada pelo host, não uma nova passagem independente de preservação. A aceitação dos spawns não é comprovada por análise estática. Falta reconciliar temporizador e ramo transportado no host; manter parcial.
