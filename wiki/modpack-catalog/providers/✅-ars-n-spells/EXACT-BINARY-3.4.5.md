# Ars 'n' Spells — dossiê binário exato 3.4.5

> Documento de evidência estática da versão fisicamente instalada. Atualiza a certificação para o JAR 3.4.5 e registra o delta auditado contra 3.4.5. O material 3.3.4/3.4.5 permanece histórico/superado; não é reexecutado.

## 1. Identidade do artefato

| Campo | Valor |
|---|---|
| Artefato | `ars_n_spells-3.4.5.jar` |
| Tamanho | 3.885.178 bytes |
| SHA-1 | `d11957e862798c47b41fb0cee175bf3e4ef57676` |
| SHA-256 | `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7` |
| Caminho físico autorizado | `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_n_spells-3.4.5.jar` |
| `modId` | `ars_n_spells` |
| Versão declarada | `3.4.5` |
| Nome exibido | `Ars 'n' Spells` |
| Autor | `otectus` |
| Licença declarada | GNU GPLv3 |
| Loader | NeoForge (`javafml`, `[4,)`), Minecraft 1.21.1, Java 21 |
| Modlist | `Gustavaopere/neoforge-rpg-skilltree`, `PROJECT-INSTRUCTIONS/modlist/modlist.md` (entrada `ars_n_spells-3.4.5.jar`) |

O JAR foi tratado como dado somente leitura. Nenhum JAR foi executado, modificado ou extraído dentro da instalação. Evidências foram extraídas para `scratch/ars-n-spells-345-evidence/`.

## 2. Comandos reproduzíveis

```powershell
Get-FileHash -Algorithm SHA1   '<jar>'
Get-FileHash -Algorithm SHA256 '<jar>'
jar tf '<jar>'
javap -classpath '<jar>' -private -verbose -constants com.otectus.arsnspells.glyph.catalog.BundledCatalogs
javap -classpath '<jar>' -private -c com.otectus.arsnspells.glyph.catalog.GlyphCoverageVerifier
javap -classpath '<jar>' -private -c com.otectus.arsnspells.compat.ChronomancyCompat
javap -classpath '<jar>' -private -c com.otectus.arsnspells.compat.DiscerningEldritchCompat
javap -classpath '<jar>' -private -c com.otectus.arsnspells.spell.irons.ArsCrossProxyHiding
javap -classpath '<jar>' -private -c com.otectus.arsnspells.mixin.ArsNSpellsMixinPlugin
```

Índice ZIP: 3.275 arquivos (jar tf). Classes do provider sob `com/otectus/arsnspells/`: 636. Recursos de dados `data/ars_n_spells/`: 31 arquivos. Assets: 2.588 arquivos.

## 3. Delta auditado 3.4.3 -> 3.4.5

| Par | adicionados | removidos | alterados |
|---|---:|---:|---:|
| `3.4.3 -> 3.4.5` | `2635` | `0` | `46` |

Delta recomputado por SHA-256 arquivo-a-arquivo entre árvores extraídas 3.4.3 e 3.4.5 (somente leitura): 640 arquivos em 3.4.3, 3275 em 3.4.5, 594 iguais, 2635 adicionados, 0 removidos, 46 alterados. Ver `evidence-universe-closure-3.4.5.md`.

Comparação por hash de arquivos (extração 3.4.3 em `scratch/ars-n-spells-343-evidence/extracted` vs extração 3.4.5 em `scratch/ars-n-spells-345-evidence/extracted`):

| Métrica | Valor |
|---|---:|
| Arquivos em 3.4.3 | 640 |
| Arquivos em 3.4.5 | 3275 |
| Idênticos | 594 |
| Alterados | 46 |
| Classes alteradas | 45 |
| Recursos alterados | 1 (`META-INF/neoforge.mods.toml`) |
| Adicionados no 3.4.5 | 2635 |
| Removidos (conteúdo real) | 0 |

### Novas entradas relevantes (37 entradas curadas; total de arquivos adicionados = 2635)
- `ars_n_spells/bundled_catalogs/index.json` + 10 catálogos bundled (`alshanex_familiars`, `cataclysm_spellbooks`, `chronomancy`, `darkdoppelganger`, `darkermagic`, `discerning_the_eldritch`, `gtbcs_geomancy_plus`, `irons_envelope_15`, `iss_magicfromtheeast`, `wind_spellbooks`).
- Classes novas: `compat.ChronomancyCompat`, `compat.DiscerningEldritchCompat`, `compat.irons.glyph.IronsSpellInventory$1`, `compat.irons.glyph.SpellInventoryReader*` (4), `glyph.catalog.BundledCatalogs*` (2), `glyph.catalog.GlyphCoverageVerifier*` (2), `glyph.catalog.ImportedGlyphCatalog$RestrictedSpell`, `glyph.catalog.SpellInventoryEntry$Snapshot`, `mixin.irons.MixinClipContextGlyph`, `mixin.irons.MixinIronsArcaneAnvilRecipeMaker`, `spell.irons.ArsCrossProxyHiding` e 8 classes de gametest novas.

### Classes alteradas relevantes para interoperabilidade
- Glyph catalog/registro: `CatalogManifests`, `ImportedGlyphCatalog`, `RetainedCatalogs`, `ImportedGlyphRegistration` (fluxo idempotente), `SpellInventoryEntry`, `GlyphPressPlan*`.
- Compat/glyph runtime: `IronGlyphBridge*`, `IronGlyphBridgeImpl*`, `IronGlyphChannel*`, `IronGlyphCharge`, `IronsSpellInventory`.
- Cross-cast/proxy: `ArsCrossProxyHiding`.
- Mixins/plugin: `ArsNSpellsMixinPlugin`, `MixinManaRegenTick`, `MixinSpellResolverPreCast`, `MixinRaycastBuilderGlyph`, `MixinUtilsTargetBlockGlyph`.
- Comandos: `GlyphReportCommands*`.

Alterações em `gametest.*` não são contrato de runtime de produção; são evidência de teste do fornecedor.

## 4. Universo catalogável auditado (3.4.5)

O universo catalogável deste provider é composto por objetos/mecânicas com contrato técnico observável no JAR SHA-exato. O denominador não é a contagem de classes.

### Objetos certificados (21)
- 5 rituais: `mana_infusion`, `mana_well`, `spell_transcription`, `spell_uninscription`, `spellbook_binding`.
- 16 sistemas: `cast-payment-pipeline`, `cross-casting-and-proxy-pool`, `glyph-press`, `imported-glyphs`, `mana-unification`, `resonance`, `school-progression-equipment`, `spell-loom-and-carriers`, `unified-cooldown`, `bundled-catalogs`, `glyph-coverage-and-inventory`, `compat-guards-and-proxy-hiding`, `cross-mod-damage-scaling`, `curio-spell-discount`, `irons-table-binding-and-extraction`, `ambient-source-jar-synergy`.

### Fora do recorte certificado (observado, não certificado como objeto independente)
- `combat.ArsDamageBridge`/`IronsDamageBridge`, detalhamento completo de `progression.SpellSchool`/`ProgressionAttributes` além do contrato já resumido, `loot.BlankScrollLootModifier`, `icons.IconCatalog`, UI/client (`client.*`), rede (`network.*` payloads detalhados), gametests e infraestrutura de build.
- IDs de proxy `ars_cross_1..8` são transporte nativo, não magias semânticas independentes.
- Variantes de glyph importado são dinâmicas (manifests/ledger/bundled catalogs) e não entram como lista fixa no denominador.

## 5. Evidências de novas mecânicas 3.4.5

### 5.1 Bundled catalogs
`BundledCatalogs` (`INDEX_RESOURCE=/ars_n_spells/bundled_catalogs/index.json`, `CONFIG_FILE=ars_n_spells/bundled_catalogs.json`, `ENABLE_PROPERTY=ans.bundledCatalogs`, `DISABLE_PROPERTY=ans.disableBundledCatalogs`) carrega index JSON (`schema_version=1`, lista `catalogs` com `name/resource/when_mod_loaded`), lê config opcional (enable/disable), aplica propriedades JVM, valida nomes desconhecidos (`warnUnknown`), exige recurso existente e só habilita catálogo quando a condição de mod carregado/opt-in é satisfeita (`isModLoaded`, `isEnabled`). `discoverAll()` em `CatalogManifests` inclui `BundledCatalogs.discover()` antes de fontes de config/mod datapack.

### 5.2 Glyph coverage / inventory
`GlyphCoverageVerifier.verify(...)` compara entradas de inventário Iron's (`SpellInventoryEntry`) com o catálogo importado (`ImportedGlyphCatalog.entry/restricted`) e produz `Result` com contagens/listas de faltantes/retirados/ambíguos; ignora entradas `none` e `ansProxy`, filtra por namespaces quando fornecido. `SpellInventoryReader` faz leitura defensiva (`MAX_LEVEL=99`, fallback school/cast type/rarity, valida IDs namespace:path, sanitiza valores). `GlyphCoverageVerifier.verifyLoaded(...)` usa `ImportedGlyphCatalog.get()` + `IronGlyphBridges.get().inventory()`.

### 5.3 Compat guards e proxy hiding
`ChronomancyCompat.isManaRegenFrozen(Player)` retorna false fora de `ServerPlayer`/mod ausente/reflexão falha; resolve `com.chronomancy.temporal.TemporalPlayerRate.server(ServerPlayer)` e considera congelado quando rate <= 1.0E-4. `RegenSynergyHandler` consulta esse guard antes de regeneração.
`DiscerningEldritchCompat.isSilenced(LivingEntity)` retorna false sem entidade/mod; resolve holder `discerning_the_eldritch:silence_potion_effect` no registry de mob effects e testa `hasEffect`. `MixinSpellResolverPreCast` bloqueia cast quando silenciado.
`ArsCrossProxyHiding` detecta stacks de container só-proxy (`isProxyOnlyStack`), neutraliza scroll proxy perdido (`neutralizeStrayProxyScroll` remove `SPELL_CONTAINER` quando scroll Iron's sem componente cross-mod mas com container proxy-only) e expõe `isSpellContainerStack`. `IronsProxyRecipeHider`/mixins usam essa fronteira para ocultar/neutralizar proxies.

### 5.4 Mixins novos/alterados (fronteira observável)
`ars_n_spells.compat.mixins.json` inclui `irons.MixinClipContextGlyph` e cliente `irons.MixinIronsArcaneAnvilRecipeMaker` (além dos existentes). `ArsNSpellsMixinPlugin` faz gate por presença de classes-alvo (`resourceExists`) e propriedades (`ans.gametest.castProbe`) antes de aplicar mixins Iron's/Ars/client/gametest.

## 6. Parâmetros (sem mudança observada no delta)

Os defaults/faixas certificados em 3.4.5 para `AnsConfig` permanecem ancorados pelas mesmas chaves presentes no JAR 3.4.5 (`javap -constants com.otectus.arsnspells.config.AnsConfig`). Não foi detectada mudança de recurso de config além do `neoforge.mods.toml`. Valores efetivos de config do usuário permanecem NÃO VERIFICADO.

## 7. Limites

- Sem execução de jogo, sem QA física, sem hooks mutadores homologados.
- Catálogo cobre objetos/mecânicas de interoperabilidade auditados; não declara cobertura total de toda classe interna.
- Gametests são evidência do fornecedor, não execução reproduzida nesta sessão.
- Config efetiva da instalação: NÃO VERIFICADO.


- Universo exato de 3.4.5: 21 fichas individuais (17 anteriores + 4 novas raízes semânticas), 100% certificadas no escopo estático do artefato. Ver `evidence-universe-closure-3.4.5.md`.
