# Evidence and Provenance — Ars 'n' Spells 3.4.5

**Atualização 2026-12-29:** certificação estática movida para o JAR físico 3.4.5 instalado (`d11957e862798c47b41fb0cee175bf3e4ef57676`). Dossiê principal: [EXACT-BINARY-3.4.5.md](EXACT-BINARY-3.4.5.md). O material 3.3.4/3.4.3 permanece histórico. Referência histórica de rituais: [EXACT-BINARY-RITUALS-3.3.4.md](EXACT-BINARY-RITUALS-3.3.4.md).

## Physical pack authority

- JAR: `ars_n_spells-3.4.5.jar`
- mod id: `ars_n_spells`
- version: `3.4.5`
- SHA-1: `d11957e862798c47b41fb0cee175bf3e4ef57676`
- SHA-256: `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`
- size: 3.885.178 bytes
- path: `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_n_spells-3.4.5.jar`
- modlist: `Gustavaopere/neoforge-rpg-skilltree` `PROJECT-INSTRUCTIONS/modlist/modlist.md`

## Delta 3.4.3 -> 3.4.5 (auditado)
- 640 entradas comuns, 594 idênticas, 46 alteradas (45 classes + `META-INF/neoforge.mods.toml`).
- 37 entradas novas (11 bundled catalogs + 26 classes novas), 0 remoções de conteúdo.
- Novas superfícies de interoperabilidade: bundled catalogs, coverage verifier/spell inventory reader, compat Chronomancy/Discerning The Eldritch, proxy hiding/neutralização, mixins de compat adicionais e plugin/gates.

## Confiança
- Identidade/hash/metadata/jar entries: HIGH (JAR físico, comandos reproduzíveis).
- Comportamento estático das classes auditadas: HIGH para o escopo documentado.
- Config efetiva do usuário/runtime/QA física/hooks mutadores: NOT_VERIFIED / NOT_TESTED / NOT_CERTIFIED.

## Clean-room
Somente comportamento factual para interoperabilidade. Sem cópia de implementação/assets/texto proprietário para uso em runtime.
