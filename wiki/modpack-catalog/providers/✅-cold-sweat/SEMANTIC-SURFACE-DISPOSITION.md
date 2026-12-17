# Cold Sweat 2.4.5 - semantic surface disposition

Status: `EXACT PHYSICAL 2.4.5 / ZERO SEMANTIC MAGIC IDENTITIES`

| Surface | Exact activation/lifecycle (javap) | State | Reason |
|---|---|---|---|
| FilledWaterskinItem | use / useOn / inventoryTick / releaseUsing / finishUsingItem | `EXCLUDED` | drink/pour/fill/stored-temperature survival utility |
| WaterskinItem | use / useOn | `EXCLUDED` | water filling and fluid-handler utility |
| ThermometerItem | use | `EXCLUDED` | reads/displays environmental temperature |
| SoulSproutItem | finishUsingItem | `EXCLUDED` | consumable clears fire, then normal food/item settlement |
| SoulspringLampItem | inventoryTick | `EXCLUDED` | automatic fueled thermal modifier while equipped/carried; no discrete cast root |
| MinecartInsulationItem | use | `EXCLUDED` | applies insulation state to minecart |
| InsulatedMinecartItem | useOn | `EXCLUDED` | spawns/places insulated minecart on rails |
| Hearth/Boiler/Icebox/Smokestack/Thermolith blocks | block/device lifecycle | `EXCLUDED` | provider thermal emitter/device infrastructure |
| Insulation / temperature modifiers / effects / capabilities | event/capability/config lifecycle | `EXCLUDED` | passive/environmental body-temperature framework |

## Accounting
- exact semantic magic identities: **0**
- `COUNTED_EXACT`: **0**
- `CONDITIONAL`: **0**
- strict semantic contribution: **+0**

Supernatural theming (Soulspring Lamp/Soul Sprout) is not a discrete spell/cast identity; lamp is periodic provider-owned temperature behavior, sprout is consumable survival item.
