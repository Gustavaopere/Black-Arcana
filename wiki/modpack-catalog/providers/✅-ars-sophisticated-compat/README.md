# Sophisticated Backpacks: Ars Compat 0.3.0

Status: `EXACT PHYSICAL JAR AUDITED / ARS NOUVEAU + SOPHISTICATED BACKPACKS COMPATIBILITY BRIDGE / 9 PROVIDER-OWNED UPGRADE OBJECTS DOCUMENTED / 0 STANDALONE SPELL-GLYPH-RITUAL IDENTITIES / RUNTIME QA FAIL-CLOSED / NO_MUTATION`

## Identidade instalada (evidência física)

- JAR: `arssophisticatedcompat-0.3.0.jar`
- Caminho (MODS_PATH): `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\arssophisticatedcompat-0.3.0.jar`
- Mod ID: `arssophisticatedcompat`
- Versão: `0.3.0`
- Loader/Minecraft: NeoForge (`[21.1,21.2)`) / Minecraft 1.21.1 (`mods.toml`)
- SHA-1: `7cc6c1e1d92d109230f68b6a63dc4bfb13c245a6`
- SHA-256: `113286F68BE4B1EF239A82602E4D11FDC0BE43DB3949227684E235CC789E687A`
- Tamanho: `68871` bytes
- Modlist oficial (linha 054): `arssophisticatedcompat-0.3.0.jar` v0.3.0 - Sophisticated Backpacks: Ars Compat / Sophisticated Backpacks Ars-Nouveau Compatibility.
- Proveniência de release: filename/SHA-1 mapeiam localmente ao CurseForge File ID 8653384 (projeto 1653477, Sophisticated Backpacks: Ars Compat, NeoForge 1.21.1, 2026-08-15). Re-download/byte-compare independente não executado nesta sessão.

## Universo catalogável (fechado por evidência do artefato)

Inventário do JAR (`jar tf`): 45 entries (classes + assets + data). Sem mixins, sem payloads de rede registrados, sem bloco/entidade/efeito/spell/glyph/ritual próprio.

Objetos provider-owned relevantes para interoperabilidade (9):

1. `magic_backpack_upgrade_template` (item ingrediente, sem lógica runtime própria)
2. `source_storage_upgrade` (armazenamento/transferência de Source)
3. `agronomic_sourcelink_upgrade` (conversão de itens em Source)
4. `alchemical_sourcelink_upgrade` (conversão de poções em Source)
5. `mycelial_sourcelink_upgrade` (conversão de comida em Source)
6. `volcanic_sourcelink_upgrade` (conversão de combustível em Source)
7. `vitalic_sourcelink_upgrade` (conversão de produtos de mob em Source)
8. `enchanters_upgrade` (reparo de itens encantados com Source)
9. `potion_jar_upgrade` (armazenamento/manutenção de efeitos de poção)

Identidades semânticas de spell/glyph/ritual próprias do provider: **0**.
Superfícies de suporte (não objetos independentes): `ModItems`, `ModDataComponents` (SOURCE/TRANSFER_MODE/POTION_DURATION/AUTO_CONSUME), `ModCreativeTabs`, `ClientSetup` (registro de 3 abas GUI), containers/settings tabs, `SourceLinkType`/`SourceTransferMode`.

## Limites de autoridade

- Ars Nouveau é autoridade de Source/ISourceTile/SourceUtil/receitas de itens Ars referenciados.
- Sophisticated Backpacks/Core é autoridade de storage/upgrade handler/inventário/stack multiplier/persistência de ItemStack no upgrade.
- Este compat apenas conecta os dois sistemas via upgrades; não possui casts/spells próprios.
- Black Arcana não deve espelhar Source, duplicar conversão/reparo/refresh de poção nem reinterpretar upgrades como cast.

## Estado de QA/runtime

- `mutating_hook`: NOT_VERIFIED (sem hook próprio homologado; NO_MUTATION).
- `physical_qa`: NOT_TESTED (fail-closed).
- Não declarar integração runtime, config efetiva em mundo, nem paridade por source além do artefato.

## Evidência

- Fechamento: [evidence/EXACT-0.3.0-CLOSURE.md](evidence/EXACT-0.3.0-CLOSURE.md)
- Índice: [INDEX.md](INDEX.md)
- Contrato funcional: [FUNCTIONAL-CONTRACT.md](FUNCTIONAL-CONTRACT.md)
- Lifecycle/transação: [TRANSACTION-LIFECYCLE.md](TRANSACTION-LIFECYCLE.md)
- Runtime QA: [RUNTIME-QA.md](RUNTIME-QA.md)
