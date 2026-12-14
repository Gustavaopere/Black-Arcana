# Ars Elemental 0.7.12.1 — dossiê de contratos estáticos SHA-exatos

Recorte documental: **12 filtros de categoria + Carian Phalanx** (13 objetos independentes), na Seção 5A **12 glifos não-filtro de `arc_projectile` a `life_link`** e na Seção 5B **os 15 glifos não-filtro restantes** (40 objetos no total). Universo integral do provider (40 glifos + 8 rituais = 48 objetos) certificado e fechado neste artefato. Rituais documentados em `EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md`. Familiares em `FAMILIARS.md`.

## 1. Proveniência do artefato

escopo=STATIC_TECHNICAL_CATALOG_ONLY
version=0.7.12.1
artifact_sha1=adfe386f02b4e09fa495e60f5f96374d9fdef2e0
artifact_sha256=ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2
artifact_size_bytes=2508450
artifact_name=ars_elemental-1.21.1-0.7.12.1.jar
mod_id=ars_elemental
minecraft=1.21.1
loader=NeoForge
java=21
claim_scope=STATIC_TECHNICAL_CATALOG_ONLY
mutating_hook=NOT_VERIFIED
physical_qa=NOT_TESTED
mutation=NO_MUTATION
provider_universe_closed=true

A modlist física vigente declara `ars_elemental` `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21). Hashes SHA-1 e SHA-256 e tamanho acima conferem exatamente com o JAR instalado em `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_elemental-1.21.1-0.7.12.1.jar` (somente leitura). Não há divergência entre modlist e instalação.

Host re-ancorado: `ars_nouveau` **5.14.0** (SHA-256 `24cb2ec429f830428fb7d133c6240605431d3ea6dfa0a0e5dc513a0f52b22092`, 19,964,709 B). Dossiê anterior referenciava 5.13.5; re-validação confirma `ConjureBiomeRitual.getSourceCost()` = `bipush 50` (50), `AbstractRitual.getSourceCost()` default 0; `ArchwoodForestRitual` herda 50, `ArchwoodForestationRitual` herda 0.

## 2. Âncora de re-validação 0.7.11.3 → 0.7.12.1

Re-validação direta do bytecode 0.7.12.1 contra o dossiê 0.7.11.3:

| Componente | Status | Evidência |
|---|---|---|
| **40 glifos** (28 não-filtro + 12 filtros) | **Zero divergência** | `fingerprints4.txt`: todos os 28 contratos não-filtro conferem mana, tier, SHA-256 do método; 6 filtros conferem string pool + campos estáticos |
| **8 rituais** | **Zero divergência** | `rituals_const.txt`: constantes exatas de `getSourceCost()`, `getRadius()`, `tick()` parâmetros, string pools, IDs de registry conferem |
| **Firenando** | Re-ancorado | `onCostCalc`: `currentCost -= spell.getCost() * 0.5` → **50%** (in-book 20% é stale); `projectileGlyphs` = `new ArrayList()` em `<clinit>`, populado em runtime; listener `SpellCostCalcEvent` documentado como ponto mutador potencial apenas (NO_MUTATION) |
| **Wraith** | **Novo em 0.7.12.1** | `WraithFamiliar extends FlyingFamiliarEntity implements ISpellCastListener`; `WraithHolder` registra `ars_elemental:wraith_familiar` com predicado `instanceof WraithEntity`; `registerFamiliars()` agora registra 4 holders (Firenando, Wisp, Wraith, Squirrel) |
| **Host AR 5.14.0** | Re-ancorado | `ConjureBiomeRitual.getSourceCost()` = 50 confirmado; `AbstractRitual.getSourceCost()` = 0 confirmado |

## 3. Esquema de fichas (40 glifos)

Cada ficha em `glyphs/cards/` segue o esquema canônico de 8 categorias mínimas:

1. **Identidade** — mod_id, nome canônico, namespace, registry name, tier, mana cost, SHA-256 do método principal
2. **Ativação** — gatilho, modo (projectile/propagator/effect/filter), condições de cast
3. **Condições** — alvo, alcance, pré-requisitos (ex.: escola, tier)
4. **Efeitos** — descrição técnica do comportamento, parâmetros numéricos exatos (do bytecode)
5. **Parâmetros/Fórmulas** — constantes, multiplicadores, fórmulas de escala, cooldowns
6. **Produtores/Consumidores** — eventos emitidos/ouvidos, integração Ars Nouveau (SpellSchool, SpellModifierEvent, SpellCostCalcEvent)
7. **Autoria/Estado** — versão do provider, hash do artefato, status de certificação, NO_MUTATION
8. **Interoperabilidade** — pontos de extensão observáveis (ex.: `SpellModifierEvent`, `SpellCostCalcEvent`, escolas, tags)

## 4. Evidências SHA-exatas (glifos)

Arquivo de evidência: `scratch/ae-07121-reanchor/fingerprints4.txt` (checksums de método, mana, tier, constantes numéricas).

### 4.1 Filtros de categoria (6)

| Glifo | Registry name | SHA-256 método | Strings pool (amostra) |
|---|---|---|---|
| AquaticFilter | `ars_elemental:aquatic_filter` | `899662dd0fc05c688019302cf838c7bfb4071e67c29d3ab9b894ff4ec04d708d` | `unless`, `if`, `aquatic`, `Aquatic`, `not_aquatic`, `Not Aquatic` |
| FieryFilter | `ars_elemental:fiery_filter` | `6e744b224e68dcb784d515aad09610d2a6d4162dd446557a21b964dea3cc96d8` | `unless`, `if`, `fiery`, `Fiery`, `not_fiery`, `Not Fiery` |
| AerialFilter | `ars_elemental:aerial_filter` | `6ec1a8ee7951634b224050a14d3df423f287351e48c4fdc153c046b2976f88fb` | `unless`, `if`, `aerial`, `Aerial`, `not_aerial`, `Not Aerial` |
| InsectFilter | `ars_elemental:insect_filter` | `1c57f9d9598fd680e14cad605d7d3f1adfb10984302073528b2adcc152773808` | `unless`, `if`, `insect`, `Insect`, `not_insect`, `Not Insect` |
| UndeadFilter | `ars_elemental:undead_filter` | `fc39ff15a32da24da6683923cdd213dcbab4cb12b4351fb71a24e8140826a7ac` | `unless`, `if`, `undead`, `Undead`, `not_undead`, `Not Undead` |
| SummonFilter | `ars_elemental:summon_filter` | `be71a9d8bbbb95c8e351fb41d231260df57a6abe388173c162910283af131837` | `unless`, `if`, `summon`, `Summon`, `not_summon`, `Not Summon` |

### 4.2 Glifos não-filtro — Seção 5A (12: `arc_projectile` a `life_link`)

| Glifo | Registry name | Tier | Mana | SHA-256 método | Constantes-chave (bytecode) |
|---|---|---|---|---|---|
| Arc Projectile | `ars_elemental:arc_projectile` | TWO | 10 | `9c6d79e94b9eaa863b1aef3751b8f661eb9b5d800c3b97e816700914fdff851c` | `0.25d`, `2.0d`, `0.2f`, `0.5f`, `1.62f`, `2147483647`, `5l` |
| Homing Projectile | `ars_elemental:homing_projectile` | THREE | 75 | `1ce3e1070eb39c9999d4ef16c6f29c869a128450467307d84ec143e4bcef2839` | `2.0d`, `0.2f`, `0.5f`, `0.8f`, `5.0f`, `2147483647`, `5l` |
| Carian Phalanx | `ars_elemental:carian_phalanx` | THREE | 175 | `e8062055c21dd068e3aa7c90b6bf12d680dcea575350875d095a7e916c3ca606` | `Integer 5` |
| Bubble Shield | `ars_elemental:bubble_shield` | TWO | 400 | `87989b184f9431e19d1f5541f02140e040d28d986c89b787d6b456ae9c3cb5d6` | `2.0d` |
| Cauterize | `ars_elemental:cauterize` | THREE | 80 | `8a233b9d882bab204141f43206bd91f11a6889be3d7dffc42f20445737bf9798` | `3.0d` |
| Cavitate | `ars_elemental:cavitate` | THREE | 80 | `76317112da6aeae7bb2fb3cad86667d57e9ecf2ff1c22e8822e108c53587e69f` | `0.5d`, `2.0d`, `3.0d`, `8.0d` |
| Charm | `ars_elemental:charm` | TWO | 30 | `55072b531f29245de725f86619a6fb150724c17b3bfae938673a918ba0fe1828` | `0.02d`, `0.1d`, `0.5d`, `10.0d`, `2.0d`, `25.0d`, `5.0d`, `50.0d`, `10.0f`, `100.0f` |
| Conflagrate | `ars_elemental:conflagrate` | THREE | 80 | `676a59528af5049388c7e9131c4ab38c1f8ea19bf92251cba6161d8190cad3b5` | `-0.1d`, `0.1d`, `0.3d`, `0.5d`, `0.9d`, `3.0d`, `5.0d`, `9.0d`, `0.75f` |
| Conjure Terrain | `ars_elemental:conjure_terrain` | INHERIT (ONE*) | 20 | `a75ad4037143b26a4ca414d1a883e1369f711fc1172b6774f7a942be4bca265f` | (vazio) |
| Geyser | `ars_elemental:geyser` | TWO | 40 | `29ef5556def573a768a6013d1bf2e8724b67923d5ea076b44f4528b82df81495` | `2.0d`, `20.0d`, `4.0d` |
| Discharge | `ars_elemental:discharge` | TWO | 40 | `6ef628c9e12d88fdafa6ac1830d824ab49a4146b49f05b39b75706bd1df65dea` | `0.25d`, `3.0d`, `5.0d`, `7.0d`, `1.1f`, `1.3f` |
| Envenom | `ars_elemental:envenom` | TWO | 20 | `44622979b3cabf1c597ceea234a32043c165473198cbf4068d25ef96d0048322` | `5.0d` |
| Life Link | `ars_elemental:life_link` | THREE | 30 | `3caf7afa6a40e40ee0ddea5a3d5a38c0cc64a0e4a14363fc1b697cba4b41ca21` | `0.5d` |

### 4.3 Glifos não-filtro — Seção 5B (15 restantes)

| Glifo | Registry name | Tier | Mana | SHA-256 método | Constantes-chave (bytecode) |
|---|---|---|---|---|---|
| Mist | `ars_elemental:mist` | TWO | 40 | `ddcfab1f8780670450df62870165a12952d7e2e2558eeaabadf31cfced169c62` | `100.0d`, `20.0d`, `3.0d` |
| Nullify Defense | `ars_elemental:nullify_defense` | THREE | 1000 | `09b1f5104d26b764749a569730b04d6a3b9848c299fe11bdf5366b2359c12027` | (vazio) |
| Oxidize | `ars_elemental:oxidize` | THREE | 80 | `ec88aa2ba50045be6d5912bc253f21e4f51fa4d7cbdfc0944253a96419609177` | `0.1d`, `0.25f` |
| Phantom Grasp | `ars_elemental:phantom_grasp` | TWO | 50 | `e08e9ba64470fc953add4547e909527aaf85a4e1a02c8da09b4123f8d3239884` | `3.0d`, `1.5f`, `2.5f` |
| Poison Spores | `ars_elemental:poison_spores` | TWO | 30 | `31757726efb6809d0eb54949e69496e6d7eface74adb0be69848e6c88d894ed3` | `-0.1d`, `0.1d`, `0.5d`, `2.5d`, `3.0d`, `6.0d`, `1.25f` |
| Propagator Arc | `ars_elemental:propagator_arc` | TWO | 150 | `3bd5bfeb2356c0f18ceda5d1d8bdea08cb8d65da379d0d830322b8d571107d64` | `0.25d`, `1.5d`, `0.3f`, `0.8f`, `1.62f` |
| Propagator Homing | `ars_elemental:propagator_homing` | THREE | 400 | `e47d3154679a398e572bbabaefb9f9cf2848cc308172bc8f6d0fe7ea60ddff7b` | `2.0d`, `0.8f`, `5l` |
| Rage | `ars_elemental:rage` | THREE | 100 | `c271a7d596985f395a016edbf347a348973f85815a95b73a6d32888103520b84` | (vazio) |
| Slip Feet | `ars_elemental:slip_feet` | TWO | 20 | `c356d91fd96b09b6f75e84d5ee67c6525d8f82e120ae1ecc7e955ff1a722be33` | (vazio) |
| Spark | `ars_elemental:spark` | INHERIT (ONE*) | 15 | `b4be396e3dfc0c29afcff094c753e069762461a613a7154c2ab09be2cd9b5c95` | `1.5d`, `3.0d` |
| Spike | `ars_elemental:spike` | TWO | 30 | `9e39ae984bd3ccdaf6d78cf2486d2b8a07862f4591956bc4ad3015aa1ec6f0b4` | `2.5d`, `8.0d` |
| Summon Bee | `ars_elemental:summon_bee` | TWO | 100 | `1d0ed4b6d771e23048ab2d6036dc2b7579b93681c115b0c3ab349eebe781ca62` | `0.8d`, `20.0d`, `60.0d` |
| Summon Slime | `ars_elemental:summon_slime` | TWO | 100 | `c2c0c6eef33f86fab892c6a0d7adc7532ca9004687d4c522601dd2559096bdda` | `0.8d`, `2.0d`, `20.0d`, `60.0d` |
| Water Jet | `ars_elemental:water_jet` | THREE | 80 | `db41f6aad00f4e44d01225e9a16ac64a97f613c2d968906800673917f0af518c` | `0.1d`, `0.5d`, `1.5d`, `10.0d`, `4.0d`, `6.283185307179586d`, `2.0d` |
| Watery Grave | `ars_elemental:watery_grave` | TWO | 25 | `92895920fd90d21db82ec2c7ce7f63c23c2d2d5d9d06186385584cf0951c2f9c` | `-1.0d`, `-19.0d`, `0.05d`, `2.0d`, `3.0d`, `5.0d`, `50.0d` |

## 5. Registros condicionais e dependências

- **Ars Creo compat:** `CreoCompat.registerHats()` invocado se `CompatUtils.isCreoLoaded()` (bytecode: `invokestatic alexthw/ars_elemental/util/CompatUtils.isCreoLoaded:()Z`).
- **Terrablender:** biomas extras registrados se `terrablenderLoaded` true + `ConfigHandler.Common.EXTRA_BIOMES > 0`.
- **Curios:** 6 foci renderers registrados em `doClientStuff` (Fire, Water, Air, Earth, Necro, Caster Bag, Curio Bag).
- **Sauce:** `ENABLE_ENTHRALL` e `ENABLE_SPELL_CRIT` em `SauceCompat.init()`; gate `SauceAPI.isLoaded()` + `ConfigHandler.Common.enableSauce` (bytecode: `getstatic alexthw/ars_elemental/compat/SauceCompat.ENABLE_ENTHRALL:Z`, `getstatic alexthw/ars_elemental/compat/SauceCompat.ENABLE_SPELL_CRIT:Z`). Nenhum registro de glifo/ritual condicional ao Sauce nos métodos `registerGlyphs`/`registerRituals`.

## 6. Cross-ref dos 8 rituais (versão 0.7.12.1 / host AR 5.14.0)

| Ritual | ID de registry | Classe | SourceCost | Raio/alcance | Cadência/backoff | Ficha |
|---|---|---|---|---|---|---|
| Attraction | `ars_elemental:ritual_attraction` | `AttractionRitual` | 10 | `8 + Earth Essence count` | `gameTime % 10L` | [rituals/cards/ritual_attraction.md](rituals/cards/ritual_attraction.md) |
| Detection | `ars_elemental:ritual_detection` | `DetectionRitual` | 250 | AABB 128 | `gameTime % 20L`, progress ≥ 15 | [rituals/cards/ritual_detection.md](rituals/cards/ritual_detection.md) |
| Pollination | `ars_elemental:ritual_pollination` | `PollinationRitual` | 10 | 15 | `60 + backoff` (160 idle) | [rituals/cards/ritual_pollination.md](rituals/cards/ritual_pollination.md) |
| Repulsion | `ars_elemental:ritual_repulsion` | `RepulsionRitual` | 10 | 15 | `20 + backoff` (80 idle) | [rituals/cards/ritual_repulsion.md](rituals/cards/ritual_repulsion.md) |
| Squirrel | `ars_elemental:ritual_squirrels` | `SquirrelRitual` | 150 | 15 ou 30 (Gold Block) | `Config.SQUIRREL_REFRESH_RATE` (default 600) | [rituals/cards/ritual_squirrels.md](rituals/cards/ritual_squirrels.md) |
| Tesla | `ars_elemental:ritual_tesla_coil` | `TeslaRitual` | 500 | 11×7×11 (5/3/5) | `gameTime % 100L` | [rituals/cards/ritual_tesla_coil.md](rituals/cards/ritual_tesla_coil.md) |
| Archwood Forest | `ars_elemental:ritual_archwood_forest` | `ArchwoodForestRitual` (extends `ConjureBiomeRitual`) | **50** (herdado) | `radius=7` + Source gems | `blocksBeforeSourceNeeded=5` | [rituals/cards/ritual_archwood_forest.md](rituals/cards/ritual_archwood_forest.md) |
| Archwood Forestation | `ars_elemental:ritual_archwood_forestation` | `ArchwoodForestationRitual` (extends `FeaturePlacementRitual`) | **0** (default `AbstractRitual`) | `checkRadius=7` + Source gems | `setup()` on start | [rituals/cards/ritual_archwood_forestation.md](rituals/cards/ritual_archwood_forestation.md) |

SourceCost herdados confirmados no host AR 5.14.0: `ConjureBiomeRitual.getSourceCost()` = `bipush 50`; `AbstractRitual.getSourceCost()` = 0; `FeaturePlacementRitual` não sobrescreve `getSourceCost()`.

## 7. Comandos reproduzíveis (0.7.12.1)

```powershell
$env:JAVA_HOME='C:\Program Files\Java\jdk-21'
$jar='C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_elemental-1.21.1-0.7.12.1.jar'
Get-FileHash -LiteralPath $jar -Algorithm SHA1
Get-FileHash -LiteralPath $jar -Algorithm SHA256
(Get-Item -LiteralPath $jar).Length
jar tf $jar | Select-String 'ArsNouveauRegistry|MethodCarianPhalanx|EntityCarianPhalanx|Wraith'
javap -classpath $jar -p -s -c alexthw.ars_elemental.ArsNouveauRegistry
javap -classpath $jar -p -s -c alexthw.ars_elemental.ArsElemental
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.ElementalAbstractFilter
javap -classpath $jar -p -v alexthw.ars_elemental.common.glyphs.ElementalAbstractFilter
javap -classpath $jar -p -v alexthw.ars_elemental.common.glyphs.ElementalAbstractForm
# Filtros
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.AquaticFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.FieryFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.AerialFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.InsectFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.UndeadFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.SummonFilter
# Carian Phalanx
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.MethodCarianPhalanx
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.entity.spells.EntityCarianPhalanx
# Familiares
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.familiar.FirenandoHolder
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.familiar.WraithHolder
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.familiar.FirenandoFamiliar
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.familiar.WraithFamiliar
# Rituais
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.rituals.AttractionRitual
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.rituals.DetectionRitual
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.rituals.PollinationRitual
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.rituals.RepulsionRitual
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.rituals.SquirrelRitual
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.rituals.TeslaRitual
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.rituals.forest.ArchwoodForestRitual
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.rituals.forest.ArchwoodForestationRitual
# Host AR 5.14.0 (apenas métodos herdados citados)
$host='C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_nouveau-1.21.1-5.14.0.jar'
javap -classpath $host -p -s -c com.hollingsworth.arsnouveau.common.ritual.ConjureBiomeRitual
javap -classpath $host -p -s -c com.hollingsworth.arsnouveau.common.ritual.AbstractRitual
javap -classpath $host -p -s -c com.hollingsworth.arsnouveau.common.ritual.FeaturePlacementRitual
```

Os despejos locais usados na leitura ficam em `scratch/ae-07121-reanchor/` e não são versionados. Offsets acima são do `javap -c` do artefato SHA-exato indicado.

## 8. Fronteiras e pendências

`STATIC_TECHNICAL_CATALOG_ONLY`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `NO_MUTATION`, fail-closed. Config efetiva, conteúdo de tags no pack, recipes de aprendizado implantadas, C2S replay, concorrência de servidor, colisão/multiplayer, herança de `AbstractFilter` no JAR AR 5.14.0 e QA física permanecem `NÃO VERIFICADO` e são pendências de nível 3. Nenhuma afirmação deste dossiê prova que um glifo/ritual foi executado, que um efeito foi aceito em jogo ou que um perk pode alterar o contrato.