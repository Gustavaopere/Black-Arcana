# Kinetic Pylon

**✅ Contrato técnico estático certificado — Nível 2.** Sistema de área para rede cinética e gemas de jogadores, não magia autônoma.

Provider: Create: Apokinetics (`apokinetics`), 1.0.6, Minecraft 1.21.1 / NeoForge / Java 21. JAR oficial CF 1606442/8790422, 1.323.324 bytes, SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`, SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`. Mesma identidade registrada no dossiê físico da modlist #029. [Evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md) · [job Java 21](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47587885399/job/145887135337).

## Ativação e aquisição

Bloco `apokinetics:kinetic_pylon` indicado pelo recurso de receita e loot table correspondentes. Registro Java confirmado na segunda passagem abaixo. `content.pylon.KineticPylonBlockEntity.tick(Level,BlockPos,BlockState,KineticPylonBlockEntity):void` chama tick interno; lado cliente registra efeito corrente e retorna; lado servidor continua scan em andamento, agenda inicialmente por hash da posição e intervalo, e inicia nova varredura no vencimento (PC 0–155). `rescan():void` cria ScanProgress se ausente; `continueScan():void` revalida parâmetros, chama advance com orçamento, finaliza resultados e reseta intervalo (PC 0–179).
`isPotentialEnergySource(Level,BlockPos,BlockState):boolean` aceita estatística positiva de Apothic Enchanting ou correspondência a um dos três SourceMatcher configurados (PC 0–75). `safeEterna/Arcana/Quanta` consultam EnchantingStatRegistry e aplicam máximo com zero. `applyScanResult(ScanResult)` troca totais, contagens e links e reavalia efeito (PC 152–257). Não há cast, mana ou cooldown pessoal nessa rota; fontes ambientais e rede Create são os requisitos.

## Parâmetros (defaults declarados, não configuração implantada)

| Campo de AKConfig | Default | Intervalo |
|---|---:|---|
| kineticPylon.radius | 24 blocos | 1–128 |
| kineticPylon.scanIntervalTicks | 80 ticks | 5–72000 |
| kineticPylon.performance.quantaRefreshIntervalTicks | 5 ticks | 1–72000 |
| kineticPylon.performance.scanBlocksPerTick | 4096 | 64–1000000 |
| kineticPylon.performance.maxKineticCandidates | 4096 | 0–65536 |
| kineticPylon.performance.maxRetainedSourceLinks | 512 | 0–8192 |
| kineticPylon.performance.maxDerivedMachineLinks | 1024 | 0–16384 |
| kineticPylon.performance.maxAnchorsPerNetwork | 16 | 1–1024 |
| kineticPylon.buffs.eternaStressReductionPercent | 60% | 0–100 |
| kineticPylon.buffs.arcanaCapacityPercent | 60% | 0–1000000 |
| kineticPylon.buffs.quantaGemPercent | 60% | 0–1000000 |

`AKConfig.<clinit> @1286–1610`. Para energia E e percentual configurado M, `scaledBuffPercent(FD)D @0–21` retorna max(0,M) × clamp(E,0,100)/100; `currentEffect() @36–59` divide mais uma vez por 100, produzindo fração B. Energia 50 e M=60 dão B=0,30. Cada canal fica ativo quando seu campo de energia é positivo; currentEffect retorna null quando não há energia.
`KineticPylonEffect.contains(BlockPos,BlockPos,int):boolean @0–31` usa distância euclidiana quadrática entre posições de bloco <= raio², inclusiva. `effectRadius()I` aplica max(1,config).

## Efeitos e consumidores

- Eterna: `KineticPylonStressMath.applyEternaReduction(DD)D @0–36` mantém base não finita/zero ou bônus não positivo; no ramo efetivo, base × max(0,1−B), saturado ao intervalo float (NaN→0).
- Arcana: `applyArcanaBonus(DD)D @0–32` análoga, base × (1+B), saturada. B não finito vira zero no helper.
- Quanta: `KineticPylonManager.quantaBonus(LivingEntity):double @0–25` somente Player, consulta nível e blockPosition; `currentQuantaBonus()D` consulta topo de Deque ThreadLocal GEM_OWNERS, vazio→0. `GemRotation.canReceiveQuanta(ItemStack):boolean` exige gem bound não vazia e não Machine Gem; `multiplier(ItemStack):double` multiplica fator Rotation por 1+max(0,Quanta), sem gravar Rotation. Sem dano direto, projétil ou invocação nessa rota; ver [Rotation](rotation.md).

`bestEffect(Map,BlockPos,Energy):KineticPylonEffect @45–130` filtra canal ativo, posição dentro do raio e B>0. Escolhe maior B; empate escolhe menor distSqr, empate absoluto retém primeiro visitado. A seleção de rede separada `selectStronger(Selection,Effect,Energy,double):Selection @30–102` também desempata por BlockPos.compareTo quando magnitude e distância empatam. Não somar efeitos de pylons indiscriminadamente; seleção é por canal.

## Estado, atribuição e ciclo de vida

`KineticPylonPlayerEvents.onPlayerTick(PlayerTickEvent.Post):void @0–54` é servidor e roda quando floorMod(tickCount+entityId,max(1,intervalo))=0; `onEquipmentChanged(LivingEquipmentChangeEvent):void` atualiza Player imediatamente no servidor. `refreshPlayer(Player):void @0–142` quantiza Quanta com int(round(max(0,B)*10000)), compara snapshot de equipamento e valor anterior por UUID, remove rastreamento/estado ao sair da área e reaplica modificadores quando necessário. `refreshEquipmentAttributes(Player,boolean):void @0–131` remove modificadores por slot, reaplica sob contexto de owner quando ativo e limpa contexto mesmo em exceção; chama Curios compat quando carregado. `ownerOfEquippedStack(ServerLevel,ItemStack):LivingEntity` procura jogadores no nível, identidade de stack em EquipmentSlot, depois Curios. Logout e Clone limpam estado/rastreamento por UUID.
`writeStats/readStats(CompoundTag)` persistem Eterna/Arcana/Quanta (float), contagens (int), SourceLinks e MachineLinks limitados, posições long. Métodos onLoad, setRemoved e onChunkUnloaded e regra de scan fechados nas passagens abaixo.

## Fronteira de integração e pendências materiais

Apokinetics produz B e resolve owner/contexto; Apothic Enchanting fornece estatísticas, Apotheosis aplica bônus de gemas, Create resolve rede e stress. Não duplicar Quanta como atributo persistente. Pontos observáveis: scaledBuffPercent, bestEffect, quantaBonus, refreshEquipmentAttributes, StressMath. ScanProgress, SourceMatcher, consumidores e bindings nativos fechados nas passagens abaixo. Nenhuma API mutadora homologada; NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Reproduzir a partir do job e JAR pinados, sem copiar implementação proprietária.

## Varredura, fontes e limites — terceira passagem SHA-exata

Job 145887135337, KineticPylonBlockEntity$ScanProgress.advance(BE,int)Z @0–401: recusa Level nulo/cliente, preserva complete; orçamento max(0,argumento) é debitado por posição candidata do cubo, inclusive posições descartadas. advanceCursor()V @0–89 avança X primeiro, depois Y e Z, cada eixo de −r a +r inclusive. O centro é excluído, assim como posições fora da esfera e não carregadas. Portanto a busca completa percorre (2r+1)^3 posições candidatas, não força chunk load. Para r=24 são 117649 posições de cursor; com orçamento default 4096, 29 passagens de avanço, sem afirmar tempo de rescan físico.

Em cada posição válida, @115–151 consulta safeEterna/Arcana/Quanta. @153–222, um SourceMatcher positivo impõe max(valor,1) no canal correspondente, não soma +1 à estatística existente. @236–329 soma cada valor positivo independentemente, clampStat(F)F @0–22: NaN/não positivo →0; caso contrário min(100,x); contadores de fontes incrementam mesmo após saturação. @329–393 guarda SourceLink(pos,E,A,Q) se qualquer canal positivo e lista abaixo do cap; cap de links não corta soma de estatísticas. addKineticCandidate(BlockPos,List,int)V @0–82 admite BE cinética com Level, hasNetwork e rede não nula até cap; cap limita lista de candidatos, não energia. finish()ScanResult @0–71 exige complete (senão IllegalStateException), devolve valores limitados, contagens e cópias imutáveis das listas.

SourceMatcher.parse(List) @0–168 usa trim, ignora vazios/IDs inválidos, separa #tags de bloco e ResourceLocations comuns. matches(BlockState)Z @0–111 testa primeiro ID de bloco, depois ID do item correspondente se não AIR, depois tags. Defaults AKConfig.<clinit> @1686–1799: Eterna minecraft:bookshelf e #minecraft:enchantment_power_provider; Arcana/Quanta listas vazias (as estatísticas Apothic seguem consultadas). Não é catálogo fechado de fontes ambientais.

## Seleção por rede e ciclo de atualização

applyScanResult(ScanResult)V @35–257 compara valores/contagens/lista, substitui energia, recalcula efeito e publica via KineticPylonManager.setEffect(Level,BlockPos,Effect)V; @260–332 atualiza redes se houver canal cinético ou links anteriores; @343–376 marca changed quando dados/efeito mudam e sincroniza quando esses dados ou links mudam. refreshKineticNetworks(List,boolean)Z @0–347 apenas servidor; revalida cada candidato carregado com BE cinética e rede. Quando Eterna/Arcana ativa, agrupa âncoras por identidade da rede até max(1,config). MachineLink só se Eterna positiva em máquina com stress aplicado positivo, ou Arcana positiva no local, e lista abaixo do cap (default 1024). @347–496 troca mapa de links via replaceKineticNetworkLinks, atualiza redes afetadas (inclui antigas e novas quando efeito cinético mudou), guarda conjunto atual. @497–532 compara e troca lista imutável de MachineLinks.

KineticPylonManager.networkSources(KineticNetwork)NetworkSources @0–184 devolve EMPTY sem membros/Level, usa cache de mesmo gameTime e quantidade de membros, senão calcula e guarda. calculateNetworkSources(KineticNetwork,Level)NetworkSources @0–262 percorre pylons ativos daquele Level e membros da rede do mesmo Level ainda presentes no mundo por identidade. Um vínculo lembrado ou membro dentro da esfera qualifica a rede; guarda a menor distância² de membro presente e lembra âncora encontrada. Mesmo sem membro atualmente presente no raio, um vínculo lembrado pode qualificar a rede até invalidação/reconciliação; nesse caso distância inicial Double.MAX_VALUE. Seleciona Eterna e Arcana separadamente por maior bônus, depois distância e BlockPos.compareTo; efeito sobre agregado da rede, não apenas blocos dentro do raio. sourceFor(KineticBlockEntity,Energy) @0–56 exclui Quanta, BE/Level nulos e ausência de rede. isKineticNetworkLinked @0–79 testa mapa Level→pos Pylon→rede sob monitor. rememberKineticNetwork @0–182 guarda até cap de âncoras e invalida cache se adicionou. replaceKineticNetworkLinks @0–610 normaliza âncoras, compara mapas por rede/posição, remove mapas vazios e invalida cache de redes modificadas.

Job 145889777709: KineticNetworkMixin.apokinetics$applyPylonCapacityBonus(CallbackInfoReturnable)V e apokinetics$applyPylonStressReduction com mesma assinatura são Inject RETURN em calculateCapacity/calculateStress (require=0, expect=1). @0–66 guardam total cru, leem sourceFor da rede ou 0, registram bônus e substituem retorno por StressMath. HEAD das mesmas funções zera unloadedCapacity/Stress quando unloadedMembers=0. updateNetwork TAIL compara NetworkSources, envia updateFromNetwork e sendData aos membros ainda válidos por identidade quando fonte mudou; remove HEAD invalida âncora, add/addSilently TAIL invalidam cache. Isso não equivale a adicionar Eterna em cada máquina: evita multiplicar redução de rede a cada membro.

onLoad()V @0–56 registra efeito corrente, no servidor limpa progresso/agenda/cooldown. setRemoved/onChunkUnloaded @0–23 limpam progresso/agenda, chamam removeEffectAndRefresh e super. removeEffectAndRefresh()V @0–141 remove efeito por Level/posição; servidor ativo atualiza união por identidade de redes afetadas e removidas; servidor encerrando limpa conjunto sem refresh. Sem Level retorna.

## Quanta: contexto e fronteiras do consumo

Job 145889777709, SocketedGemsMixin: wrappers doPostAttack, doPostHurt, onProjectileFired, onItemUse, onShieldBlock, onBlockBreak, onHurt e modifyLoot (require=0) empilham owner e restauram em saída normal/excepcional. EnchantmentHelperMixin envolve getDamageProtection, modifyDamage e processDurabilityChange; este último busca ownerOfEquippedStack. GemInstanceMixin envolve onProjectileImpact e também escala retornos getDamageProtection/getDamageBonus/getDurabilityBonusPercentage/onShieldBlock/onHurt. AttributeBonusMixin modifica createModifier RETURN. O contexto do owner é temporário e não aumenta todas as gemas do mundo. Quanta altera fator das gemas comuns conforme o consumidor de Rotation, não uma segunda aplicação de dano; o detalhamento de cada modificador pertence a [Rotation](rotation.md). O registro Java do bloco/item/BE apokinetics:kinetic_pylon consta em AKRegistries.<clinit> @239–301 (job 145889777709); lacuna de identidade resolvida.

Resolução exata de owner e boundary de Rotation fechados na passagem seguinte. NO_MUTATION.

## Fechamento de owner, persistência e boundary — quarta passagem

Jobs 145887135337 e 145889777709 SUCCESS, mesmos artefatos. KineticPylonManager.pushGemOwner(LivingEntity)V @0–19 ignora null e empilha por ThreadLocal; popGemOwner @0–85 ignora null, remove topo por identidade ou primeira ocorrência idêntica e limpa ThreadLocal vazio. Um owner null não cria frame que esconda contexto externo. EnchantmentHelperMixin.withProtectionOwner usa LivingEntity protegido; withDamageOwner @0–31 usa DamageSource.getEntity apenas se LivingEntity; withDurabilityOwner @0–9 chama KineticPylonPlayerEvents.ownerOfEquippedStack(ServerLevel,ItemStack), que @0–107 percorre jogadores do nível, EquipmentSlot por identidade de stack e, quando Curios carregado, isEquipped. Não resolve por igualdade de conteúdo nem qualquer mob. SocketedGemsMixin wrappers usam o primeiro LivingEntity nos callbacks postAttack/postHurt/projectileFired/shield, Player em blockBreak, segundo argumento LivingEntity em onHurt, UseOnContext.getPlayer em itemUse e GenContext.findPlayer(LootContext) em modifyLoot. GemInstanceMixin.withProjectileImpactOwner @0–31 resolve Projectile.getOwner se LivingEntity. Todos restauram contexto também em exceção. Quanta efetivo é lido do topo e só produz bônus para Player; disparo/impacto são contextos separados, não snapshot obrigatório de lançamento.

KineticBlockEntityMixin.writePylonNetworkData(CompoundTag,Provider,boolean,CI)V @0–150 separa persistência (flag false: writeRawPersistentTotals) de sync (flag true: ApokineticsPylonNetwork com StressReduction, CapacityBonus, StressStat, CapacityStat, MaxPower e posições long opcionais; remove tag se ambos bônus não positivos). writeRawPersistentTotals @0–178 requer tag Network, prefere rawCapacity/rawStress do KineticPylonNetworkState e marca ApokineticsRawNetworkTotals=true; fallback divide Capacity por 1+B_A e Stress por max(1e-6,1−B_E) quando bônus positivos. A inversão não garante recuperar valor original se o efeito anterior zerou/saturou total. readPylonNetworkData limpa campos primeiro e só restaura tag de sync quando flag true. initialize TAIL chama restoreEffectivePylonTotalsAfterLoad @0–96: apenas servidor com rede e fonte ativa, updateNetwork, calculateCapacity/calculateStress, updateFromNetwork e sendData. setNetwork/clearKineticInformation TAIL limpam estado ao desligar. A persistência tenta evitar reaplicação sobre totais já modificados; não é prova de ausência de bugs em todos os reloads.

Fechamento estático do sistema Pylon: identidade de registro e produtores, fórmulas, alcance, fontes, seleção por canal, custo/ativação ambiental, rede, owners, persistência e consumidores nativos comprovados. Contrato não depende de homologar cada gema de terceiros; o fator Quanta entra no boundary GemRotation e a aplicação específica permanece no host. Config efetiva, teste físico, compatibilidade de hooks externos e comportamento de outros mods não foram inferidos. NO_MUTATION.
