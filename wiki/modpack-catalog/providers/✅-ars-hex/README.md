# Ars Hex Unity 5.0.4b

[Índice do mod](INDEX.md) · [Índice geral](../INDEX.md) · [Manifesto de SHA-256](EXACT-5.0.4b-N2-EVIDENCE.json) · [Catálogo de glifo](GLYPH-CARDS-5.0.4b.md)

`████████████████████` **8/8 contratos técnicos estáticos** no conjunto de dependências declarado. Um glifo, uma foice, três threads e três sistemas de interoperabilidade. Há uma única magia própria no [registro exato](EXACT-BINARY-GLYPH-5.0.4b.md). Os callbacks do bumerangue e as várias tags de um mesmo sistema não criam casts adicionais.

## Qual artefato vale para o catálogo

A [modlist](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md) em #045 e o [dossiê](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Adventure%20and%20RPG%20%2B%20Armor%2C%20Tools%2C%20and%20Weapons%20%2B%20Magic/%E2%9C%85-ars-hex%20v5.0.4b.md) fixam `ars_hex-1.21.1-5.0.4b.jar`. Blobs `5886f09c5e89dc556f402de26edd017e20c705be` e `815e4bee8d7b27c35688f43b8926144b128f0ab6`. O dossiê distingue a versão-base da atualização avaliada 5.0.6. A [PR #1375](https://github.com/Gustavaopere/Black-Arcana/pull/1375) permanece como histórico dessa outra versão. Foram corrigidos os cinco contratos e certificados que citavam seu hash. Os três contratos acrescentados têm consumidores independentes na versão da modlist.

- [Publicação 7404679](https://www.curseforge.com/minecraft/mc-mods/ars-hex-unity/files/7404679) · `ars_hex` · 273389 bytes · SHA-1 `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4`, igual ao dossiê · SHA-256 `c87f061e964c2027ee6e5096b00e56421a336c8fd9ccbec35ed4fb435f4a8db5`. Nenhum arquivo do computador do jogador foi solicitado.
- Minecraft 1.21.1, Java 21, NeoForge 21.1.250. Inspeção das publicações de Ars Nouveau 5.14.0, Ars Elemental 0.7.12.1, Iron’s 3.16.4, Malum e Lodestone 1.8.2. As URLs e hashes estão no manifesto. O [pin de fonte](https://github.com/Alexthw46/Ars-Unity/tree/b25528adf8c0135585cd6d654582efa147e0a227) auxilia a leitura. A evidência dos parâmetros vem das classes distribuídas.
- `META-INF/jarjar/metadata.json` de Ars Hex inclui Sauce 0.0.16.46. Ars Elemental inclui 0.0.77.116. Este último é o candidato usado para os contratos `IElementalArmor` no conjunto declarado. A seleção efetiva do loader, outros fornecedores e as configurações implantadas exigem QA própria.

## Cobertura do artefato

O manifesto identifica 32 classes, nove receitas, 19 arquivos de tags, uma definição de mixins e quatro entradas em `META-INF`. `ArsHex.<init>` @11–47 liga a configuração, os registros e a inicialização condicional de Malum e Hexerei. @113–149 liga Iron’s. `ModRegistry.registerRegistries` só conecta as coleções. Consultar [registro](REGISTRIES.md), [aquisição](ACQUISITION.md) e [fronteiras de cliente e rede](MIXIN-NETWORK-BOUNDARIES.md).

| Entrada | Comportamento distinguível |
| --- | --- |
| [Enchanter’s Scythe](equipment/enchanters-scythe.md) | Grava Toque, resolve no golpe, calcula desconto, herda modos de Malum e pode receber nova resolução por impacto. |
| [Soul Shatter](glyphs/soul-shatter.md) | Glifo Necromancy com dano Voodoo e janela de exposição da alma no host. |
| [Magic Proficiency](perks/magic-proficiency.md) | Altera proficiência do causador em dano mágico. |
| [Soul Ward](perks/soul-ward.md) | Altera capacidade e integridade da proteção no portador. |
| [Spirit Spoils](perks/spirit-spoils.md) | Altera o bônus do coletor na geração de espíritos. |
| [Tags de dano](systems/damage-tags.md) | O carregamento de dados conecta fontes de dano a classificações de magia e de elementos. |
| [Armadura e Iron’s](systems/irons-armor.md) | O evento de atributos transforma escolas de armadura em poder de magia de Iron’s. |
| [Dano de Ars e Iron’s](systems/irons-spell-damage.md) | O evento Pre de Ars consulta poder e resistência de Iron’s no pedido de dano. |

As cinco raízes Malum têm cinco receitas condicionais no JAR. Os três sistemas não têm item ou preço autônomo. As cinco partículas Iron’s, iluminação e documentação são apresentação. Hexerei e Hex Casting estão ausentes. Três receitas de vassoura/escova e um staff órfão são recursos dormentes. As tags opcionais de golem e escova dependem de IDs ausentes. Não há novos registros de blocos, entidades ou sons elegíveis nos módulos ativos. O restante, inclusive datagen, interfaces de cliente e código de exemplo, não cria outra mecânica no escopo. O [resumo das perks](PERKS-EQUIPMENT.md) e a [matriz causal](PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md) conservam a trilha de provas anteriores.

## Como reproduzir

Guardar os JARs das URLs do manifesto fora da árvore Git em arquivos `<chave>.jar`. Para `sauce`, usar o arquivo aninhado no JAR `elemental` indicado em `source`. Salvar o manifesto no mesmo diretório. O trecho abaixo confere os artefatos e os membros selecionados com Python 3.

```python
from pathlib import Path
from hashlib import sha1, sha256
from zipfile import ZipFile
import json

m = json.loads(Path("EXACT-5.0.4b-N2-EVIDENCE.json").read_text())
for key, doc in m.items():
    path = Path(key + ".jar")
    if key == "sauce":
        path.write_bytes(ZipFile("elemental.jar").read(doc["source"].split("!/", 1)[1]))
    buf = path.read_bytes()
    assert (len(buf), sha1(buf).hexdigest(), sha256(buf).hexdigest()) == (
        doc["size_bytes"], doc["sha1"], doc["sha256"])
    with ZipFile(path) as z:
        for name, digest in doc["entries_sha256"].items():
            assert sha256(z.read(name)).hexdigest() == digest
with ZipFile("hex.jar") as z:
    assert sum(n.endswith(".class") for n in z.namelist()) == 32
    assert sum("/recipe/" in n and n.endswith(".json") for n in z.namelist()) == 9
    assert sum("/tags/" in n and n.endswith(".json") for n in z.namelist()) == 19
```

Para cada offset, localizar a classe no manifesto, retirar `.class`, trocar `/` por `.` e consultar `javap -p -s -c -v` em Java 21. As entradas `BootstrapMethods` identificam os listeners e os formatos de ID. Exemplos na raiz do Black Arcana com `JAR` apontando para `hex.jar` e `OUT` para um diretório temporário existente.

```sh
javap -p -s -c -v -classpath "$JAR" com.alexthw.ars_hex.ArsHex com.alexthw.ars_hex.iss.ISSCompat
for audit in docs/qa/ars_hex_504b_*.py; do
  python3 "$audit" --self-test && python3 "$audit" --jar "$JAR" --output "$OUT/$(basename "$audit").json" || exit 1
done
```

Os quatro auditores passaram na publicação 7404679 e seus 48 testes sintéticos passaram. Eles cobrem referências, operandos e os fluxos delimitados de atributos e desconto. A inspeção de registros, tags, handlers e consumidores complementa esses testes. Eles não validam gameplay.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · ⛔ `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · ⚠️ `physical_qa=NOT_TESTED`. Usar o servidor como autoridade. Não duplicar débito, espíritos, disparo do cast ou Mastery. Os testes no modpack seguem separados desta certificação.
