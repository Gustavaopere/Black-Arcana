# Create Dragons Plus 1.11.9 — Exact Physical Artifact Audit

> Auditoria exata do JAR fisicamente instalado. Não confundir com a versão 1.11.8b catalogada anteriormente na `main`.

## Identidade física instalada

| Campo | Valor |
|-------|-------|
| **Arquivo JAR** | `CreateDragonsPlus-1.11.9.jar` |
| **Caminho instalado** | `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\CreateDragonsPlus-1.11.9.jar` |
| **Mod ID** | `create_dragons_plus` |
| **Versão declarada (mods.toml)** | `1.11.9` |
| **Minecraft / Loader** | `1.21.1` / `NeoForge` (loaderVersion `[4,)`) |
| **SHA-1** | `67FFCB61207A7DBC6B1E70F0473DDBACB19D44EB` |
| **SHA-256** | `37F05A6775BBE811FE8C2833FA6289A1C704D0B25BDD5F239D343A5C6F62ED8A` |
| **Licença declarada** | `LGPL-3.0-or-later` |
| **Autores** | `DragonsPlus` |
| **URL do projeto** | `https://github.com/DragonsPlusMinecraft/CreateDragonsPlus` |
| **Issue tracker** | `https://github.com/DragonsPlusMinecraft/CreateDragonsPlus/issues` |

## Pin de versão exata da fonte oficial

Repositório oficial: `DragonsPlusMinecraft/CreateDragonsPlus`.

A versão 1.11.9 corresponde ao commit da linha de release/bump para 1.11.9. O `gradle.properties` dessa versão declara:

- `minecraft_version = 1.21.1`
- `mod_id = create_dragons_plus`
- `mod_version = 1.11.9`
- `create_version_production = 6.0.10` (ou superior compatível)
- Integrações opcionais: Ars Nouveau, Aether, Sable, Create Garnished, Create DnD, Dye Depot, Dyenamics, Arts and Crafts, Simulated

> **Nota**: Este é um pin de versão declarada da fonte oficial, não uma alegação de equivalência byte-a-byte entre o JAR físico e o build oficial (reprodutibilidade de build não foi verificada).

## Diferença em relação à versão 1.11.8b (main)

| Aspecto | 1.11.8b (main) | 1.11.9 (físico) |
|---------|----------------|-----------------|
| SHA-1 | `d7afe1cf1c646d1bb5ce152af06e35afcb60b8dd` | `67FFCB61207A7DBC6B1E70F0473DDBACB19D44EB` |
| SHA-256 | não registrado | `37F05A6775BBE811FE8C2833FA6289A1C704D0B25BDD5F239D343A5C6F62ED8A` |
| Versão declarada | `1.11.8b` | `1.11.9` |
| Dependência Create | `[6.0.10,)` | `[6.0.10,)` |

A mudança de versão justifica nova catalogação e novo PR canônico, conforme regras de reabertura por alteração pertinente de artefato/configuração.

## Estrutura de classes (extraída do JAR físico)

Total de classes `.class`: **~380** (contagem aproximada via `jar tf` + `find`)

### Pacotes principais (comum/servidor)

```
plus.dragons.createdragonsplus.common
├── CDPCommon                          # Entry point principal
├── CDPRegistrate                      # Registrate wrapper
├── advancements/                      # Avanços customizados
├── behaviours/                        # Behaviour providers
├── fluids/
│   ├── dragonBreath/                  # Dragon's Breath fluid system
│   ├── dye/                           # Dye fluid variants system
│   ├── hatch/                         # Fluid Hatch block entity
│   ├── pipe/                          # Open pipe effects
│   └── tank/                          # Configurable fluid tanks
├── kinetics/fan/
│   ├── coloring/                      # Bulk Coloring processing
│   ├── freezing/                      # Bulk Freezing processing
│   ├── ending/                        # Bulk Ending processing
│   ├── sanding/                       # Bulk Sanding processing
│   └── ending/                        # Fan processing recipes
├── processing/blaze/                  # Blaze block processing
├── processing/freeze/                 # Block freezer
├── recipe/                            # Recipe builders e converters
├── registrate/builder/                # Custom registrate builders
├── registry/                          # Registries centralizadas
└── config/                            # Configurações (Common, Server, Features, etc.)
```

### Integrações condicionais (carregadas via mixin/event bus se mods presentes)

```
plus.dragons.createdragonsplus.integration
├── CDPIntegrationContributions        # Hub de compatibilidade (dye variants, fan processing, catalysts)
├── CDPCompatFix                       # Fixes de compatibilidade
├── ars_nouveau/
│   ├── ArsNouveauExtension            # Entry point Ars Nouveau
│   ├── DragonBreathMobJarBehavior     # Jar behavior para Ender Dragon → Dragon's Breath
│   └── DragonBreathMobJarFluidHandler # Fluid handler para Containment Jar
├── aether/
│   ├── AetherExtension                # Entry point Aether
│   └── common/kinetics/fan/
│       ├── enchanting/                # Aether Enchanting/Incubation fan processing
│       └── freezing/                  # Aether Freezing compat
├── create_garnished/
├── create_dnd/
├── dyenamics/
├── dye_depot/
├── arts_and_crafts/
├── immersive_engineering/
└── simulated/
```

### Mixins (declarados em `neoforge.mods.toml`)

| Mixin config | Alvo |
|--------------|------|
| `create_dragons_plus.mixins.json` | Create base |
| `create_dragons_plus.sable.mixins.json` | Sable |
| `create_dragons_plus.create_garnished.mixins.json` | Create Garnished |
| `create_dragons_plus.create_dnd.mixins.json` | Create DnD |
| `create_dragons_plus.aether.mixins.json` | Aether |

### Dependências declaradas (neoforge.mods.toml)

| Mod ID | Tipo | Range | Ordering | Side |
|--------|------|-------|----------|------|
| `neoforge` | required | `[21.1.0,)` | NONE | BOTH |
| `minecraft` | required | `[1.21.1, 1.22)` | NONE | BOTH |
| `create` | required | `[6.0.10,)` | AFTER | BOTH |

**Integrações opcionais** (não declaradas como dependências metadata, carregadas via `ModIntegration`/event bus):
- `ars_nouveau`, `aether`, `sable`, `create_garnished`, `create_dnd`, `dyenamics`, `dye_depot`, `arts_and_crafts`, `immersive_engineering`, `simulated`

## Evidências reproduzíveis

```powershell
# Hashes do JAR físico
Get-FileHash "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\CreateDragonsPlus-1.11.9.jar" -Algorithm SHA1
Get-FileHash "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\CreateDragonsPlus-1.11.9.jar" -Algorithm SHA256

# Extração e inspeção
mkdir scratch\create-dragons-plus-1.11.9
cd scratch\create-dragons-plus-1.11.9
jar xf "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\CreateDragonsPlus-1.11.9.jar"
cmd /c "dir /s /b *.class | findstr /v /i \"client ponder model color\" | measure-object -line"

# Inspeção de metadados
cat META-INF/neoforge.mods.toml
cat META-INF/MANIFEST.MF

# Bytecode inspection (exemplos)
javap -classpath . -p plus.dragons.createdragonsplus.common.CDPCommon
javap -classpath . -p plus.dragons.createdragonsplus.integration.ars_nouveau.ArsNouveauExtension
javap -classpath . -p plus.dragons.createdragonsplus.integration.aether.AetherExtension
javap -classpath . -p plus.dragons.createdragonsplus.common.kinetics.fan.coloring.ColoringFanProcessingType
```

## Conclusão da auditoria física

- **Identidade confirmada**: Create Dragons Plus 1.11.9, mod ID `create_dragons_plus`, Minecraft 1.21.1 NeoForge.
- **Hashes registrados**: SHA-1 `67FFCB61207A7DBC6B1E70F0473DDBACB19D44EB`, SHA-256 `37F05A6775BBE811FE8C2833FA6289A1C704D0B25BDD5F239D343A5C6F62ED8A`.
- **Diferença material** vs. versão 1.11.8b na `main`: versão declarada e hashes divergem → novo ciclo de catalogação justificado.
- **Superfície do provider**: Biblioteca de compatibilidade/processamento Create (coloring, freezing, ending, sanding, fluid hatch, tanks) + integrações condicionais com mods mágicos (Ars Nouveau, Aether) e outros Create addons.
- **Nenhuma superfície de spell/ritual/abilidade própria** detectada no bytecode (0 `registerSpell`, 0 `SpellRegistry`, 0 `AbstractSpell`, 0 ritual surface).