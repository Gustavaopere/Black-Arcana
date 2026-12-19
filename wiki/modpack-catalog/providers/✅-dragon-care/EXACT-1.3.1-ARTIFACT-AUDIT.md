# Dragon Care 1.3.1 — Exact Physical Artifact Audit

> Auditoria exata do JAR fisicamente instalado. Não é uma alegação de equivalência byte-a-byte com o build do publisher; complementa a superfície declarada na fonte em [`SOURCE-1.3.1-SEMANTIC-SURFACE.md`](SOURCE-1.3.1-SEMANTIC-SURFACE.md).

## Identidade física instalada

| Campo | Valor |
|-------|-------|
| **Arquivo JAR** | `Ice and Fire - Dragon Care-1.3.1 - 1.21.1v.jar` |
| **Caminho instalado** | `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\Ice and Fire - Dragon Care-1.3.1 - 1.21.1v.jar` (via `MODS_PATH.txt`) |
| **Mod ID** | `dragoncare` |
| **Versão declarada (neoforge.mods.toml)** | `1.3.1 - 1.21.1v` |
| **Minecraft / Loader** | `1.21.x` / `NeoForge` (loaderVersion `[2,)`, range neoforge `[21.1,)`, MC `[1.21,1.21.2)`) |
| **SHA-1** | `6366AF9408839A7FC1A50D3751902F772EC62FCE` |
| **SHA-256** | `54E415AD1C2874135C9F0EB7B57E4FF3E16A95841A0FC8CBFCD9FF79D9A57158` |
| **Tamanho físico** | `3.428.289` bytes |
| **Licença declarada** | `MIT` |
| **Autor declarado** | `OrionDragon` |
| **Ponto de entrada** | `com.dragoncare.DragonCare(IEventBus, ModContainer, Dist)` (bus mod) |

## Pin de versão exata da fonte oficial

Repositório oficial: `OrionTheDragon/DragonCare`, módulo NeoForge `Addon`, linha de versão `1.3.1 - 1.21.1v` sobre Minecraft 1.21.1.

> **Nota**: este é um pin de versão declarada da fonte oficial, não uma alegação de equivalência byte-a-byte entre o JAR físico e o build do publisher (reprodutibilidade de build não verificada; binary equality NÃO alegada, fail-closed).

## Dependências declaradas (`META-INF/neoforge.mods.toml`)

| Mod ID | Tipo | Range | Ordering | Side |
|--------|------|-------|----------|------|
| `neoforge` | required | `[21.1,)` | NONE | BOTH |
| `minecraft` | required | `[1.21,1.21.2)` | NONE | BOTH |
| `iceandfire` | required | `[2.0-beta.1,2.2)` | AFTER | BOTH |
| `geckolib` | optional | `[4,)` | AFTER | BOTH |

Host obrigatório: Ice and Fire CE `[2.0-beta.1,2.2)` — o provider é um addon de interações com dragões do host, não um provider de criaturas.

## Mixins declarados

| Mixin config | Classes no JAR |
|--------------|----------------|
| `dragoncare.mixins.json` | `ClampedEntityAttributeMixin`, `DragonAgingMixin`, `DragonBaseEntityMixin`, `DragonCareMixinPlugin` (+ `ApiFamily`), `MobEntityAccessor`, `injection/BeforeDragonSpawnEntity` |
| `dragoncare-gecko.mixins.json` | `compat/gecko/DragonAnimationMaskMixin`, `DragonBaseEntityRendererMixin`, `DragonCareControllersMixin` |
| `dragoncare-tabula.mixins.json` | `compat/tabula/DragonBaseEntityRendererMixin` |
| `dragoncare-worldgen.mixins.json` | `worldgen/DragonCavePieceMixin`, `worldgen/DragonRoostPieceMixin` |

Subpacotes client: `client/AdvancementTabMixin`, `AdvancementWidgetAccessor`, `DragonScreenHandlerAccessor`, `DragonScreenMixin`, `DragonTextureProviderMixin`. Total: 18 classes `.class` sob `com/dragoncare/mixin/**` (incluindo classe interna `DragonCareMixinPlugin$ApiFamily`).

## Estrutura binária (extraída do JAR físico, `jar tf`)

- **527 entradas** no total; **157 classes** `.class`.
- Raízes: `com/dragoncare` (157 classes), `assets/dragoncare` (214 entradas), `data/dragoncare` (103 entradas), `data/neoforge` (1 entry: `loot_modifiers/global_loot_modifiers.json`), `META-INF` (3: `MANIFEST.MF`, `neoforge.mods.toml`).
- Distribuição de classes por subpacote de `com/dragoncare/`:

```
worldgen: 30   dragonphone: 20   client: 18   mixin: 18   mechanics: 16
item: 15       taming: 8        command: 6    network: 5  effect: 4
advancement: 3 block: 3         loot: 3       recipe: 2   event: 2
config: 1      compat: 1        sound: 1      (+ 1 classe top-level: DragonCare)
```

## Superfície zero de spell/ritual (evidência negativa binária)

Varredura dos nomes de classes sob `com/dragoncare/**` contra os marcadores `Spell`, `Ritual`, `Registry`, `Glyph`, `Rite`, `Summon`, `Enchant`, `Mana`, `Incant` (regex case-insensitive, `Select-String`):

| Marcador | Hits | Interpretação |
|----------|------|---------------|
| `Spell` | 0 | — |
| `Ritual` | 0 | — |
| `Glyph` | 0 | — |
| `Summon` | 0 | — |
| `Enchant` | 0 | — |
| `Incant` | 0 | — |
| `Registry` | 1 | `com/dragoncare/dragonphone/DragonRegistryState` — estado interno do Dragon Phone, **não** é registry de magias |
| `Rite` | 2 | falsos positivos por substring case-insensitive em `…rItem`/`…sRItem` (`item/AshSensorItem`, `item/DragonPainkillerItem`) |
| `Mana` | 5 | falsos positivos por substring em `…Manager` (`mechanics/DragonDirtManager`, `mechanics/DragonFamilyManager`, `taming/BondManager`, `taming/DragonTamingManager` + `TamingSession`) |

Confirmação via bytecode (`javap -classpath <jar> -p -s com.dragoncare.effect.ModEffects`): `ModEffects` declara `DeferredRegister<net.minecraft.world.effect.MobEffect>` com exatamente 3 `DeferredHolder`: `PAINKILLING` (`PainkillingEffect`), `ASH_POISONING` (`AshPoisoningEffect`), `MYSTERIOUS_TABLETS` (`MysteriousTabletsEffect`) — superfície de efeito de status vanilla, **nenhum** registry de spell/rito/ação sobrenatural própria.

## Evidências reproduzíveis

```powershell
# Hashes do JAR físico
Get-FileHash "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\Ice and Fire - Dragon Care-1.3.1 - 1.21.1v.jar" -Algorithm SHA1
Get-FileHash "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\Ice and Fire - Dragon Care-1.3.1 - 1.21.1v.jar" -Algorithm SHA256

# Inventário binário
jar tf "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\Ice and Fire - Dragon Care-1.3.1 - 1.21.1v.jar" | Out-File scratch\dragoncare_v2_entries.txt

# Metadados
# (extração seletiva para scratch/; JAR mantido intacto)
#   META-INF/neoforge.mods.toml
#   dragoncare.mixins.json, dragoncare-gecko.mixins.json, dragoncare-tabula.mixins.json, dragoncare-worldgen.mixins.json

# Bytecode
javap -classpath "<jar>" -p -s com.dragoncare.effect.ModEffects
javap -classpath "<jar>" -p -s com.dragoncare.DragonCare
```

## Conclusão da auditoria física

- **Identidade confirmada**: Dragon Care `1.3.1 - 1.21.1v`, mod ID `dragoncare`, Minecraft 1.21.x NeoForge 21.1+, host Ice and Fire `[2.0-beta.1,2.2)`.
- **Hashes registrados**: SHA-1 `6366AF9408839A7FC1A50D3751902F772EC62FCE`, SHA-256 `54E415AD1C2874135C9F0EB7B57E4FF3E16A95841A0FC8CBFCD9FF79D9A57158` (3.428.289 bytes).
- **Superfície binária**: husbandry/support — taming/bond (`taming/`), Dragon Phone (`dragonphone/`), coleta não letal (`item/`), worldgen/estruturas, loot/recipes, 3 efeitos de status (`ModEffects`).
- **Zero superfície de spell/rito/ação mágica própria** confirmada a nível de inventário binário (0 hits reais de marcadores; únicos hits são falsos positivos documentados) — consistente com a superfície declarada na fonte: fechamento `ZERO_SEMANTIC_HUSBANDRY_SUPPORT / +0 STRICT`, denominador 0/0.
- **Binary equality**: não alegada. **Runtime QA**: separado e fail-closed (persistência de bond, correção de dono, proteção de coleta duplicada, sincronização do QTE, UUIDs obsoletos do Dragon Phone, compatibilidade de renderer, coexistência de loot/recipes/worldgen).
