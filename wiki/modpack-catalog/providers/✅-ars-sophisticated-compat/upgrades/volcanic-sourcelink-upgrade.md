# Volcanic Sourcelink Upgrade (`arssophisticatedcompat:volcanic_sourcelink_upgrade`)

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
- **ID:** `arssophisticatedcompat:volcanic_sourcelink_upgrade` (`ModItems.VOLCANIC_SOURCELINK_UPGRADE`).
- **Classe item:** `com.samir.arssophisticatedcompat.upgrade.SourceLinkUpgradeItem` extends `UpgradeItemBase<SourceLinkUpgradeWrapper>`.
- **Type compartilhado:** `SourceLinkUpgradeItem.TYPE` (factory `SourceLinkUpgradeWrapper::new`) — mesmo type para as 5 variantes; diferenciação por `SourceLinkType`.
- **Variante:** `SourceLinkType.VOLCANIC` (`serializedName="volcanic"`, `baseSource=100`). Limite 1 por storage.
- **Receita:** `data/arssophisticatedcompat/recipe/volcanic_sourcelink_upgrade.json` (shapeless: template + `ars_nouveau:volcanic_sourcelink` + source_gem + gold_ingot). Tag upgrade + lang/model presentes.

## Comportamento observado (bytecode)
- **Wrapper:** `SourceLinkUpgradeWrapper` (ITickableUpgrade). `hideSettingsTab()=true`.
- **Tick:** servidor, a cada 20 ticks (`level.getGameTime() % 20 == 0`) quando habilitado. Varre slots; calcula `value = type.getSourceValue(stack)`. Se `value>0`, coleta destinos: wrappers `SourceStorageUpgradeItem.TYPE` no mesmo UpgradeHandler; se `ServerLevel`, também escaneia `BlockPos.betweenClosed(pos±5)` por `SourceJarTile` que `canAcceptSource()`.
- **Capacidade:** soma espaço livre dos destinos que aceitam source (satura em Integer.MAX_VALUE).
- **Consumo:** só quando capacidade disponível >= value. Extrai 1 item, distribui source (`addGeneratedSource` para SourceStorageUpgradeWrapper ou `addSource` para ISourceTile; desconta aceito real), devolve crafting remainder ao inventário ou dropa. 1 item por ciclo.
- **Elegibilidade/valor:** Volcanic: se item é `ars_nouveau:fire_essence` => 2000. Senão usa `stack.getBurnTime(RecipeType.SMELTING)/12` (0 se sem burn). Bônus: `blazing_archwood_log` +100; logs em `ARCHWOOD_LOG_TAG` +50; `BLAZE_POWDER` garante mínimo 300.

## Parâmetros/fórmulas
- Intervalo 20 ticks. Raio de scan de jars ±5 blocos. Consumo 1 item por ciclo bem-sucedido.

## Condições/limites/fail-closed
- No-op cliente/fora de intervalo/desabilitado. Não consome se capacidade < value ou extração vazia. Depende de Ars Nouveau/Sophisticated.

## Interoperabilidade
- Produz source para storage upgrade local ou Source Jar próximo. Sem hook mutador próprio (NO_MUTATION).

## Evidência
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceLinkUpgradeItem`
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceLinkUpgradeWrapper`
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceLinkType`
- `data/arssophisticatedcompat/recipe/volcanic_sourcelink_upgrade.json`, lang/model/tag.

## Limitações
- Sem runtime QA; ordem de distribuição entre destinos não totalmente caracterizada além da iteração observada. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
