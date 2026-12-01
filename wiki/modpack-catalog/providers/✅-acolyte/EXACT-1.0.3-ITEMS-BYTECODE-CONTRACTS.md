# Acolyte 1.0.3 — contratos estáticos SHA-exatos (`items/`, primeiro recorte)

## 1. Identidade do artefato e cadeia de evidência

| Campo | Valor verificado |
|---|---|
| Artefato físico | `acolyte-1.0.3.jar`, mod ID `acolyte`, versão runtime `1.0.3` |
| Tamanho | **621837 bytes** |
| SHA-1 | `ad0abc821f3f8a6573ac19a50970fc1bc46b4275` |
| SHA-256 | `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256` |
| ZIP | 469 entradas (359 arquivos, 110 diretórios); 93 classfiles |
| TOML embarcado | `modId="acolyte"`, `version="1.0.3"`, NeoForge `[21.1.205,)`, Minecraft `[1.21,1.21.1]` |
| Publisher | CurseForge `1534642 / 8098233`; Modrinth `S1u5j9dB / r0BSsxdc` |
| Dump `javap` completo | `javap_all.txt`, 93 classes / 649 métodos, SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df` |
| Recorte `items/` | `javap_items.txt`, 9 classes, SHA-256 `2870c2dfbc8c6a1d72df746e23d1f50a81635a01310fef3a0c900f0bcaef3192`; `items_methods_dump.txt`, 31 lambdas de `ModItemsRegistry` |
| Classes auditadas | `net.raptorzizi.acolyte.item.armor.ArcherArmorItem`, `net.raptorzizi.acolyte.item.armor.DemonHornsItem`, `net.raptorzizi.acolyte.item.consumables.DemonHornItem`, `net.raptorzizi.acolyte.item.consumables.DarkHornItem`, `net.raptorzizi.acolyte.registries.ModArmorMaterialRegistry`, `net.raptorzizi.acolyte.registries.ModFoodProperties`, `net.raptorzizi.acolyte.registries.ModPotionRegistry`, `net.raptorzizi.acolyte.entity.armor.CosmeticModel` |

O diretório autorizado por `MODS_PATH.txt` é `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods`. O JAR físico lido ali tem os **mesmos** tamanho, SHA-1 e SHA-256 do publisher documentado em [BINARY-CONTRACTS-1.0.3.md](BINARY-CONTRACTS-1.0.3.md): igualdade publisher↔instalado é **evidência suplementar**. O gate canônico permanece `installed_artifact_identity=NOT_VERIFIED`. Leitura somente-leitura; nenhum JAR, config, save ou launcher foi alterado.

Comandos reproduzíveis (JDK 21.0.12, Windows):

```powershell
Get-FileHash -Algorithm SHA1   'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
Get-FileHash -Algorithm SHA256 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath '<JAR autorizado>' -p -s -c -constants <classe>
Get-FileHash -Algorithm SHA256 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\javap_all.txt'
python 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\verify_items_batch.py'
```

Dumps, scripts e relatórios ficam em `scratch/acolyte-103-evidence/` (fora do repositório). O catálogo não publica disassembly, assets nem implementação; registra apenas classe, método, descritor, PC e constante necessários ao contrato.

## 2. Recorte, universo e consumidores

Este dossiê cobre **11 objetos independentes** da família `items/`, em ordem alfabética:

- [`items/archer-tier1-chestplate.md`](items/archer-tier1-chestplate.md)
- [`items/archer-tier2-chestplate.md`](items/archer-tier2-chestplate.md)
- [`items/archer-tier2-helmet.md`](items/archer-tier2-helmet.md)
- [`items/archer-tier3-chestplate.md`](items/archer-tier3-chestplate.md)
- [`items/archer-tier3-helmet.md`](items/archer-tier3-helmet.md)
- [`items/dark-horn.md`](items/dark-horn.md)
- [`items/demon-horn.md`](items/demon-horn.md)
- [`items/demon-horns-0.md`](items/demon-horns-0.md)
- [`items/demon-horns-1.md`](items/demon-horns-1.md)
- [`items/demon-horns-2.md`](items/demon-horns-2.md)
- [`items/demon-horns-3.md`](items/demon-horns-3.md)

A família `items/` possui 22 fichas; as outras 11 (`spawn-eggs`, warrior e wizard) permanecem **❌ não catalogadas** como contrato estático neste lote. `provider_universe_closed=false`: o inventário identificado no manifesto é de 31 itens diretos (10 eggs agrupados), 14 blocos/BlockItems e demais objetos de suporte; a barra de contratos é um recorte observado, não encerramento do provider.

| Objeto | Classe | Consumidores / produtores Acolyte observados |
|---|---|---|
| 5 armaduras `archer_tier*` | `net.raptorzizi.acolyte.item.armor.ArcherArmorItem` | peitorais em `demon/archer.json` e `human/archer.json` (`equipment.chest`); capacetes apenas em `human/archer.json` (`equipment.head`) |
| 4 armaduras `demon_horns_*` | `net.raptorzizi.acolyte.item.armor.DemonHornsItem` | `ModItemsRegistry.DEMON_HORNS` → `DemonEntity.populateDefaultEquipmentSlots`; receita de `demon_horns_0` |
| `demon_horn` | `net.raptorzizi.acolyte.item.consumables.DemonHornItem` | `ModPotionRegistry`, `AdditionalWanderingHornTrades`, `ModCreativeModeTabs`, 3 loot tables de demônio, receita `demon_horns.json` |
| `dark_horn` | `net.raptorzizi.acolyte.item.consumables.DarkHornItem` | `ModPotionRegistry`, `AdditionalWanderingHornTrades`, `ModCreativeModeTabs`, loot de `lieutenant` |

Nenhum consumidor Black Arcana foi acrescentado; não há implementação, adapter ou runtime na `main`.

## 3. Bytecode verificado

Cada linha foi resolvida no dump SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df` por classe, método e tokens presentes. `PC final` é o último offset do corpo selecionado. A presença de um token é checagem de bytecode, não prova de aceitação do efeito em runtime. A tabela completa é gerada pelo verificador em `scratch/acolyte-103-evidence/verify_items_batch.json`.

| # | Verificação | Classe | Método | PC final | Fatos observados |
|---:|---|---|---|---:|---|

| 1 | registry demon_horn | `ModItemsRegistry` | `<clinit>` | 526 | `String demon_horn` em PC 11; `register` até 21 |
| 2 | registry dark_horn | `ModItemsRegistry` | `<clinit>` | 526 | `String dark_horn` em PC 27; `register` até 37 |
| 3 | registry demon_horns | `ModItemsRegistry` | `<clinit>` | 526 | `String demon_horns_0..3` em PC 43/59/72/85; `List.of` em PC 95 |
| 4 | registry archer tier1 | `ModItemsRegistry` | `<clinit>` | 526 | `String archer_tier1_chestplate` em PC 104; `register` até 117 |
| 5 | registry archer tier2 | `ModItemsRegistry` | `<clinit>` | 526 | `String archer_tier2_helmet` em PC 123 e `archer_tier2_chestplate` em PC 136 |
| 6 | registry archer tier3 | `ModItemsRegistry` | `<clinit>` | 526 | `String archer_tier3_helmet` em PC 155 e `archer_tier3_chestplate` em PC 168 |
| 7 | archer supplier | `ModItemsRegistry` | `lambda$static$6..10` | 24 | `CHESTPLATE`/`HELMET`, `archer_armor`, `archer_armor_tier1..3` |
| 8 | horns supplier | `ModItemsRegistry` | `lambda$static$2..5` | 24 | `HELMET`, `demon_horns_0..3` como model/texture |
| 9 | archer ctor | `ArcherArmorItem` | `<init>` | 24 | `COSMETIC`, `iconst_0`, `anewarray AttributeContainer`, super `ExtendedArmorItem` |
| 10 | archer renderer | `ArcherArmorItem` | `supplyRenderer` | 22 | `GenericCustomArmorRenderer`, `CosmeticModel` |
| 11 | horns ctor | `DemonHornsItem` | `<init>` | 62 | `iconst_2`, `COSMETIC`, super `ExtendedArmorItem` |
| 12 | horns attributes | `DemonHornsItem` | `<init>` | 62 | `MAX_MANA`, `double 125.0d`, `ADD_VALUE`, `MANA_REGEN`, `double 0.35d`, `ADD_MULTIPLIED_BASE` (PC 16–47) |
| 13 | horns renderer | `DemonHornsItem` | `supplyRenderer` | 22 | `GenericCustomArmorRenderer`, `CosmeticModel` |
| 14 | cosmetic model | `CosmeticModel` | `<init>` | 34 | `acolyte`, `geo/\u0001.geo.json`, `textures/models/armor/\u0001.png` |
| 15 | cosmetic animation | `CosmeticModel` | `getAnimationResource` | 7 | `irons_spellbooks`, `animations/wizard_armor_animation.json` |
| 16 | material cosmetic | `ModArmorMaterialRegistry` | `<clinit>` | 38 | `makeArmorMap(0,0,0,0)`, `bipush 15`, `ARMOR_EQUIP_LEATHER`, fconst_0/fconst_0 |
| 17 | material defense map | `ModArmorMaterialRegistry` | `makeArmorMap` | 65 | BOOTS/LEGGINGS/CHESTPLATE/HELMET ← 0 |
| 18 | material repair | `ModArmorMaterialRegistry` | `lambda$static$1` | 6 | `Tags$Items.LEATHERS`, `Ingredient.of` |
| 19 | food properties | `ModFoodProperties` | `<clinit>` | 49 | DEMON_HORN nutrition 3; DARK_HORN nutrition 6; ambos saturation 0 e alwaysEdible |
| 20 | demon use | `DemonHornItem` | `use` | 13 | `startUsingItem`, `InteractionResultHolder.consume` |
| 21 | demon duration | `DemonHornItem` | `getUseDuration` | 2 | `bipush 24` |
| 22 | demon finish | `DemonHornItem` | `finishUsingItem` | 80 | `isClientSide`, `<init>(Holder)`, `isInstantenous`, `dconst_1`, `Item.finishUsingItem` |
| 23 | dark use | `DarkHornItem` | `use` | 13 | `startUsingItem`, `InteractionResultHolder.consume` |
| 24 | dark duration | `DarkHornItem` | `getUseDuration` | 2 | `bipush 24` |
| 25 | dark finish | `DarkHornItem` | `finishUsingItem` | 104 | `isClientSide`, `<init>(Holder,II)` com 0/3, `BAD_OMEN`, `sipush 6000`, `iconst_4` |
| 26 | brewing demon | `ModPotionRegistry` | `addRecipes` | 113 | `AWKWARD`, `DEMON_HORN`, `INSTANT_MANA_TWO`, `Builder.addMix` (PC 0–19) |
| 27 | brewing dark | `ModPotionRegistry` | `addRecipes` | 113 | `POTION_CONTENTS`, `OMINOUS_BOTTLE`, `OMINOUS_BOTTLE_AMPLIFIER=4`, `BrewingRecipe` (PC 22–113) |
| 28 | demon equipment | `DemonEntity` | `populateDefaultEquipmentSlots` | — | `DEMON_HORNS`, `nextInt`, `EquipmentSlot.HEAD` quando `head==null` |

## 4. Fronteira funcional comprovada

A cadeia causal foi interrompida na fronteira observável: o bytecode prova o que Acolyte **declara e entrega** ao host, não o valor final calculado por Iron's/NeoForge. `ADD_MULTIPLIED_BASE` é operação da base, não mana por tick; `INSTANT_MANA` não tem quantidade convertida localmente; `alwaysEdible` não elimina a liquidação de `Item.finishUsingItem`; loot e archetypes são entradas de pool, não garantia. Os recursos de modelo/textura/animação são localizadores lidos, não assets copiados.

A segunda leitura crítica revisou `CosmeticModel`, as quatro classes de item, `ModArmorMaterialRegistry`, `ModFoodProperties`, `ModPotionRegistry`, as 31 lambdas e os consumidores de trade/equipamento. A omissão anterior dos dois `AttributeContainer` de `DemonHornsItem` foi corrigida nas quatro fichas correspondentes; a atribuição indevida de parâmetros de `BAD_OMEN` a `demon-horn` foi removida; e os consumidores de equipamento foram separados por arquétipo e slot (`equipment.head` apenas em `human/archer.json`, `equipment.chest` em `demon/archer.json` e `human/archer.json`). Nenhuma divergência material permaneceu.

`installed_artifact_identity=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`. Comparação física de hash exata: confirmada (evidência suplementar).
