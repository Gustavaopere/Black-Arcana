# Factory Scanner — inspeção cinética

**Estado:** ⚠️ parcial, fronteira de refresh e agregação residual pendente; NO_MUTATION.

Provider Create: Apokinetics (`apokinetics`), 1.0.6, Minecraft 1.21.1 / NeoForge / Java 21. Modlist física #029: `apokinetics-1.0.6.jar`, SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`, SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`, 1.323.324 bytes. [Proveniência e reprodução](EXACT-1.0.6-CAUSAL-EVIDENCE.md). Namespaces abreviados abaixo pertencem a `com.fishguy129.apokinetics` salvo indicação em contrário.

## Identidade e escopo

Item `apokinetics:factory_scanner`, AKRegistries.<clinit> @171–182 (145889777709). Ação independente de diagnóstico com seleção espacial, cooldown e snapshot de máquinas/redes (não spell). Relevância: mede efeitos cinéticos e de Pylon que futuras integrações devem distinguir do estado real da rede. Não é produtor de bônus de stress.

## Ativação e parâmetros

FactoryScannerItem.use(Level,Player,InteractionHand)InteractionResultHolder @0–17 e useOn(UseOnContext)InteractionResult @0–31 chamam triggerScan (useOn PASS se player null). triggerScan(Level,Player)V @0–51 chama ItemCooldowns.addCooldown para o item, então apenas !isClientSide e ServerPlayer invoca FactoryScannerServer.scanAndSend. Não consome stack, mana ou experiência no caminho. O cooldown é estado do jogador, não duração do efeito de máquina; guard do refresh packet ainda pendente. AKConfig.<clinit> @1115–1179: scanRadius=128 (4–256) blocos; maxScannedBlocks=65000 (1024–250000); refreshCooldownTicks=10 (1–72000). Defaults, não configuração implantada.

scanAndSend(ServerPlayer)V @0–60 lê r=max(1,scanRadius), cap, ServerLevel e posição do jogador; scan(ServerLevel,BlockPos,int,int)Snapshot chama collectKinetics, retorna snapshot vazio se lista vazia, senão groupNetworks, buildNetworkSnapshot de cada grupo e envia ClientboundFactoryScannerPacket ao mesmo jogador. Não é scanner centrado no bloco clicado.

collectKinetics @0–229 calcula r²; percorre chunks x/z correspondentes a centro±r e apenas getChunkNow (sem carregar por este callsite). Conta **cada BE visitada antes do filtro de distância e tipo**; para ao atingir cap; inclui apenas KineticBlockEntity com distSqr<=r², logo esfera em coordenadas de bloco, não todos os blocos do cubo. O número mostrado de BEs inspecionadas não equivale ao número de máquinas.

## Estado e fórmulas

readMachine(ServerLevel,KineticBlockEntity,double)MachineReading @1–258 lê block ID, speed e theoreticalSpeed; considera valores absolutos >0,001 RPM, isOverStressed, hasNetwork e speedRequirement. safeSpeedRequirementFulfilled @0–7 devolve true em RuntimeException ou LinkageError; não confundir fallback de apresentação com permissão de rodar máquina. stateFor(ZZZ) @0–33: OVERSTRESSED tem precedência; powered e requisito não atendido → BLOCKED, powered → ACTIVE, restante IDLE.

readMachine @112–196 consulta fontes Eterna e Arcana de KineticPylonManager; stress exibido = applyEternaReduction(max(0,calculateStressApplied()),Eterna)×abs(getTheoreticalSpeed()); capacity exibida = applyArcanaBonus(max(0,calculateAddedStressCapacity())×abs(getGeneratedSpeed()),Arcana). safeStressImpact e safeCapacityContribution retornam 0 em RuntimeException. Essas chamadas podem atingir cálculos e caches do host; não afirmar que scanner é absolutamente livre de efeitos internos. Não reaplicar Pylon em rede a partir de valores do relatório. @203–258 lê inventário, fluido, redstone, calor e progresso/status de processo; não é intervenção nessas grandezas.

buildNetworkSnapshot(ServerLevel,BlockPos,List,int)NetworkSnapshot @0–308 agrega por grupo: soma stress/capacity, conta powered/unpowered e qualquer máquina OVERSTRESSED; média RPM = soma abs(rpm)/n (0 se vazio). OVERSTRESSED se qualquer membro em estado correspondente OU capacity>0 e stress>capacity×1,001; senão IDLE se powered=0, STABLE caso contrário. Ordena leituras e chama aggregateMachineSnapshots; não assumir que uma entrada agregada representa uma BE ou que os grupos reconstruídos equivalem a toda rede real. A métrica só abrange recorte do scan.

## Grafo, autoria e interoperabilidade

Classes content.scanner.FactoryScannerItem, FactoryScannerServer, FactoryScannerSnapshot (network snapshot/machine state) e network.ClientboundFactoryScannerPacket. O solicitante recebe snapshot; não se comprovou storage de buff duradouro ou mudança intencional de propriedade de rede. Pontos candidatos: range, cap, cooldown, critérios de leitura e agregação; diagnóstico não autoriza alterar máquinas. Custo de varredura é computacional e limitado pelos parâmetros; não confundir cooldown com gasto de recurso.

Evidência [146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326) e jobs anteriores da mesma hash, javap -p -s -c. Lacunas específicas: groupNetworks/aggregateMachineSnapshots, escolha de RPM, status de inventário/fluido e autorização/cooldown de refresh. QA NOT_TESTED e mutating hook NOT_VERIFIED.

## Agrupamento, diagnóstico e fórmulas — segunda passagem

Job 146198363326. readMachine @21–106: powered = abs(getSpeed())>0,001f; theoreticalPowered = abs(getTheoreticalSpeed())>0,001f; overstressed = isOverStressed() OR (theoreticalPowered AND !powered AND hasNetwork()). Stress exibido @168–188 usa RPM **teórica**, média de grupo usa abs(rpm efetiva) conforme MachineReading @274 e buildNetworkSnapshot @146–156. Capacity usa RPM gerada; não multiplicar duas vezes. O estado é classificação de diagnóstico, não decisão do runtime de Create.

groupNetworks(List,BlockPos)List @0–170 agrupa BEs com hasNetwork pelo campo Long network, sem inferir rede completa além das coletadas. @171–446 agrupa BEs sem rede por BFS de posições candidatas e isConnected; ordena grupos por menor distância ao centro. potentialNeighbourLocations @0–130 recusa Level/posição descarregada, inclui vizinhos carregados e delega addPropagationLocations quando bloco IRotate. isConnected @0–21 usa RotationPropagator.isConnected(a,b) OU isConnected(b,a). aggregateMachineSnapshots @0–241 usa lista por posição e visited set, agrega apenas IDs create:belt e create:chain_conveyor (CONNECTED_ENTRY_BLOCKS <clinit> @0–18). Para demais, uma entrada por BE. collectConnectedReadings @0–282 BFS de mesmo block ID e conectividade quando ambas BEs disponíveis; ordena por distância, escolhe a leitura mais próxima como representante e guarda tamanho/lista de posições. Totais de rede são calculados **antes** da agregação visual, não a partir do representante.

readInventory @0–73 consulta ItemHandler.BLOCK lado null e conta slots não vazios; readFluid @0–90 consulta FluidHandler.BLOCK lado null, soma amount e capacidade de todos os tanks em int (sem clamp adicional no corpo), zero/EMPTY quando capability ausente. Não extrai/insere nem drena nesses métodos. readHeat @0–93 somente mixer/press; basin a 2 blocos abaixo deve estar carregado e ser BasinBlockEntity; bloco abaixo da basin carregado, então getHeatLevelOf e nome minúsculo; caso contrário string vazia.

readProcess @0–155 prioridade: overstressed → stalled; blocked → speed_requirement; não powered → stopped/unpowered; depois readSpecificProcess; inventário cheio → waiting/output_blocked; storage de item ou fluido → waiting/no_recipe; demais running/nominal. Progresso genérico=-1. readSpecificProcess @0–141: PressingBehaviour.running → clamp(abs(runningTicks)/240,0,1), pressing/processing; MechanicalMixerBlockEntity.running → clamp(runningTicks/40,0,1), mixing/processing; não running para ambos → -1, ready/no_recipe; outras máquinas null. Esses labels são heurísticas, não prova de recipe match ou falha efetiva. Limite de recorte: regras de agregação e métricas comprovadas; resta somente fronteira de refresh/packet, sem assumir que o cooldown do item autoriza requests arbitrários.
