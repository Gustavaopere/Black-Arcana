# Ars Elemancy 1.18.3 — fechamento técnico por ID

O [manifesto](EXACT-1.18.3-N2-EVIDENCE.json) liga os **105 IDs** às fichas e aos **250 arquivos** de receita. Uma família tem um foco, um bracelete, uma essência e três conjuntos de quatro peças. A ficha do foco conserva o caminho da família. A composição dos 7 grupos não mudou. A contagem de peças individuais permite vincular cada entrada a seu slot, parâmetros, consumidores e custo.

## Proveniência e escopo do binário

A [modlist do RPG](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md#L1071) do blob `5886f09c5e89dc556f402de26edd017e20c705be` registra `ars_elemancy-1.21.1-1.18.3.jar` em #043. O [dossiê](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Armor%2C%20Tools%2C%20and%20Weapons%20%2B%20Magic/%E2%9C%85-ars-elemancy%20v1.18.3.md) tem blob `e305854a83c02124a006d68ea5a12f77618fabc7`. O [arquivo oficial 8349780](https://www.curseforge.com/minecraft/mc-mods/ars-elemancy/files/8349780) coincide com o SHA-1 do dossiê e com a identificação da PR #1279.

- `ars_elemancy`, 792 016 bytes, SHA-1 `f7e01437c86fc74e2abb2ad93554dc20c30b214b`, SHA-256 `502366f85dfde7bf13ceef571cc3c2ba9c7960d35fa54d5e2cdf6e8f407fc9cf`.
- Minecraft 1.21.1, NeoForge 21.1.250, JDK 21. A lista atual declara #044 Ars Elemental 0.7.12.1, #047 Ars Nouveau 5.14.0 e #211 Curios 9.6.1+1.21.1. A análise usa publicações oficiais 10042550, 9924713 e 9806453. As referências a 0.7.10.1 e 5.13.1 no [checkpoint original](../../meta/PHASE2T-ARS-ELEMANCY-CHECKPOINT.md) são históricas. Os hashes dos hosts representam as publicações consultadas. Não há suposição de paridade com arquivos locais sem hash.
- `META-INF/jarjar/metadata.json` identifica Sauce 0.0.29.73 em Elemancy com faixa `[0.0.29,)` e Sauce 0.0.77.116 em Elemental com `[0.0.77,)`. Entre os dois, só o segundo atende às duas faixas. Seus caminhos, tamanhos e hashes estão no manifesto. As conclusões de Sauce se referem a esse candidato. A resolução efetiva do loader e alterações posteriores dependem do pack.
- [Fonte correspondente](https://github.com/Lyrellion/Ars-Elemancy/tree/dfb18286106aca1ca39a9b0053d64a1ef5041751). Os 263 JSON sob `data/` têm conteúdo equivalente após leitura JSON nos diretórios `src/main/resources` ou `src/generated/resources` do pin. Isso não afirma equivalência de build. Preservada a [divergência GPL/LGPL](../../meta/PROVENANCE-DELTA-PHASE2T-ARS-ELEMANCY.md). Só se publicam descrições próprias, referências técnicas e resumos de integridade.

## Fechamento do universo

O ZIP tem 683 entradas, 635 arquivos. São 67 classes próprias, 263 dados, 282 recursos de apresentação, 15 entradas de cache, cinco arquivos em `META-INF`, mixin, logo e metadados do pack. `ArsElemancy.<init>` @22/32 registra configurações, @36 os registros e @39 a inicialização. `ModRegistry.registerRegistries` @4–53 liga materiais, blocos, itens, receitas, serializers, aba, componentes e condições. Os registros de blocos, componentes e condições ficam vazios. `ArsNouveauRegistry.init` @0/3/6 chama `registerGlyphs`, `registerPerks` e `linkDamageResistances` com retorno imediato. Os helpers de registro de feitiço e ritual não têm inclusão local. `NetworkManager.register` obtém o registrar de protocolo 1 sem payload próprio.

As 33 entradas de material incluem 12 de suporte e 21 conjuntos próprios. Quatro chaves de tag de dano declaradas no código não criam DamageType ou população de tag local. Os três [PerkSlots](REGISTRIES.md) e os dois registros de upgrade (tipo e serializer) são insumos das peças. `FusedEssence` não tem item registrado. A [apresentação](PRESENTATION.md) e a aba criativa não criam casts. O único mixin amplia [reconhecimento de foco](MIXIN.md). Não se somam novas magias, entidades, rituais, perks, glifos ou blocos.

Os 13 JSON de tags cobrem 7 focos em `curios:an_focus`, 7 braceletes em `curios:bracelet`, 21 armaduras por posição em cada uma das 4 tags vanilla e 4 tags de encantabilidade específicas. As três tags agregadas de encantabilidade de armadura, durabilidade e equipável têm 84 IDs cada. A conferência cruzou membros exatos com cada slot e com as saídas dos JSON. [Aquisição](ACQUISITION.md) distingue 249 conteúdos de receita após normalização. A duplicação física não produz outro item.

## Âncoras JVM do addon

Offsets decimais são locais ao método em `javap -p -c`. Os nomes completos aparecem nas chaves do manifesto. Os relatórios vinculados detalham as condições de servidor e os métodos dos hosts.

| Superfície | Instruções de referência |
| --- | --- |
| Escolas | `ModRegistry.<clinit>` @115–132 Tempest, @139–156 Cinder, @163–180 Silt, @187–205 Mire, @212–230 Vapor, @237–255 Lava. Elemancer usa `SpellSchools.ELEMENTAL`. |
| IDs | `ModItems.<clinit>` @19–115 literais de foco, @236–332 essência e @349–451 bracelete. Construtores de conjuntos médios @137–227, pesados @474–564 e leves @579–669. `ArmorSet$Light/$Medium/$Heavy` registram cabeça, torso, pernas e pés @25/47/69/91. Conferir os sufixos em `BootstrapMethods`. |
| [Foco](FOCI.md) | `ElemancyFocus.applyItemModifiers` @5/13/16/19/20 confirma filtro, fator, constante 2, produto e `addAmplification`. `getBoostMultiplier` @14/177 despacha para @223/241/259/277/295/313/331. `ConfigHandler$Common` @75/89/103/117/131/145/159 inicializa 1,0 com `define` sem faixa explícita. `getDiscount` @3–15 consulta o padrão 0,25 em [0, 0,99] @23–35 da configuração. |
| [Ambiente](CURIOS.md) | `curioTick` @7–68, `applyEnvironmentalEffects` Fire @144–177, Water @180–252, Air @255–333, Earth @336–362 e recursão @364–397. `getAttributeModifiers` @47–75 cobre Earth. |
| [Bracelete](BANGLES.md) | `ElemancyBangle.getAttributeModifiers` @17/223 lê subescolas e seleciona Air @262–304, Anima @315–332, Earth @343–360, Fire @370–435, Summon @446–463, Water @474–533. |
| [Armadura](ARMOR.md) | `ElemancyArmor.getDefaultAttributeModifiers` @2/27/56/81/110 e `getManaDiscount` @2/5/8. `ArmorSet.<clinit>` @0–27 e @30–54 constrói mapas de fraqueza e inverso. A defesa pesada no ramo Elemental é +75. O laço híbrido usa +50 próprio e +25 mapeado. |
| [Consumidores](HOST-CONSUMERS.md) | Distinguir o predicado do foco na parte, seleção para custo, evento da fonte, mitigação por atributo e efeitos de quatro peças. O portador e a vítima podem ser entidades diferentes. |

## Reprodução

Salvar o manifesto ao lado dos JARs externos usando os nomes `elemancy.jar`, `elemental.jar`, `nouveau.jar`, `curios.jar` e `neo.jar`. As URLs estão em `url`. Executar com Python 3, sem inicializar mods. Para conferir o pin, extrair a árvore do commit em `upstream/`.

```python
import hashlib, io, json, zipfile
from pathlib import Path
m = json.loads(Path("EXACT-1.18.3-N2-EVIDENCE.json").read_text())
for key, info in m.items():
    if "parent" in info:
        buf = zipfile.ZipFile(info["parent"] + ".jar").read(info["entry"])
        Path(key + ".jar").write_bytes(buf)
    else:
        buf = Path(key + ".jar").read_bytes()
    assert (len(buf), hashlib.sha1(buf).hexdigest(), hashlib.sha256(buf).hexdigest()) == (
        info["size_bytes"], info["sha1"], info["sha256"])
    z = zipfile.ZipFile(io.BytesIO(buf))
    for n, h in info["entries_sha256"].items():
        assert hashlib.sha256(z.read(n)).hexdigest() == h
z = zipfile.ZipFile("elemancy.jar")
rows = {}
for n in z.namelist():
    if n.startswith("data/") and n.endswith(".json"):
        j = json.loads(z.read(n))
        assert any(f.is_file() and json.loads(f.read_bytes()) == j for f in
                   (Path("upstream/src", t, "resources", n) for t in ("main", "generated")))
        if n.startswith("data/ars_elemancy/recipe/"):
            out = j.get("output", j.get("result"))["id"]
            rows.setdefault(out, []).append(Path(n).stem)
assert len(rows) == 105 and sum(map(len, rows.values())) == 250
assert {i: sorted(v) for i, v in rows.items()} == {
    i: v["recipes"] for i, v in m["elemancy"]["items"].items()}
```

```sh
javap -p -s -c -v -classpath elemancy.jar lyrellion.ars_elemancy.registry.ModItems
javap -p -s -c -v -classpath elemancy.jar lyrellion.ars_elemancy.common.items.foci.ElemancyFocus
javap -p -s -c -v -classpath sauce.jar 'com.alexthw.sauce.common.recipe.ElementalArmorRecipe$Serializer'
```

Escopo `STATIC_TECHNICAL_CATALOG_ONLY`. `NO_MUTATION`. `mutating_hook=NOT_VERIFIED`. `physical_qa=NOT_TESTED`. O contrato não declara aplicação de mixin, configurações efetivas, elegibilidade de Survival, desempenho ou QA multijogador.
