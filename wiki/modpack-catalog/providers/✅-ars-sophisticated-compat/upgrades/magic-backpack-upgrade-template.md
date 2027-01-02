# Magic Backpack Upgrade Template (`arssophisticatedcompat:magic_backpack_upgrade_template`)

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
- **ID:** `arssophisticatedcompat:magic_backpack_upgrade_template` (`ModItems.MAGIC_BACKPACK_UPGRADE_TEMPLATE`).
- **Classe:** `net.minecraft.world.item.Item` simples (`registerSimpleItem`). Sem wrapper/tipo de upgrade.
- **Receita:** `data/arssophisticatedcompat/recipe/magic_backpack_upgrade_template.json` (shaped `GMG/SMS/GGG`; G=gold_ingot, M=ars_nouveau:manipulation_essence, S=ars_nouveau:source_gem).
- **Uso:** ingrediente nas receitas dos 8 upgrades (template `T`).

## Comportamento observado
- Nenhuma lógica customizada: sem tick, sem componentes próprios, sem capability, sem container. Função prática: item de crafting.

## Interoperabilidade
- Superfície: ID de item/data pack de receita. Sem hook mutador.

## Evidência
- `ModItems` (`registerSimpleItem("magic_backpack_upgrade_template")`); recipe/model/lang no JAR.

## Limitações
- Item sem lógica de runtime própria. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
