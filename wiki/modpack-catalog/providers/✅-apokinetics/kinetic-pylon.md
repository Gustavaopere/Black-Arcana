# Kinetic Pylon

**⚠️ Contrato causal aprofundado; certificação ainda não promovida.** Sistema de área para rede cinética e gemas de jogadores, não magia autônoma.

Provider: Create: Apokinetics (`apokinetics`), 1.0.6, Minecraft 1.21.1 / NeoForge / Java 21. JAR oficial CF 1606442/8790422, 1.323.324 bytes, SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`, SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`. Mesma identidade registrada no dossiê físico da modlist #029. [Evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md) · [job Java 21](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47587885399/job/145887135337).

## Ativação e aquisição

Bloco `apokinetics:kinetic_pylon` indicado pelo recurso de receita e loot table correspondentes. Registro Java ainda requer conferência do binding. `content.pylon.KineticPylonBlockEntity.tick(Level,BlockPos,BlockState,KineticPylonBlockEntity):void` chama tick interno; lado cliente registra efeito corrente e retorna; lado servidor continua scan em andamento, agenda inicialmente por hash da posição e intervalo, e inicia nova varredura no vencimento (PC 0–155). `rescan():void` cria ScanProgress se ausente; `continueScan():void` revalida parâmetros, chama advance com orçamento, finaliza resultados e reseta intervalo (PC 0–179).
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
`writeStats/readStats(CompoundTag)` persistem Eterna/Arcana/Quanta (float), contagens (int), SourceLinks e MachineLinks limitados, posições long. Métodos onLoad, setRemoved e onChunkUnloaded existem; falta conferir chamadas completas de limpeza de rede e regra de scan de fontes adicionais.

## Fronteira de integração e pendências materiais

Apokinetics produz B e resolve owner/contexto; Apothic Enchanting fornece estatísticas, Apotheosis aplica bônus de gemas, Create resolve rede e stress. Não duplicar Quanta como atributo persistente. Pontos observáveis: scaledBuffPercent, bestEffect, quantaBonus, refreshEquipmentAttributes, StressMath. Falta fechar ScanProgress.advance/finish, SourceMatcher e consumidores de KineticNetworkMixin, além do binding e comportamento dos hooks de host selecionados. Nenhuma API mutadora homologada; NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Reproduzir a partir do job e JAR pinados, sem copiar implementação proprietária.
