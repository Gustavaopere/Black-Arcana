# Catálogos bundled de glyphs importados

**Estado 3.4.5:** ✅ contrato técnico estático certificado no JAR SHA-exato. Mecânica nova/expandida no delta 3.4.3→3.4.5 (11 arquivos `ars_n_spells/bundled_catalogs/*` + `BundledCatalogs`).

## Contrato técnico estático — 3.4.5

1. **Identidade e proveniência:** `com.otectus.arsnspells.glyph.catalog.BundledCatalogs` (+ `BundledCatalogs$Entry`), integrado por `CatalogManifests.discoverAll()`. Recursos bundled: `ars_n_spells/bundled_catalogs/index.json` (schema_version 1) e 10 catálogos (`alshanex_familiars`, `cataclysm_spellbooks`, `chronomancy`, `darkdoppelganger`, `darkermagic`, `discerning_the_eldritch`, `gtbcs_geomancy_plus`, `irons_envelope_15`, `iss_magicfromtheeast`, `wind_spellbooks`). Provider `ars_n_spells` 3.4.5, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`. Evidência: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md) §§3-5.

2. **Ativação, causalidade e condições:** `discover()` delega para `discover(Function,Predicate,Path,String,String)` com `resourceExists` do classpath, predicate de mod carregado e config path. Lê `INDEX_RESOURCE=/ars_n_spells/bundled_catalogs/index.json`; ausência retorna lista vazia. `parseIndex` valida `schema_version==1`, array `catalogs` (máx 256), nomes únicos (máx 64 chars), `resource` (máx 256) e `when_mod_loaded` opcional. Config opcional `CONFIG_FILE=ars_n_spells/bundled_catalogs.json` (<=2MB) aceita `enable/disable/_comment`; listas inválidas são ignoradas com clear+warn. Propriedades JVM: `ans.bundledCatalogs` / `ans.disableBundledCatalogs` (CSV). Ordem de decisão: disable por property/config → enable por property/config → `when_mod_loaded` satisfeito por `isModLoaded()` → senão desabilitado.

3. **Efeitos primários e secundários:** para cada entrada habilitada, lê recurso obrigatório (`readRequiredResource`) e emite `ImportedGlyphCatalog.Manifest(resource,json,false)`. Loga ativação com nome e condição (`when_mod_loaded` ou `opt-in enabled`). Sem mutação de gameplay direta; efeito é alimentar manifests ao pipeline de glyphs importados.

4. **Parâmetros e fórmulas exatos:** constantes: `INDEX_RESOURCE`, `CONFIG_FILE`, `ENABLE_PROPERTY=ans.bundledCatalogs`, `DISABLE_PROPERTY=ans.disableBundledCatalogs`; schema index `1`; tamanho máximo de config/index/json 2.097.152 bytes; max 256 catalogs/entries. `isModLoaded` usa `ModList.get().isLoaded` com fail-safe false em `RuntimeException`/`LinkageError`. `configPath()` resolve `FMLPaths.CONFIGDIR/ars_n_spells/bundled_catalogs.json` com fail-safe null.

5. **Grafo técnico e consumidores:** `BundledCatalogs.discover()` ← `CatalogManifests.discoverAll()` → união com manifests de config/mod datapack → `ImportedGlyphCatalog.assemble/install` (sistema imported-glyphs). Consumidores downstream: registro de glyphs importados e cobertura/verificação.

6. **Autoria, estado e persistência:** seleção é determinística por index+config+properties+mods carregados. Não persiste estado próprio além de leitura de config; efeitos persistentes ficam no catálogo/ledger de glyphs (ver imported-glyphs).

7. **Interoperabilidade e design de perks:** boundary de dados/configuração. Perks podem depender apenas de IDs de glyph efetivamente registrados; não assumir que catálogo bundled está ativo sem mod/opt-in. Fail-closed em parse/IO/modlist ausente. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`.

8. **Validação e pendências:** `jar tf` (index + 10 JSONs), `javap -private -c/-verbose` em `BundledCatalogs`/`BundledCatalogs$Entry`/`CatalogManifests`. QA de runtime com mods opcionais: NOT_TESTED. Config efetiva do usuário: NÃO VERIFICADO.
