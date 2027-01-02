# Sophisticated Backpacks: Ars Compat - transaction / lifecycle boundaries

Status: `STATIC CONTRACT FROM EXACT JAR / RUNTIME QA FAIL-CLOSED / NO_MUTATION`

## Ciclo de vida observado

- **Registro:** no construtor do mod (`ArsSophisticatedCompat`) registra DataComponents, Items e CreativeTab no event bus; registra ClientSetup em `FMLClientSetupEvent`.
- **Instanciação:** wrappers são criados pelo `UpgradeType` factory quando Sophisticated monta upgrades do storage (`SourceStorageUpgradeWrapper/SourceLinkUpgradeWrapper/EnchantersUpgradeWrapper/PotionJarUpgradeWrapper`).
- **Persistência:** estado fica no ItemStack do upgrade via DataComponents (`SOURCE`, `TRANSFER_MODE`, `POTION_DURATION`, `AUTO_CONSUME`) e `POTION_CONTENTS` vanilla; `save()` é chamado pelos wrappers após mutação.

## Transações / invariantes

1. **Source Storage tick (servidor, por tick quando habilitado):** se pode prover source, calcula `amount=min(source,1000)`, pede `SourceUtil.takeSourceMultipleWithParticles` e remove apenas o recebido efetivo. Não duplica por chamada além do valor removido.
2. **Sourcelink (servidor, a cada 20 ticks):** verifica capacidade total de destinos antes de extrair item. Extrai 1 item, distribui source para destinos (storage local via `addGeneratedSource` ou ISourceTile via `addSource`), devolve crafting remainder; se remainder não couber, dropa ItemEntity. Uma conversão por item elegível por ciclo.
3. **Enchanter (servidor, a cada 20 ticks):** consome 25 source via `consumeStoredSource(25)` e só então aplica -1 de dano em 1 item elegível. Fail-closed sem source suficiente.
4. **Potion Jar (servidor, a cada 20 ticks):** carrega 1 poção compatível por ciclo (capacidade/perfil), adiciona duração e devolve garrafa. Mantém efeitos consumindo 20 ticks armazenados por ciclo; limpa componentes ao zerar.

## Limites de autoridade

- Ars Nouveau: semântica/armazenamento de Source em jars/tiles externos, `SourceUtil`.
- Sophisticated: inventário da mochila, stack multiplier, handler de upgrades, contexto de posicionamento/entidade.
- Compat: apenas orquestração local dos upgrades acima.

## Fail-closed / não verificado

- Sem prova de atomicidade cross-mod além do que o bytecode chama.
- Sem prova de comportamento em reload/chunk unload/multiplayer sob carga (runtime NOT_TESTED).
- Sem hook mutador homologado (NO_MUTATION).
