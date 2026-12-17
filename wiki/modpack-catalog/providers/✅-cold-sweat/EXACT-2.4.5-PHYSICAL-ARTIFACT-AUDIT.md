# Cold Sweat — Auditoria exata do artefato físico 2.4.5 (instalado)

- **Status:** evidência estática exata do JAR físico instalado; provider sem identidades semânticas de magia/feitiço/ritual/glyph/ação sobrenatural discreta.
- **Mod ID:** `cold_sweat`
- **JAR físico inspecionado:** `ColdSweat-2.4.5.jar`
- **Local (MODS_PATH):** `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ColdSweat-2.4.5.jar`
- **SHA1:** `4e598de6bb2d792ac3855bee445081c9456b613b`
- **SHA256:** `94998dcaa29fe02ef1c610b775c0134ecece4249271773af216be6c8ff0c0f17`
- **Size:** `2749625` bytes
- **Metadata:** `META-INF/neoforge.mods.toml` declara `modId="cold_sweat"`, `version="2.4.5"`, `displayName="Cold Sweat"`, loader `[4,)`, NeoForge dep `[21.1.181,)`, MC `[1.21.1,1.21.2)`.

## Divergência de versão (registrada)
- **Modlist (autoridade de presença/instalação declarada):** `ColdSweat-2.4.3.1.jar` / `2.4.3.1` (neoforge-rpg-skilltree modlist, entrada #102).
- **JAR físico presente no MODS_PATH:** `ColdSweat-2.4.5.jar` / `2.4.5` (hashes acima).
- **Resolução:** contrato estático reancorado no JAR físico 2.4.5. Não afirmar paridade binária 2.4.3.1==2.4.5. O caráter do provider (sistema de temperatura/sobrevivência, sem spells/rituais/glyphs) permanece consistente; universo semântico de magia continua 0.

## Inventário estrutural (JAR 2.4.5)
- Entradas no archive: **1456**
- Classes: **700**
- Recursos não-classe: **756**
- `data/cold_sweat/**`: **178** paths
- Item classes (`common.item`, top-level): **10**
- Block classes (`common/block`, top-level): **10**
- Effect classes (`common/effect`, top-level): **4**
- Temperature modifier classes (`api.temperature.modifier`, top-level): **26**
- Classes com nome spell/ritual/glyph (excl. compat irons_spellbooks): **0** (nenhuma é registry de magia própria do Cold Sweat).

## Superfícies de item com hooks de ativação (javap)
| Item class | Hooks observados |
|---|---|
| `FilledWaterskinItem` | `use(, useOn(, inventoryTick(, finishUsingItem(` |
| `InsulatedMinecartItem` | `useOn(` |
| `MinecartInsulationItem` | `use(` |
| `SoulSproutItem` | `finishUsingItem(` |
| `SoulspringLampItem` | `inventoryTick(` |
| `ThermometerItem` | `use(` |
| `WaterskinItem` | `use(, useOn(` |

## Itens (top-level)
- `ChameleonArmorItem`
- `FilledWaterskinItem`
- `GoatArmorItem`
- `HoglinArmorItem`
- `InsulatedMinecartItem`
- `MinecartInsulationItem`
- `SoulSproutItem`
- `SoulspringLampItem`
- `ThermometerItem`
- `WaterskinItem`

## Blocos (top-level)
- `BoilerBlock`
- `HearthBottomBlock`
- `HearthTopBlock`
- `IceboxBlock`
- `MinecartInsulationBlock`
- `SewingTableBlock`
- `SlushLiquidBlock`
- `SmokestackBlock`
- `SoulStalkBlock`
- `ThermolithBlock`

## Efeitos mob (top-level)
- `FrigidnessEffect`
- `GraceEffect`
- `IceResistanceEffect`
- `WarmthEffect`

## Temperature modifiers (API, top-level)
- `AcclimationTempModifier`
- `ArmorInsulationTempModifier`
- `BiomeTempModifier`
- `BlockTempModifier`
- `CaveBiomeTempModifier`
- `ElevationTempModifier`
- `EntitiesTempModifier`
- `EntityClimateTempModifier`
- `FoodTempModifier`
- `FreezingTempModifier`
- `FrigidnessTempModifier`
- `InventoryItemsTempModifier`
- `MountTempModifier`
- `ShadeTempModifier`
- `SimpleTempModifier`
- `SoulLampTempModifier`
- `SoulSproutTempModifier`
- `SublevelBlockTempModifier`
- `TempModifier`
- `ThermalSourceTempModifier`
- `WarmthTempModifier`
- `WaterTempModifier`
- `WaterskinTempModifier`
- `CuriosTempModifier`
- `SereneSeasonsTempModifier`
- `StormTempModifier`

## Fechamento de universo semântico-mágico
- Busca nominal por classes spell/ritual/glyph no jar (excl. integração irons_spellbooks): **0** hits, nenhum é spell/ritual/glyph do Cold Sweat.
- `ModRegistries` expõe registries de dados/config (Insulator/Fuel/Food/ItemTemp/BlockTemp/BiomeTemp/DimensionTemp/StructureTemp/Mount/EntitySpawnBiome/EntityTemp/EntityClimate/TempEffects/RegistryModifier etc.), não spells/ações mágicas.
- Itens com ativação (`use`/`inventoryTick`/`finishUsingItem`/`useOn`) são utilitários de sobrevivência/temperatura (Waterskin, Soulspring Lamp, Thermometer, Soul Sprout, minecart insulation) — sem cast/spell/ritual/glyph discreto.
- **Conclusão:** provider-owned semantic magic identities = **0**. Universo fechado como `ZERO_SEMANTIC_TEMPERATURE_SURVIVAL_INFRA`.

## Comandos de reprodução
```powershell
Get-FileHash "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ColdSweat-2.4.5.jar" -Algorithm SHA256
jar tf "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ColdSweat-2.4.5.jar"
& "C:\Program Files\Java\jdk-21.0.12\bin\javap.exe" -private -c -s -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ColdSweat-2.4.5.jar" com.momosoftworks.coldsweat.data.ModRegistries
& "C:\Program Files\Java\jdk-21.0.12\bin\javap.exe" -private -c -s -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ColdSweat-2.4.5.jar" com.momosoftworks.coldsweat.common.item.SoulspringLampItem
```

## Limites
- Não afirma paridade 2.4.3.1==2.4.5.
- Sem QA físico/runtime.
- Sem hooks mutadores homologados.
- NO_MUTATION / fail-closed.
