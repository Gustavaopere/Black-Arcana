# Alchemical Sourcelink Upgrade (`arssophisticatedcompat:alchemical_sourcelink_upgrade`)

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
- **ID:** `arssophisticatedcompat:alchemical_sourcelink_upgrade` (DeferredItem em `ModItems.ALCHEMICAL_SOURCELINK_UPGRADE`).
- **Classe item:** `com.samir.arssophisticatedcompat.upgrade.SourceLinkUpgradeItem` extends `UpgradeItemBase<SourceLinkUpgradeWrapper>`.
- **Type compartilhado:** `SourceLinkUpgradeItem.TYPE` (`UpgradeType` com factory `SourceLinkUpgradeWrapper::new`) — mesmo tipo Sophisticated para todas as variantes sourcelink; diferenciação por `SourceLinkType`.
- **Variante:** `SourceLinkType.ALCHEMICAL` (`serializedName="alchemical"`, `baseSource=75`).
- **Limite:** `IUpgradeCountLimitConfig.maxUpgradesPerStorage(...) -> 1`.
- **Receita:** `data/arssophisticatedcompat/recipe/alchemical_sourcelink_upgrade.json` (shapeless: template + `ars_nouveau:alchemical_sourcelink` + source_gem + gold_ingot).
- **Tag:** `data/sophisticatedbackpacks/tags/item/upgrade.json`.
- **Lang:** `item.arssophisticatedcompat.alchemical_sourcelink_upgrade` / `.tooltip`.

## Comportamento observado (bytecode)
- **Wrapper:** `SourceLinkUpgradeWrapper` (ITickableUpgrade). `hideSettingsTab()=true`. `getSourceLinkType()` delega ao item.
- **Tick:** servidor, a cada 20 ticks (`level.getGameTime() % 20 == 0`) e só quando habilitado. Varre slots do inventário da mochila; para cada stack calcula `value = type.getSourceValue(stack)`. Se `value>0`, coleta destinos via `getDestinations(level, pos)`: adiciona todos os wrappers `SourceStorageUpgradeItem.TYPE` do próprio `UpgradeHandler`; se nível for `ServerLevel`, também escaneia `BlockPos.betweenClosed(pos±5)` por `SourceJarTile` que `canAcceptSource()`.
- **Capacidade de destino:** `getAvailableCapacity(destinations)` soma espaço livre (`maxSource-source`) de destinos que aceitam source, com saturação em Integer.MAX_VALUE.
- **Consumo:** só consome quando `availableCapacity >= value`. Extrai 1 item do slot (`extractItem(slot,1,false)`), chama `storeSource(destinations,value)` (distribui para wrappers de storage via `addGeneratedSource` ou para `ISourceTile.addSource`; desconta o que foi efetivamente aceito), devolve resto de crafting (`getCraftingRemainingItem`) ao inventário ou dropa no mundo se não couber. Retorna após processar 1 item por ciclo.
- **Elegibilidade/valor (alchemical):** Alchemical: requer `DataComponents.POTION_CONTENTS`; soma `75 + duration/50 + amplifier*250 + 150` por efeito; se conjunto de efeitos não vazio e >1 efeito multiplica total por `pow(2.1, effectCount)`; sem efeitos => 0.

## Parâmetros/fórmulas
- Intervalo: 20 ticks. Raio de scan de jars: 5 blocos (offset ±5 em cada eixo). Valor por item: função de `alchemical` acima; 0 = inelegível.
- Consumo por ciclo bem-sucedido: 1 item do stack.

## Condições/limites/fail-closed
- No-op cliente, fora de intervalo de 20 ticks, ou desabilitado.
- Não consome se capacidade total disponível dos destinos < valor do item.
- Não consome se extração retorna vazio.
- Dependência implícita de `SourceJarTile`/`ISourceTile` (Ars Nouveau) e upgrades de storage do próprio mod.
- Sem GUI de configurações (`hideSettingsTab=true`).

## Interoperabilidade
- Produz source para `SourceStorageUpgradeWrapper` local ou `SourceJarTile` próximos.
- Superfície observável: presença do upgrade TYPE no handler; itens consumidos do inventário da mochila; aumento de source em destinos.
- Sem hook mutador próprio (NO_MUTATION).

## Evidência
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceLinkUpgradeItem`
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceLinkUpgradeWrapper`
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceLinkType`
- Receita/model/lang: `data/arssophisticatedcompat/recipe/alchemical_sourcelink_upgrade.json`, assets correspondentes.

## Limitações
- Não comprova ordem de distribuição entre múltiplos destinos além da iteração observada.
- Sem runtime QA. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
