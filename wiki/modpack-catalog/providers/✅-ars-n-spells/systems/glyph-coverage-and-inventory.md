# Cobertura de glyphs e inventário de spells

**Estado 3.4.5:** ✅ contrato técnico estático certificado no JAR SHA-exato. Mecânica nova/expandida no delta 3.4.3→3.4.5 (`GlyphCoverageVerifier`, `SpellInventoryReader`, `SpellInventoryEntry$Snapshot`, alterações em `IronsSpellInventory`).

## Contrato técnico estático — 3.4.5

1. **Identidade e proveniência:** `com.otectus.arsnspells.glyph.catalog.GlyphCoverageVerifier` (+ `Result`), `com.otectus.arsnspells.glyph.catalog.SpellInventoryEntry`/`$Snapshot`, `com.otectus.arsnspells.compat.irons.glyph.SpellInventoryReader` (+ leitores funcionais), `com.otectus.arsnspells.compat.irons.glyph.IronsSpellInventory`. Provider `ars_n_spells` 3.4.5, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`.

2. **Ativação, causalidade e condições:** `GlyphCoverageVerifier.verifyLoaded(namespaces)` obtém `ImportedGlyphCatalog.get()` e inventário via `IronGlyphBridges.get().inventory()` e delega a `verify(catalog, inventory, namespaces)`. `verify` ignora entradas `none`/`ansProxy`, parseia `spellId` (ResourceLocation), filtra por namespace quando conjunto não vazio, e classifica cada spell como registrado (`catalog.entry`) ou restrito (`catalog.restricted`). Também detecta entradas registradas/restritas não vistas no inventário filtrado.

3. **Efeitos primários e secundários:** produz `Result` com contagens (`registered/restricted`) e listas (`missing/restrictedMissing/ambiguous`). Não registra glyphs nem altera catálogo; é diagnóstico/validação de cobertura.

4. **Parâmetros e fórmulas exatos:** `SpellInventoryReader` define `MAX_LEVEL=99`, fallbacks `school=irons_spellbooks:evocation`, `castType=INSTANT`, `rarity=COMMON`; valida IDs por regex namespace/path e `MAX_ID_LENGTH=256`; sanitiza valores numéricos/booleanos com warnings. `GlyphCoverageVerifier` trata spell ID inválido como missing e conflito registrado+restrito como ambiguous.

5. **Grafo técnico e consumidores:** inventário Iron's → `SpellInventoryEntry` snapshot/reader → `GlyphCoverageVerifier.verify*` ← `ImportedGlyphCatalog`/`IronGlyphBridges`. Usado por comandos/report/gametests do fornecedor para auditar cobertura; boundary de observabilidade, não de mutação.

6. **Autoria, estado e persistência:** sem estado persistente próprio; lê estado atual do catálogo e do inventário em memória/runtime.

7. **Interoperabilidade e design de perks:** seguro para telemetria/diagnóstico. Perks não devem inferir suporte de spell só por presença no mod Iron's; a fonte de verdade é a classificação de cobertura/registro.

8. **Validação e pendências:** `javap -private -c` em `GlyphCoverageVerifier`, `SpellInventoryReader`, `SpellInventoryEntry`. Execução de comandos/gametests: NOT_TESTED.
