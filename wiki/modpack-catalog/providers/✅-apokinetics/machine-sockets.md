# Machine Sockets — instalação e persistência de upgrades

**Estado:** ⚠️ contrato estático parcial; evento de interação/ordem de drops ainda em verificação. NO_MUTATION.

Provider Create: Apokinetics (`apokinetics`), 1.0.6, Minecraft 1.21.1 / NeoForge / Java 21. Modlist física #029: `apokinetics-1.0.6.jar`, SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`, SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`, 1.323.324 bytes. [Proveniência e reprodução](EXACT-1.0.6-CAUSAL-EVIDENCE.md). Namespaces abreviados abaixo pertencem a `com.fishguy129.apokinetics` salvo indicação em contrário.

## Identidade e escopo

Sistema de instalação de Machine Gems em máquinas, distinto dos 12 efeitos individuais. Entrada: item `apokinetics:apokinetic_wrench`; menu `apokinetics:machine_socket`; attachment `apokinetics:machine_sockets`. AKRegistries.<clinit> @137–148, @307–352 e @443–454 (job 145889777709). Wrench não é uma segunda habilidade: é o produtor do menu; Apokinetic Table é o produtor de [Rotation](rotation.md).

## Ativação e seleção

ApokineticWrenchItem.useOn(UseOnContext)InteractionResult @0–43 (job 146198363326): jogador null ou não agachado tenta openSocketMenu; retorna se resultado diferente de PASS; agachado ou PASS delega a Create WrenchItem.useOn. openSocketMenu(Level,BlockPos,Player)InteractionResult @0–50 exige ENABLE_SOCKET_SYSTEM, jogador e alvo compatível; @51–90 servidor + ServerPlayer chama openMenu com MachineSocketMenuProvider, descarta OptionalInt. @91–98 retorna sidedSuccess. findSocketTarget @0–105 resolve BE clicada e compatibilidade; também resolve master de WaterWheelStructuralBlock válido. Não é buff de alcance do jogador. Não há mana, charges ou consumo explícito de Wrench no caminho.

MachineSocketEvents.onRightClickBlock(PlayerInteractEvent.RightClickBlock)V @0–61 (145887135337) ignora evento cancelado/item diferente do Wrench, chama openSocketMenu e cancela com resultado se consumesAction. **O corpo deste handler não testa Shift**, ao contrário de useOn. Construtor Apokinetics @83–88 registra a classe no EVENT_BUS. Não garantir a precedência entre essas rotas ou a ação normal de Shift em todos os eventos antes de recuperar annotations/prioridade e fluxo NeoForge. O dossiê do publisher anuncia a compatibilidade; a divergência estática é uma questão concreta, não prova de bug físico.

## Slots, elegibilidade e custo

AKConfig.<clinit> @29–168: enabled=true; defaultSocketCount=4 (0–4); globalSocketCap=4 (1–4); dropSocketedGemsOnBreak=true; disabledMachines e machineSocketCounts listas default vazias. Config efetiva do mundo não observada. AKConfig.socketCount(ResourceLocation)I @0–132 resolve override por block ID, último correspondente prevalece (parse inválido restaura default), clamp max(0,min(n,cap)); MachineSocketContainer.activeSocketCount(BlockState/BlockEntity)I limita a 4. Matriz default e valores individuais em [evidência compartilhada](EXACT-1.0.6-CAUSAL-EVIDENCE.md). Quatro slots físicos/visuais não implicam quatro ativos.

MachineSocketSlot.mayPlace(ItemStack)Z @0–33 exige active e Machine Gem reconhecida, filtra habilitação e compatibilidade; lambda$mayPlace$0 chama MachineCompatibility.accepts(BlockState,MachineGem)Z. mayPickup(Player)Z retorna true mesmo se slot inativo; getMaxStackSize = 1. MachineSocketMenu.quickMoveStack(Player,int)ItemStack @0–146 valida índice e conteúdo, transfere stack de sockets para intervalo de inventário, ou do jogador apenas para prefixo ativo [0,activeSocketCount); falha retorna EMPTY; atualiza slot de origem. Não cria gemas. stillValid(Player)Z @0–159 recusa BE ausente/removida; aceita distância ao centro até 8 blocos (distância quadrada 64), inclusive membros compartilhados ou posições da cadeia de belt. Não é limite do efeito da gema.

## Autoria, persistência e consumidores

MachineSocketTarget.resolve(BlockEntity)BlockEntity @0–55 direciona belt a controller válido, roda a resolveCrushingWheel; establishedSocketOwner @0–63 privilegia owner distinto estabelecido com sockets no componente de rodas; crushingWheelComponent @0–334 faz busca deduplicada por BlockPos em direções perpendiculares ao eixo, controller intermediário e outra roda a 2 blocos, mesmo eixo e não removida; não equivale a raio arbitrário. Não há owner pessoal permanente. O jogador manipula menu; o bônus pertence à BE/owner compartilhado.

MachineSocketData.CODEC e STREAM_CODEC usam lista de ItemStack opcionais, incluindo componentes de cada gema. MachineSocketContainer.setChanged()V @0–22 pula gravação durante load ou BE ausente. saveToBlockEntity()V @11–69 redimensiona attachment a 4 e normaliza stacks para count=1; @0–10 e @69–112 calcula Ignition antes/depois e informa BlazeBurnerFuelExtension; @112–171 invalida generator cache dos membros, changed, syncSocketData e refreshCreateEffects. MachineGemEffects.activeGemStacks limita contribuição ao prefixo ativo. Consumidores finais estão nas 12 fichas de Machine Gems.

## Quebra, drop e restauração

MachineSocketItemData.saveToStack(ItemStack,MachineSocketData,BlockEntity,HolderLookup.Provider)Z @0–141 rejeita stack vazia/dados sem gems, encodeStart com registry context, copia BLOCK_ENTITY_DATA e grava em neoforge:attachments/apokinetics:machine_sockets, usa BlockItem.setBlockEntityData se BE disponível ou exige id no tag. Codec pode retornar parcial via resultOrPartial; não afirmar sucesso atômico. readFromStack e readFromBlockEntityData retornam null em ausência/falha sem resultado; resto da cadeia e restauração servidor em [Extension](extension.md#fechamento-causal--restauração-e-limites).

BlockDropsMixin (job 145889777709, dois WrapMethod getDrops, require=0): incrementa profundidade ThreadLocal e chama original, só na profundidade externa chama saveToDrops; restaura profundidade inclusive em exceção. saveToDrops(List,BlockState,BlockEntity,HolderLookup.Provider)List @0–329 encontra raw socket source (roda individual ou resolve), retorna original sem gemas, prefere drop compatível já socketado e garante id; senão grava cópia em drop correspondente, divide count>1 para marcar apenas uma unidade. Se não houver drop correspondente e flag permitir, adiciona cópias das gemas; não é Yielding. Esta rota não remove attachment por si. Há branches que ignoram o boolean de saveToStack.

MachineSocketEvents.onBlockDrops(BlockDropsEvent)V @0–206: após confirmar dados, tenta moveSocketsToMachineDrop; sucesso remove attachment, changed, refresh e retorna. Falha com DROP_GEMS_ON_BREAK=true adiciona ItemEntities das gemas não vazias ao evento no centro x/y/z+0,5, remove dados e atualiza efeitos. Flag false não adiciona fallback. moveSocketsToMachineDrop @0–137 prefere drop correspondente já socketado; senão busca primeiro drop compatível, separa uma unidade se count>1 e tenta saveToStack; boolean retornado controla remoção/fallback. findMachineDrop @0–91 usa matchesBlock e opcionalmente hasSockets. Distinguir lista de drops de entidades aceitas pelo mundo; não declarar conservação física ou execução dupla sem evidência do encadeamento do host.

## Interoperabilidade e evidência

Candidatos observáveis: AKConfig.socketCount, MachineCompatibility.accepts, activeGemStacks, menu/attachment, saveToBlockEntity e restoreToBlockEntity. Alterar capacidade/slots pode desativar bônus sem remover stacks; transferência não deve duplicar gems, reescrever dados de Rotation nem confundir owner de rede com jogador. Não implementar alterações; NO_MUTATION/fail-closed.

Jobs [145887135337](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47587885399/job/145887135337), [145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), [146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326); javap -p -s -c e -p -v no JAR SHA-exato. Lacuna material: annotations/prioridade de MachineSocketEvents, precedência do RightClickBlock frente ao useOn e encadeamento de drop/colocação. QA física NOT_TESTED e hook externo NOT_VERIFIED independentes.

## Prioridade de eventos — terceira passagem

[job 146284445947](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47713510744/job/146284445947), SUCCESS. javap -v de MachineSocketEvents (SHA-256 de classe e1fcef8f98f3c427652fcada7ccabd5996f55f142a9bd10b33646d2d49674052): onRightClickBlock tem SubscribeEvent priority=HIGHEST; onBlockDrops tem SubscribeEvent sem atributo explícito de prioridade. Divergência com Shift de useOn permanece: handler prioritário não testa Shift e pode cancelar quando openSocketMenu consome a ação. Annotation não prova ordem de despacho e cancelamento frente a Item.useOn. Falta callsite NeoForge 21.1.250 para interação e encadeamento de drops frente ao getDrops envolvido; não afirmar conservação ou bug físico. Mantido parcial.
