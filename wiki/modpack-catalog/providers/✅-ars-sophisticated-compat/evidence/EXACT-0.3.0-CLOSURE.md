# Ars Sophisticated Compat 0.3.0 - fechamento de universo (evidência exata)

## 1. Identidade do artefato

- JAR físico: `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\arssophisticatedcompat-0.3.0.jar`
- SHA-1: `7cc6c1e1d92d109230f68b6a63dc4bfb13c245a6`
- SHA-256: `113286F68BE4B1EF239A82602E4D11FDC0BE43DB3949227684E235CC789E687A`
- Tamanho: `68871` bytes
- `mods.toml`: `modId="arssophisticatedcompat"`, `version="0.3.0"`, `displayName="Ars Sophisticated Compatibility"`, loader NeoForge `[2,)`, Minecraft `[1.21.1,1.21.2)`, deps `sophisticatedcore`, `sophisticatedbackpacks`, `ars_nouveau`.
- Modlist oficial (#054): `arssophisticatedcompat-0.3.0.jar` v0.3.0.
- Proveniência release: filename/SHA-1 alinhados ao CurseForge File ID 8653384 (projeto 1653477, Sophisticated Backpacks: Ars Compat). Não houve re-download/byte-compare independente nesta sessão.

## 2. Inventário estrutural

Comando: `jar tf arssophisticatedcompat-0.3.0.jar`

Resultado relevante (45 entries):
- 23 classes (incl. inner classes de containers/tabs/wrappers)
- 1 mixin config? NÃO (não há mixins json)
- 10 models de item, 1 lang `en_us.json`, 9 receitas, 1 tag `sophisticatedbackpacks:upgrade`
- metadata: `META-INF/neoforge.mods.toml`, `META-INF/MANIFEST.MF`

Sem diretório de spells/glyphs/rituais/blocks/entities/effects/data registries mágicos próprios. Sem `mixins.*.json`. Sem payload de rede registrado no código inspecionado (sem `registerPayloads`/`PayloadRegistrar`).

## 3. Superfície de registro (bytecode)

`ArsSophisticatedCompat` (`@Mod("arssophisticatedcompat")`, MOD_ID):
- registra `ModDataComponents.COMPONENTS` (SOURCE int, TRANSFER_MODE int, POTION_DURATION int, AUTO_CONSUME bool)
- registra `ModItems.ITEMS`
- registra `ModCreativeTabs.TABS`
- registra GUI client em `FMLClientSetupEvent` -> `ClientSetup.onClientSetup`

`ModItems`: 9 registros (1 template item simples + 8 upgrades).
`ModCreativeTabs`: 1 creative tab `arssophisticatedcompat` com ícone do template e os 8 upgrades.
`ClientSetup`: registra 3 tabs GUI para SourceStorage/Enchanters/PotionJar; Sourcelinks não registram tab de settings (`hideSettingsTab()=true`).

## 4. Universo de objetos próprios

9 objetos provider-owned (todos os itens registrados): 1 template + 8 upgrades.
0 spells/glyphs/rituals/casts próprios.

Componentes de suporte (não contados como objetos independentes): data components, enums SourceLinkType/SourceTransferMode, containers/settings tabs, client setup, creative tab.

## 5. Contratos estáticos comprovados

- Source Storage: base 10000, escala por stackSizeMultiplier do inventário (teto int max), modos INPUT/BOTH/OUTPUT, taxa 1000, tick server-side move source para jars via `SourceUtil.takeSourceMultipleWithParticles` (raio 5 na chamada).
- Sourcelinks (5 variantes): tick a cada 20 ticks, consomem 1 item elegível quando capacidade de destino >= valor, geram source em SourceStorage local ou SourceJar próximo (±5 blocos). Elegibilidade/valores por variante confirmados em `SourceLinkType`.
- Enchanter's: 20 ticks, custo 25 source por 1 durabilidade, repara item encantado danificado selecionado por menor % restante e filtro.
- Potion Jar: 20 ticks, base 24000 ticks escalada por stack multiplier, carrega poções do inventário (consome frasco), mantém efeitos em LivingEntity (limiar 220 ticks, aplica min(240, stored+20), consome 20/ciclo), AUTO_CONSUME default true.
- Template: item simples sem lógica.

## 6. Limites e pendências

- Runtime QA físico: NOT_TESTED.
- Hooks mutadores homologados: NOT_VERIFIED.
- Não comprova comportamento de APIs externas (Ars Nouveau/Sophisticated) além das chamadas observadas.
- Não comprova paridade por re-download independente do publisher (identidade por mapeamento local + metadata).

## 7. Comandos de reprodução

```powershell
Get-FileHash -Algorithm SHA256 .\arssophisticatedcompat-0.3.0.jar
jar tf .\arssophisticatedcompat-0.3.0.jar
jar xf .\arssophisticatedcompat-0.3.0.jar META-INF/neoforge.mods.toml
javap -private -classpath .\arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.ArsSophisticatedCompat
javap -private -classpath .\arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.init.ModItems
javap -private -classpath .\arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceStorageUpgradeWrapper
javap -private -classpath .\arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceLinkUpgradeWrapper
javap -private -classpath .\arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.SourceLinkType
javap -private -classpath .\arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.EnchantersUpgradeWrapper
javap -private -classpath .\arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.PotionJarUpgradeWrapper
```
