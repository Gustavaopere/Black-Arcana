# Ars 'n' Spells — dossiê binário exato 3.4.3

> Documento de evidência estática da versão fisicamente instalada. Substitui, para efeito de certificação atual, as afirmações de comportamento do dossiê 3.3.4. O material 3.3.4 é preservado como histórico superado, não reauditado.

## 1. Identidade do artefato

| Campo | Valor |
|---|---|
| Artefato | `ars_n_spells-3.4.3.jar` |
| Tamanho | 3.761.006 bytes |
| SHA-1 | `540b166576e47c5995e52b1389471846eecf881d` |
| SHA-256 | `872c33575f3be24846c5a8f731f0bb79bcbdd39be4a43dce93e32953bb1192c4` |
| Caminho físico autorizado | `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_n_spells-3.4.3.jar` |
| `modId` | `ars_n_spells` |
| Versão declarada | `3.4.3` |
| Nome exibido | `Ars 'n' Spells` |
| Autor | `otectus` |
| Licença declarada | GNU GPLv3 |
| Loader | NeoForge (`javafml`, `[4,)`), Minecraft 1.21.1, Java 21 |
| Modlist | `Gustavaopere/neoforge-rpg-skilltree`, `PROJECT-INSTRUCTIONS/modlist/modlist.md`, blob `166f3bf5bb4852256b65f832ed081a201ca2ee65` |

O JAR foi tratado como dado somente leitura. Nenhum JAR foi executado, modificado ou extraído dentro da instalação. Metadados, classes e recursos foram copiados exclusivamente para `scratch/ars-n-spells-343-evidence/`.

## 2. Comandos reproduzíveis

```powershell
Get-FileHash -Algorithm SHA1   '<jar>'
Get-FileHash -Algorithm SHA256 '<jar>'
python scratch/ars_n_spells_343_probe.py '<jar>' scratch/ars-n-spells-343-evidence
python scratch/ars_n_spells_343_extract.py '<jar>' scratch/ars-n-spells-343-evidence/extracted
javap -classpath '<jar>' -p -s -c -constants com.otectus.arsnspells.config.AnsConfig
javap -classpath '<jar>' -p -s -c com.otectus.arsnspells.rituals.RitualRegistryHandler
javap -classpath '<jar>' -p -s -c -constants com.otectus.arsnspells.glyph.ImportedGlyphRegistration
```

Índice ZIP: 3.500 entradas; 610 classes sob `com/otectus/arsnspells/`; 640 arquivos relevantes extraídos (classes do provider, `data/ars_n_spells/`, `META-INF/neoforge.mods.toml`).

## 3. Inventário do recorte certificado 3.4.3-A

O recorte contém **14 objetos**. Não é declarado como universo integral do provider; a seção 7 lista raízes observadas mas fora deste corte.

### Rituais

| ID | Classe | Registro 3.4.3 | Gate |
|---|---|---|---|
| `ars_n_spells:spell_uninscription` | `rituals.SpellUninscriptionRitual` | `RitualRegistryHandler.registerRituals()` offsets 19–26 | incondicional |
| `ars_n_spells:mana_infusion` | `rituals.ManaInfusionRitual` | offsets 34–37 | `irons_spellbooks` carregado |
| `ars_n_spells:spell_transcription` | `rituals.SpellTranscriptionRitual` | offsets 39–42 | `irons_spellbooks` carregado |
| `ars_n_spells:spellbook_binding` | `rituals.SpellbookBindingRitual` | offsets 44–47 | `irons_spellbooks` carregado |
| `ars_n_spells:mana_well` | `rituals.ManaWellRitual` | offsets 49–52 | `irons_spellbooks` carregado |

`spliceTablet()` (offsets 70–88) insere as tablets em `RitualRegistry.getRitualItemMap()` sob `ars_n_spells:<path>`. O `registered` boolean garante registro único. As cinco tablets têm recipes `ars_nouveau:enchanting_apparatus` com custos de Source 500 / 1500 / 2000 / 2500 / 2000 respectivamente; quatro recipes são condicionadas a `neoforge:mod_loaded irons_spellbooks`.

### Sistemas

| Objeto | Raiz semântica 3.4.3 | Evidência primária |
|---|---|---|
| Cross casting e pool de proxies | `spell.CrossCastingHandler`, `spell.irons.ArsCrossProxyRegistry` | `POOL_SIZE = 8`; IDs `ars_cross_1..8` gerados por `spellId(int)` |
| Unificação de mana | `bridge.BridgeManager`, `config.ManaUnificationMode` | cinco modos; `enable_mana_unification = true` |
| Progressão escolar e equipamento | `affinity.AffinityCalculator`, `equipment.EquipmentIntegration` | `getDamageBonus(String,int)`, `getPenalty(String,int)` |
| Spell Loom e portadores | `inscription.LoomInscription`, `contract.InscriptionPlan` | `plan`, `planConversion`, `apply`, `applySchoolChange` |
| Glyphs importados | `glyph.ImportedGlyphRegistration`, `glyph.catalog.ImportedGlyphCatalog`, `glyph.runtime.GlyphRuntime` | registro dinâmico em `GlyphRegistry`; `SCHEMA_VERSION = 2` |
| Glyph Press | `block.GlyphPressBlockEntity`, `glyph.recipe.GlyphPressRecipes` | config de capacidade/raio/intervalo; tag `glyph_press_catalysts` |
| Cooldown unificado | `cooldown.UnifiedCooldownManager` | `applyCooldown`, `getRemainingCooldown`; toggles default off |
| Ressonância | `augmentation.ResonanceManager` | `computeResonance`, `getResonance`; `resonance_threshold = 0.95` |
| Pipeline de pagamento de cast | `casting.IronsCastLifecycle`, `casting.AlternativePayment`, `casting.PaymentRecovery` | quote imutável, pernas alternativas, recuperação de débito |

## 4. Parâmetros SHA-exatos (bytecode `AnsConfig` 3.4.3)

Todos os valores abaixo foram lidos no `javap -c -constants` do JAR exato. Linhas citadas são do arquivo `javap/com_otectus_arsnspells_config_AnsConfig.txt`.

| Config | Default | Faixa / observação | Linha |
|---|---|---|---|
| `enable_mana_unification` | `true` | — | 943–946 |
| `enable_resonance_system` | `true` | — | 950–953 |
| `enable_cooldown_system` | `false` | — | 957–960 |
| `enable_progression_system` | `true` | — | 964–967 |
| `enable_affinity_system` | `true` | — | 971–974 |
| `conversion_rate_ars_to_iron` | `1.0` | `0.01..10.0` | 1005–1010 |
| `conversion_rate_iron_to_ars` | `1.0` | `0.01..10.0` | 1014–1019 |
| `hybrid_mana_bar` | `irons` | `irons`/`ars` | 1040–1044 |
| `dual_cost_ars_percentage` | `0.5` | `0..1` | 1048–1053 |
| `dual_cost_iss_percentage` | `0.5` | `0..1` | 1057–1062 |
| `default_max_mana` | `100.0` | `1..100000`, fallback de nativo | 1079–1084 |
| `enable_ars_resonance` | `true` | — | 1210–1213 |
| `enable_irons_resonance` | `true` | — | 1217–1220 |
| `resonance_strength` | `1.0` | `0..10` | 1224–1229 |
| `resonance_threshold` | `0.95` | `0..1`; `0` abre o gate | 1254–1259 |
| `resonance_duration` | `100` ticks | `0..1200`; recompute a 40 ticks | 1296–1301 |
| `max_damage_multiplier` | `5.0` | `1..100` | 1305–1309 |
| `enable_unified_cooldowns` | `false` | exige `enable_cooldown_system` | 1334–1337 |
| `enable_cross_mod_cooldowns` | `false` | — | 1341–1344 |
| `cooldown_category_duration` | `100` ticks | `0..10000` | 1348–1353 |
| `cross_mod_cooldown_multiplier` | `0.5` | `0..10` | 1357–1362 |
| `ritual_mana_infusion_amount` | `500.0` | `1..10000` | 1947–1952 |
| `mana_well_range` | `8` blocos | `1..64` | 1956–1961 |
| `mana_well_regen_rate` | `2.0` por tick | `0.1..100.0` | 1965–1970 |
| `cross_cast_cost_multiplier` | `1.25` | `0.5..5.0` | 2060–2065 |
| `network_request_rate_per_second` | `10` | `1..20` | 2078–2083 |
| `network_request_burst` | `4` | `1..20` | 2087–2092 |
| `allow_ars_spells_in_irons_spellbooks` | `true` | — | 2113–2116 |
| `max_ars_cross_spells_per_irons_spellbook` | `-1` | `-1..64`; limitado a 8 proxies em runtime | 2137–2142 |
| `enable_iron_glyphs` | `true` | server-owned, live reload | 2301–2304 |
| `enable_glyph_press` | `true` | job cancelado se desligado | 2317–2320 |
| `iron_glyph_mana_bonus_policy` | `per_spell` | `per_spell`/`native_per_variant` | 2341–2345 |
| `max_imported_effects_per_spell` | `4` | `1..8`, teto testado 8 | 2349–2354 |
| `max_foreign_emissions_per_cast` | `16` | `1..64`, teto testado 64 | 2367–2372 |
| `max_active_glyph_sessions_per_player` | `8` | `1..32`, teto testado 32 | 2385–2390 |
| `glyph_press_source_capacity` | `4000` | `1000..100000`; conversão mais cara default 3000 | 2403–2408 |
| `glyph_press_source_scan_interval_ticks` | `20` | `5..200`; Press ociosa não escaneia | 2421–2426 |
| `glyph_press_source_radius` | `4` | `1..8`, chunks já carregados | 2430–2435 |

Defaults de config são **valores declarados no spec**, não evidência de config efetiva da instalação. Config efetiva permanece `NÃO VERIFICADO`.

## 5. Glyphs importados — constantes e fronteira

`ImportedGlyphCatalog`: `SCHEMA_VERSION = 2`, `LEGACY_SCHEMA_VERSION = 1`, `MAX_SPELLS = 2048`, `MAX_VARIANTS = 8192`, `MAX_MANIFEST_BYTES = 2097152`, `MAX_ADAPTER_VERSION = 1000`, `LEDGER = /ars_n_spells/glyph_identity_ledger.txt`, `ID_ENCODING = ars_n_spells:iron/<spell namespace>/<spell path>/level_<n>`.

`ImportedGlyphRegistration.register()` (offsets 19–145): `CatalogManifests.discoverAll()` + `RetainedCatalogs.sources()` → `ImportedGlyphCatalog.assemble()` → `install()` → para cada `ImportedGlyphKey`, verificações de colisão em `GlyphRegistry.getSpellpartMap()` e `getGlyphItemMap()`; em colisão registra erro e pula; caso contrário insere `ImportedIronEffect` nos dois mapas e em `EFFECTS`. O número de variantes é dinâmico, derivado dos manifests e do ledger instalados — **não** uma lista fixa de magias no JAR.

`IronGlyphBridge` é a fronteira abstrata observável para o host Iron's: `inventory()`, `liveSpell()`, `levelFor()`, `hasLearned()`, `readScroll()`, `manaCost()`, `startCharge()`, `execute()`, `startChannel()`. A implementação concreta `IronGlyphBridgeImpl` depende de Iron's estar presente; na ausência, `AbsentIronGlyphBridge` é o comportamento fail-closed.

`GlyphKnowledgeBonus.effective(Player,int)` e `excessVariants(Collection<AbstractSpellPart>)` implementam a política `per_spell` vs `native_per_variant` para o bônus de conhecimento de glyphs de Ars Nouveau.

## 6. Recursos de dados 3.4.3

`data/ars_n_spells/` contém 5 recipes `recipe/apparatus/*.json`, recipes de `glyph_press`, `blank_glyph_plate`, `blank_scroll`, `spell_loom`; `ans_glyph_schools/ars_zero.json` com overrides de escola para 5 glyphs do Ars Zero; tags `source_jars`, `cross_cast_blacklist`, `curio_spell_discount`, `glyph_press_catalysts` (`ars_nouveau:source_gem`), `irons_spell_books`; loot modifiers de scroll e loot tables dos dois blocos.

`ans_glyph_schools/ars_zero.json` declara explicitamente: `effect_conjure_blight → eldritch`; `anchor_effect`, `select_effect`, `discard_effect`, `sustain_effect → generic`. Os quatro glyphs de controle de fluxo são mantidos fora de Ender affinity e progressão. A identidade registrada pelo Ars Zero é `ars_zero:anchor_effect` (sem prefixo `glyph_`), não `ars_zero:glyph_anchor_effect`.

## 7. Limites do recorte e raízes fora dele

O JAR 3.4.3 contém raízes adicionais que **não** foram certificadas neste lote: `combat.ArsDamageBridge`/`IronsDamageBridge`, `progression.SpellSchool` e `ProgressionAttributes`, `loot.BlankScrollLootModifier`, `icons.IconCatalog`, `client.glyph.*` (UI), `network.*` (transporte), `mixin.*` e `gametest.*`. Elas são infraestrutura, apresentação ou validação do provider; quando alteram materialmente um contrato aqui certificado, são citadas na ficha correspondente. A ausência de certificação dessas raízes impede declarar o provider integralmente catalogado.

As 8 classes `ArsCrossProxyRegistry.POOL_SIZE` são transporte nativo, não oito magias semânticas; são documentadas dentro da ficha de cross casting.

## 8. Segunda leitura crítica

- Valores de config foram relidos diretamente nas instruções `define`/`defineInRange`, sem uso da tabela automática intermediária, que misturava default e limites.
- A hipótese de que os glyphs importados fossem uma lista estática foi rejeitada: `register()` itera `catalog.keys()` construído em tempo de execução a partir de manifests/ledger. Contagem dinâmica não entra no denominador.
- `enable_cooldown_system`, `enable_unified_cooldowns` e `enable_cross_mod_cooldowns` são `false` no default declarado; qualquer afirmação de cooldown unificado ativo depende de config efetiva não verificada.
- Nenhuma afirmação deste dossiê depende do código-fonte 3.3.3. O material 3.3.4/3.3.3 permanece apenas como histórico.
- Autoauditoria é segunda leitura própria, não revisão independente.
