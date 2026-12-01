# Acolyte 1.0.3 — contratos estáticos SHA-exatos (`items/`, recorte restante)

## 1. Identidade do artefato e cadeia de evidência

| Campo | Valor verificado |
|---|---|
| Artefato físico | `acolyte-1.0.3.jar`, mod ID `acolyte`, versão runtime `1.0.3` |
| Tamanho | **621837 bytes** |
| SHA-1 | `ad0abc821f3f8a6573ac19a50970fc1bc46b4275` |
| SHA-256 | `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256` |
| Dump `javap` completo | `javap_all.txt`, SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df` |
| Publisher | CurseForge `1534642 / 8098233`; Modrinth `S1u5j9dB / r0BSsxdc` |
| Dossiê anterior | [EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md](EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) (11 fichas já certificadas) |

O diretório autorizado por `MODS_PATH.txt` é `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods`. O JAR físico lido ali tem os **mesmos** tamanho, SHA-1 e SHA-256 do publisher documentado em [BINARY-CONTRACTS-1.0.3.md](BINARY-CONTRACTS-1.0.3.md): igualdade publisher↔instalado é **evidência suplementar**. O gate canônico permanece `installed_artifact_identity=NOT_VERIFIED`. Leitura somente-leitura; nenhum JAR, config, save ou launcher foi alterado.

Comandos reproduzíveis (JDK 21, Windows):

```powershell
Get-FileHash -Algorithm SHA1   'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
Get-FileHash -Algorithm SHA256 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath '<JAR autorizado>' -p -s -c -constants <classe>
Get-FileHash -Algorithm SHA256 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\javap_all.txt'
python 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\verify_items_batch2.py'
```

Dumps, scripts e relatórios ficam em `scratch/acolyte-103-evidence/` (fora do repositório). O catálogo não publica disassembly, assets nem implementação; registra apenas classe, método, descritor, PC e constante necessários ao contrato.

## 2. Recorte, universo e consumidores

Este dossiê cobre **11 objetos independentes** da família `items/`, em ordem alfabética:

- [`items/spawn-eggs.md`](items/spawn-eggs.md)
- [`items/warrior-tier1-helmet.md`](items/warrior-tier1-helmet.md)
- [`items/warrior-tier2-chestplate.md`](items/warrior-tier2-chestplate.md)
- [`items/warrior-tier2-helmet.md`](items/warrior-tier2-helmet.md)
- [`items/warrior-tier3-chestplate.md`](items/warrior-tier3-chestplate.md)
- [`items/warrior-tier3-helmet.md`](items/warrior-tier3-helmet.md)
- [`items/wizard-tier1-helmet.md`](items/wizard-tier1-helmet.md)
- [`items/wizard-tier2-chestplate.md`](items/wizard-tier2-chestplate.md)
- [`items/wizard-tier2-helmet.md`](items/wizard-tier2-helmet.md)
- [`items/wizard-tier3-chestplate.md`](items/wizard-tier3-chestplate.md)
- [`items/wizard-tier3-helmet.md`](items/wizard-tier3-helmet.md)

As 11 fichas anteriores de `items/` permanecem certificadas no dossiê anterior; com este lote a família passa a ter **22/22 fichas observadas certificadas**. `provider_universe_closed=false`: o inventário identificado no manifesto não prova o universo integral do provider. A barra de contratos é um recorte observado, não encerramento do provider.

| Objeto | Classe | Consumidores / produtores Acolyte observados |
|---|---|---|
| 5 armaduras `warrior_tier*` | `net.raptorzizi.acolyte.item.armor.WarriorArmorItem` | `WARRIOR_TIER1–3`; capacetes em `human/warrior.json` (`equipment.head`), peitorais em `demon/warrior.json` e `human/warrior.json` (`equipment.chest`) |
| 5 armaduras `wizard_tier*` | `net.raptorzizi.acolyte.item.armor.WizardArmorItem` | `WIZARD_TIER1–3`; capacetes em `human/mage.json` (`equipment.head`), peitorais em `demon/mage.json` e `human/mage.json` (`equipment.chest`) |
| 10 IDs de ovo (ficha agregada) | `net.neoforged.neoforge.common.DeferredSpawnEggItem` + `ModItemsRegistry$1/$2` | `ModEntityRegistry` + `DemonSpawner`/`HumanSpawner.spawnRandom`; lang `en_us.json` |

Nenhum consumidor Black Arcana foi acrescentado; não há implementação, adapter ou runtime na `main`.

## 3. Bytecode verificado

Cada linha foi resolvida no dump SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df` por classe, método e tokens presentes. `PC final` é o último offset do corpo selecionado. A presença de um token é checagem de bytecode, não prova de aceitação do efeito em runtime. A tabela completa é gerada pelo verificador em `scratch/acolyte-103-evidence/verify_items_batch2.json`.

| # | Verificação | Classe | Método | PC final | Fatos observados |
|---:|---|---|---|---:|---|
| 1 | registry armaduras | `ModItemsRegistry` | `<clinit>` | 353 | 10 IDs warrior/wizard em PC 187–347; listas WARRIOR/WIZARD_TIER1–3 (List.of) em PC 197–353 |
| 2 | registry ovos | `ModItemsRegistry` | `<clinit>` | 526 | 10 IDs spawn_egg em PC 359–512 |
| 3 | supplier warrior_tier1_helmet | `ModItemsRegistry` | `lambda$static$11` | 24 | slot HELMET, tier1, `hidden(1)`, COMMON, `modelName/textureName` |
| 4 | supplier warrior_tier2_helmet | `ModItemsRegistry` | `lambda$static$12` | 24 | slot HELMET, tier2, `hidden(1)`, COMMON, `modelName/textureName` |
| 5 | supplier warrior_tier2_chestplate | `ModItemsRegistry` | `lambda$static$13` | 24 | slot CHESTPLATE, tier2, `hidden(1)`, COMMON, `modelName/textureName` |
| 6 | supplier warrior_tier3_helmet | `ModItemsRegistry` | `lambda$static$14` | 24 | slot HELMET, tier3, `hidden(1)`, COMMON, `modelName/textureName` |
| 7 | supplier warrior_tier3_chestplate | `ModItemsRegistry` | `lambda$static$15` | 24 | slot CHESTPLATE, tier3, `hidden(1)`, COMMON, `modelName/textureName` |
| 8 | supplier wizard_tier1_helmet | `ModItemsRegistry` | `lambda$static$16` | 24 | slot HELMET, tier1, `hidden(1)`, COMMON, `modelName/textureName` |
| 9 | supplier wizard_tier2_helmet | `ModItemsRegistry` | `lambda$static$17` | 24 | slot HELMET, tier2, `hidden(1)`, COMMON, `modelName/textureName` |
| 10 | supplier wizard_tier2_chestplate | `ModItemsRegistry` | `lambda$static$18` | 24 | slot CHESTPLATE, tier2, `hidden(1)`, COMMON, `modelName/textureName` |
| 11 | supplier wizard_tier3_helmet | `ModItemsRegistry` | `lambda$static$19` | 24 | slot HELMET, tier3, `hidden(1)`, COMMON, `modelName/textureName` |
| 12 | supplier wizard_tier3_chestplate | `ModItemsRegistry` | `lambda$static$20` | 24 | slot CHESTPLATE, tier3, `hidden(1)`, COMMON, `modelName/textureName` |
| 13 | supplier ovo demônio | `ModItemsRegistry` | `lambda$static$21/22/23` | 22 | `DeferredSpawnEggItem`, `10196108/5657425`, `stacksTo(64)` |
| 14 | supplier ovo humano | `ModItemsRegistry` | `lambda$static$25/26/27` | 22 | `DeferredSpawnEggItem`, `14396554/5657425`, `stacksTo(64)` |
| 15 | supplier ovo merchant | `ModItemsRegistry` | `lambda$static$29` | 22 | `4083067/16448250`, `stacksTo(64)` |
| 16 | supplier ovo lieutenant | `ModItemsRegistry` | `lambda$static$30` | 22 | `1710638/11674146`, `stacksTo(64)` |
| 17 | item custom demônio | `ModItemsRegistry` | `lambda$static$24` | 14 | `ModItemsRegistry$1` com `Item$Properties` padrão |
| 18 | item custom humano | `ModItemsRegistry` | `lambda$static$28` | 14 | `ModItemsRegistry$2` com `Item$Properties` padrão |
| 19 |  construtor warrior | `WarriorArmorItem` | `<init>` | 24 | `COSMETIC`, `iconst_0`, `anewarray AttributeContainer`, super `ExtendedArmorItem`, campos finais |
| 20 | construtor wizard | `WizardArmorItem` | `<init>` | 24 | idêntico ao warrior: array 0 e material `cosmetic` |
| 21 | renderer warrior | `WarriorArmorItem` | `supplyRenderer` | 22 | `GenericCustomArmorRenderer` + `CosmeticModel` |
| 22 | renderer wizard | `WizardArmorItem` | `supplyRenderer` | 22 | `GenericCustomArmorRenderer` + `CosmeticModel` |
| 23 | modelo cosmético | `CosmeticModel` | `<init>` | 34 | `String acolyte`, `makeConcatWithConstants`, `ResourceLocation.fromNamespaceAndPath`, campos `model`/`texture` |
| 24 | animação cosmética | `CosmeticModel` | `getAnimationResource(ExtendedArmorItem)` | 7 | `irons_spellbooks:animations/wizard_armor_animation.json` |
| 25 | useOn demônio | `ModItemsRegistry$1` | `useOn` | 67 | `BlockPos.relative`, `DemonSpawner.spawnRandom`, `getPlayer()`, `isCreative`, `shrink(1)`, `SUCCESS`/`sidedSuccess` |
| 26 | useOn humano | `ModItemsRegistry$2` | `useOn` | 67 | `HumanSpawner.spawnRandom` e o mesmo ramo de custo/resultado |
| 27 | spawn aleatório demônio | `DemonSpawner` | `spawnRandom` | 163 | `nextInt(3)`, `DEMON_ARCHER/WARRIOR/MAGE`, `moveTo`, `MobSpawnType.STRUCTURE`, `addFreshEntity` |
| 28 | spawn aleatório humano | `HumanSpawner` | `spawnRandom` | 163 | `HUMAN_ARCHER/WARRIOR/MAGE` e o mesmo fluxo de posição/spawn |

## 4. Fronteira funcional comprovada

A cadeia causal foi interrompida na fronteira observável: o bytecode prova o que Acolyte **declara e entrega** ao host, não o valor final calculado por Iron's/NeoForge. As armaduras entregam `new AttributeContainer[0]` e o material `cosmetic` com defesas zeradas; os ovos declaram cores, holder e `stacksTo(64)`, e os 2 itens custom decidem posição, sorteio e custo. `spawnRandom` é uma tentativa: `EntityType.create` pode devolver `null` e o `addFreshEntity` pertence ao vanilla. Os 10 IDs de armadura **não têm chave de idioma dedicada** em `assets/acolyte/lang/en_us.json` — fato observado e registrado, sem inferir texto exibido.

A segunda leitura crítica revisou as duas classes de armadura, as 31 lambdas, `CosmeticModel`, os dois `useOn`, os dois `spawnRandom`, os arquétipos e o `en_us.json`. A escolha inicial da sobrecarga bridge de `getAnimationResource` (8 PCs) foi corrigida para a implementação `ExtendedArmorItem` (7 PCs); a exigência indevida de chave de idioma para as armaduras foi substituída pelo registro explícito da ausência. Nenhuma divergência material permaneceu.

`installed_artifact_identity=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`. Comparação física de hash exata: confirmada (evidência suplementar).
