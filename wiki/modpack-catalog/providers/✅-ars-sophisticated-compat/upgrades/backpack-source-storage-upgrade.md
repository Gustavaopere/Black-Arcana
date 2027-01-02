# Source Storage Upgrade (`arssophisticatedcompat:source_storage_upgrade`)

- **Provider:** Ars Sophisticated Compat (`arssophisticatedcompat`)
- **Versão do mod:** 0.3.0
- **Minecraft/Loader:** Minecraft 1.21.1 / NeoForge (`[21.1,21.2)`)
- **Artefato físico auditado:** `arssophisticatedcompat-0.3.0.jar`
- **SHA-1:** `7cc6c1e1d92d109230f68b6a63dc4bfb13c245a6`
- **SHA-256:** `113286F68BE4B1EF239A82602E4D11FDC0BE43DB3949227684E235CC789E687A`
- **Tamanho:** 68871 bytes
- **Proveniência (identidade de release):** modlist local `C:\Users\gusta\Desktop\Minecraft 1.21.1\MODS_PATH.txt` + `mods.toml` interno + mapeamento local/CurseForge File ID 8653384 (mesmo filename/SHA-1). Re-download/byte-compare independente não executado nesta sessão.
- **Escopo da prova:** contrato técnico estático por bytecode/recurso exato do JAR físico; sem runtime QA, sem mutação de código/mod.

## Identidade e registro
- **ID:** `arssophisticatedcompat:source_storage_upgrade` (DeferredItem em `ModItems.SOURCE_STORAGE_UPGRADE`).
- **Classe item:** `com.samir.arssophisticatedcompat.upgrade.SourceStorageUpgradeItem` extends `UpgradeItemBase<SourceStorageUpgradeWrapper>`.
- **Classe wrapper:** `com.samir.arssophisticatedcompat.upgrade.SourceStorageUpgradeWrapper` extends `UpgradeWrapperBase` implements `ISourceTile` (Ars Nouveau), `ITickableUpgrade`, `IStackableContentsUpgrade`.
- **Container GUI:** `SourceStorageUpgradeContainer` (`UpgradeContainerType` registrado em campo estático `TYPE`).
- **Type:** `UpgradeType<SourceStorageUpgradeWrapper>` criado com factory `SourceStorageUpgradeWrapper::new`.
- **Limite:** `IUpgradeCountLimitConfig.maxUpgradesPerStorage(...) -> 1`.
- **Receita:** `data/arssophisticatedcompat/recipe/source_storage_upgrade.json` (shaped `SGS/GTG/SJS`; G=gold_ingot, J=ars_nouveau:source_jar, S=ars_nouveau:source_gem, T=arssophisticatedcompat:magic_backpack_upgrade_template).
- **Tag:** `data/sophisticatedbackpacks/tags/item/upgrade.json`.
- **Modelo/lang:** `assets/arssophisticatedcompat/models/item/source_storage_upgrade.json`; lang `item.arssophisticatedcompat.source_storage_upgrade`.

## Comportamento observado (bytecode)
- **Capacidade:** `BASE_CAPACITY=10000`. `getCapacity(IStorageWrapper)=clampInt(max(1.0, storageWrapper.getInventoryHandler().getStackSizeMultiplier()) * 10000.0)`; se multiplicador*10000 >= 214748.3647 retorna `Integer.MAX_VALUE`.
- **Persistência:** source armazenado no ItemStack do upgrade via `ModDataComponents.SOURCE` (`DataComponentType<Integer>`, default 0). `getSource()` lê component; `getMaxSource()` = capacidade efetiva.
- **Modo de transferência:** `SourceTransferMode` (`INPUT`,`BOTH`,`OUTPUT`) persistido em `ModDataComponents.TRANSFER_MODE` (ordinal INT). Default `BOTH`. `setTransferMode` grava ordinal.
- **Taxa:** `TRANSFER_RATE=1000`.
- **Contratos ISourceTile:** `canAcceptSource()` = modo!=OUTPUT && source < max; `canProvideSource()` = modo!=INPUT && source>0; `getSource/getMaxSource`; `getSourcelinks()` vazio; `setSource` clamp [0,max] (remove component se 0); `addSource/removeSource` clamp e salvam; `getTransferRate()=1000`; `relayTo(Position)=1000 se pode prover senão 0`; `getMaxExtract()=1000`.
- **Geração/consumo interno:** `addGeneratedSource(int)` adiciona respeitando apenas capacidade (ignora modo INPUT; usado por sourcelinks). `consumeStoredSource(int)` consome disponível (ignora modo OUTPUT; usado por Enchanter).
- **Tick:** servidor apenas, só quando habilitado (`isEnabled()`). Se `TRANSFER_RATE<=0 || source<=0 || modo==INPUT` retorna. Escolhe provider de posição: `PlacedProvider` quando contexto de render é `NONE` e há `storedBlockPosition`; senão `EntitySourceProvider` (posição da entidade). Chama `SourceUtil.takeSourceMultipleWithParticles(pos, level, 5, amount=min(source,1000))`; limita por source efetivamente recebido e remove.
- **IStackableContentsUpgrade:** `getMinimumMultiplierRequired()` = `max(1, ceil(storedSource/10000.0))`.

## Parâmetros/fórmulas
- Base 10000; capacidade efetiva = stackSizeMultiplier do inventário * 10000 (teto int max).
- Transferência por tick elegível: até 1000 source para jars próximos via `SourceUtil.takeSourceMultipleWithParticles` (raio 5 na chamada).

## Condições/limites/fail-closed
- No-op no cliente. No-op quando desabilitado.
- INPUT bloqueia saída por tick/provisão; OUTPUT bloqueia aceitação.
- Dependente de API Ars Nouveau (`SourceUtil`, `ISourceTile`) e Sophisticated (`IStorageWrapper`/stack multiplier/upgrade enable).

## Interoperabilidade
- Superfície observável: componentes `SOURCE`/`TRANSFER_MODE`, métodos do wrapper via `UpgradeHandler.getTypeWrappers(TYPE)`.
- Consumidores internos: `SourceLinkUpgradeWrapper` (destino de source gerado), `EnchantersUpgradeWrapper` (fonte de source para reparo).
- Sem hook mutador próprio do mod; integração externa exigiria boundary Sophisticated/Ars (NO_MUTATION).

## Evidência
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceStorageUpgradeItem`
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceStorageUpgradeWrapper`
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceTransferMode`
- Recursos: recipe/model/lang/tag acima.

## Limitações
- Sem runtime QA. Não comprova comportamento real de `SourceUtil` além da chamada. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
