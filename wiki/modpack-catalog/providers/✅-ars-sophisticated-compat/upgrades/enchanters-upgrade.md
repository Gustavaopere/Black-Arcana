# Enchanter's Upgrade (`arssophisticatedcompat:enchanters_upgrade`)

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
- **ID:** `arssophisticatedcompat:enchanters_upgrade` (`ModItems.ENCHANTERS_UPGRADE`).
- **Classe item:** `com.samir.arssophisticatedcompat.upgrade.EnchantersUpgradeItem` extends `UpgradeItemBase<EnchantersUpgradeWrapper>`.
- **Wrapper:** `com.samir.arssophisticatedcompat.upgrade.EnchantersUpgradeWrapper` implements `ITickableUpgrade`.
- **Type:** factory `EnchantersUpgradeWrapper::new`. Limite 1 por storage. Container `EnchantersUpgradeContainer` (FilterLogicContainer, 3 slots).
- **Receita:** `data/arssophisticatedcompat/recipe/enchanters_upgrade.json` (shapeless: template + ars_nouveau:enchanting_apparatus + source_gem + gold_ingot + lapis_lazuli).

## Comportamento observado (bytecode)
- **Constante:** `SOURCE_PER_DURABILITY = 25`.
- **Filtro:** `FilterLogic` (3 slots); `setEmptyAllowListMatchesEverything()`.
- **Tick:** servidor, a cada 20 ticks, quando habilitado. Procura primeiro `SourceStorageUpgradeWrapper` no mesmo UpgradeHandler com source >= 25. Se ausente, retorna.
- **Seleção:** item danificado, encantado e aceito pelo filtro com menor razão de durabilidade restante (`(maxDamage-damage)/maxDamage`).
- **Reparo:** se `consumeStoredSource(25) >= 25`, copia stack e reduz `damageValue` em 1; grava no slot. 1 ponto de durabilidade por ciclo.
- **Conflitos:** nenhum (`List.of()`).

## Parâmetros/fórmulas
- Custo 25 source / 1 durabilidade. Cadência 20 ticks. 1 item por ciclo.

## Condições/limites/fail-closed
- No-op cliente/desabilitado/sem source suficiente. Só itens danificados+encantados+filtro aceito.

## Interoperabilidade
- Consome source do `SourceStorageUpgradeWrapper` local. Sem hook mutador próprio (NO_MUTATION).

## Evidência
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.EnchantersUpgradeItem`
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.EnchantersUpgradeWrapper`
- Receita/lang/model/tag.

## Limitações
- Sem runtime QA. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
