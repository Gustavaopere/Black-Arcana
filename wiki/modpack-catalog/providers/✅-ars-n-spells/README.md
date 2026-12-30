# Ars 'n' Spells 3.4.5

**Prova física 2026-12-29:** [dossiê binário 3.4.5](EXACT-BINARY-3.4.5.md). JAR `ars_n_spells-3.4.5.jar`, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`, SHA-256 `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`, 3.885.178 bytes. Delta auditado 3.4.3→3.4.5: 46 entradas alteradas (45 classes + `META-INF/neoforge.mods.toml`), 37 entradas novas, 0 remoções de conteúdo. Universo catalogável fechado para este artefato: 17 objetos (5 rituais + 12 sistemas). Runtime/QA física/hook mutador permanecem NÃO VERIFICADO/NOT_TESTED/NOT_CERTIFIED.

Status: `✅ CATALOGED / INSTALLED 3.4.5 / SHA-EXACT 3.4.5 / 17 OBJETOS COM CONTRATO ESTÁTICO / UNIVERSO DO PROVIDER FECHADO PARA O ARTEFATO 3.4.5`

## Physical identity

- Mod id: `ars_n_spells`
- Physical JAR: `ars_n_spells-3.4.5.jar`
- Runtime version: `3.4.5`
- SHA-1: `d11957e862798c47b41fb0cee175bf3e4ef57676`
- SHA-256: `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`
- Minecraft: `1.21.1`
- Loader: NeoForge `javafml [4,)` (artefato compilado para 1.21.1/Java 21)
- Modlist: `Gustavaopere/neoforge-rpg-skilltree`, `PROJECT-INSTRUCTIONS/modlist/modlist.md`.

## Evidence layers

1. **Físico/exato 3.4.5** — hash, mod metadata, jar tf, recursos e `javap` por classe/método/campo no JAR SHA-exato.
2. **Delta 3.4.3→3.4.5** — comparação por hash contra evidência extraída 3.4.3 (`scratch/ars-n-spells-343-evidence/extracted`); lista de classes/recursos alterados e novos.
3. **Histórico** — dossiês 3.3.4/3.4.3 preservados como contexto, não como certificação atual.

## Universo catalogável (fechado para 3.4.5)

### Rituais (5)
1. `mana_infusion`
2. `mana_well`
3. `spell_transcription`
4. `spell_uninscription`
5. `spellbook_binding`

### Sistemas (12)
1. `cast-payment-pipeline`
2. `cross-casting-and-proxy-pool`
3. `glyph-press`
4. `imported-glyphs`
5. `mana-unification`
6. `resonance`
7. `school-progression-equipment`
8. `spell-loom-and-carriers`
9. `unified-cooldown`
10. `bundled-catalogs` (novo no delta 3.4.5)
11. `glyph-coverage-and-inventory` (novo no delta 3.4.5)
12. `compat-guards-and-proxy-hiding` (novo no delta 3.4.5)

## Fora do recorte certificado
- UI/client (`client.*`), rede detalhada (`network.*`), gametests, build/infra.
- `combat.*`, `loot.BlankScrollLootModifier`, `icons.IconCatalog`, detalhamento interno não causal além do contrato já documentado.
- IDs de proxy `ars_cross_1..8` são transporte nativo, não magias semânticas independentes.
- Variantes de glyph importado são dinâmicas (manifests/bundled catalogs/ledger) e não entram como lista fixa.

## Limites
- Sem execução de jogo, sem QA física, sem hooks mutadores homologados.
- Config efetiva do usuário: NÃO VERIFICADO.
- Integração RPG/Black Arcana: fail-closed sem adapter/boundary homologado.

## Evidência
- [EXACT-BINARY-3.4.5.md](EXACT-BINARY-3.4.5.md)
- [EVIDENCE-AND-PROVENANCE.md](EVIDENCE-AND-PROVENANCE.md)
- Histórico: [EXACT-BINARY-3.4.3.md](EXACT-BINARY-3.4.3.md), [EXACT-BINARY-RITUALS-3.3.4.md](EXACT-BINARY-RITUALS-3.3.4.md)
