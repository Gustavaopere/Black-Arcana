# Apprentice’s Codex 1.0.1.1 · escopo técnico para perks

O [índice de objetos](INDEX.md) separa contrato estático, integração mutadora e teste físico. Esta revisão cobre a distribuição `apprenticecodex` para Minecraft 1.21.1, NeoForge 21.1.250 e Java 21. Os documentos de 0.9.7.1 e 1.0.1 são históricos.

## Qual versão usar

- [Modlist do RPG, entrada 038](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md#L1066), blob `5886f09c5e89dc556f402de26edd017e20c705be`. [Dossiê do pacote](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Armor%2C%20Tools%2C%20and%20Weapons%20%2B%20Magic/%E2%9C%85-apprentices-codex%20v1.0.1.1.md), blob `d89ce0334f497409682d417972403cd34d966f59`.
- [CurseForge 1450885, arquivo 9773393](https://www.curseforge.com/minecraft/mc-mods/apprentices-codex/files/9773393). `apprentice_codex-1.0.1.1-mc1.21.1.jar`, 11.870.671 bytes. SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. SHA-256 `9c5244e75dbca95bdaf48a85f0c189f8456149d1220bad5ff339a86bce04ac86`.
- [Fonte do autor, revisão ba81b048](https://github.com/hexqua/apprentice_codex/tree/ba81b0486aa39e125d2f23ed628c4d3348c6d492). A base de compilação 21.1.249 difere do loader instalado. Conferir no artefato as classes, constantes e recursos citados em cada ficha. A leitura do código esclarece o fluxo e os nomes locais. A identidade do JAR não prova que o pacote foi recompilado a partir desse commit.
- Integrações com [Iron’s Spells 3.16.4, arquivo 9702219](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) e [Iron’s Gems ’n Jewelry 2.0.2](https://modrinth.com/mod/cTagjDuu/version/MCWj9fXj) foram verificadas apenas nos consumidores pertinentes. O [manifesto](EXACT-1.0.1.1-N2-EVIDENCE.json) fixa os hashes. A presença de uma integração opcional no JAR não confirma que o respectivo mod tenha sido carregado.

## Unidade de contagem

Uma ficha por ação, propriedade ou regra independente de integração. Agrupam-se variantes que apenas selecionam coeficientes de um mesmo fluxo, peças de um conjunto com regra compartilhada, estados auxiliares e objetos transitórios em seu contrato de origem. O denominador não é a soma dos registros de tipos diferentes.

O [dossiê original das 94 magias](EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) e seus certificados continuam válidos. A reconciliação bijetiva em `registries.SpellRegistry` usa os IDs compilados. `bloody_arrow` corresponde a [Blood Arrow](blood/blood-arrow.md) e `moon_light` a [Moonlight](eldritch/moonlight.md). As outras 92 correspondem aos arquivos pelo nome com sublinhados convertidos em hífens. Os limites de escopo registrados nos lotes anteriores continuam a descrever aqueles lotes.

| Grupo complementar | Fichas individuais |
|---|---:|
| [accessories](accessories/INDEX.md) | 24 |
| [alchemy](alchemy/INDEX.md) | 5 |
| [amplifiers](amplifiers/INDEX.md) | 7 |
| [armor](armor/INDEX.md) | 7 |
| [attributes](attributes/INDEX.md) | 2 |
| [blocks](blocks/INDEX.md) | 12 |
| [enchantments](enchantments/INDEX.md) | 17 |
| [equipment](equipment/INDEX.md) | 7 |
| [implements](implements/INDEX.md) | 8 |
| [jewelry](jewelry/INDEX.md) | 8 |
| [materials](materials/INDEX.md) | 2 |
| [modules](modules/INDEX.md) | 3 |
| [skills](skills/INDEX.md) | 2 |
| [spellcasting](spellcasting/INDEX.md) | 21 |
| [systems](systems/INDEX.md) | 10 |
| [tools](tools/INDEX.md) | 22 |

**251 fichas** no recorte documentado, com 94 magias preservadas e 157 contratos complementares. O [mapa de componentes](EXACT-1.0.1.1-N2-COMPONENTS.md) identifica a ficha responsável por cada um dos 188 itens, 20 blocos, 13 tipos de entidade de bloco, 81 tipos de entidade, 24 efeitos fixos e 69 tipos de dano. A leitura combinada dos registros, dos recursos e dos consumidores fecha este universo de Nível 2 para o JAR indicado.

### O que mudou na contagem

A [PR anterior](https://github.com/Gustavaopere/Black-Arcana/pull/1274) sustentava os contratos das magias. O índice já indicava 94/94 nos arquivos existentes, com o universo do provider aberto. Esta revisão amplia a contagem por mecânicas que não eram capturadas por aquela lista. Um exemplo é [Wind Leap](skills/wind-leap.md), ação de carga e movimento acessível pela integração com Epic Fight, com regras diferentes das do próprio cetro. Outro é o [perfil Wisdom de joias](jewelry/wisdom.md), cuja aplicação difere da do [encantamento Wisdom](enchantments/wisdom.md).

- Os 17 JSONs de encantamento, dois atributos e dois parâmetros de habilidade correspondem individualmente a fichas. A contribuição do Codex para uma dependência é catalogada no ponto em que modifica o resultado. Ver a condição de Apotheosis em [nível da mesa](attributes/max-enchantment-table-level.md), os perfis de [execução remota](systems/remote-owner-cast.md) e o [bônus Haunted](systems/haunted-bonus.md) do [Malum 1.8.2](https://modrinth.com/mod/jgzwYsAN/version/BIbVs1fo).
- As 28 peças de armadura têm parâmetros por slot em sete fichas de conjunto. Três níveis de Mana Force Release Device compartilham implementação e ficha, com parâmetros por nível. Os sete pares de recursos do [sistema de cargas](implements/spellcaster-rounds.md) incluem os cinco componentes de fabricação. O fragmento de extração é consumido pela [bancada](blocks/spellcaster-workbench.md). Um molde, uma aparência, um intermediário de receita ou um estado de tinta sem efeito independente não constitui uma habilidade.
- As condições de presença do mod são parte dos contratos. Epic Fight, Malum e Create constam da modlist de referência. Magitech e Iron’s Artifice não foram encontrados nela. A publicação de um item condicional não assegura sua obtenção. Recursos de idioma, modelos, som, renderização, geração de dados, visualização no JEI e GameTests servem de suporte. Eventos, pacotes, mixins e integrações que afetam autorização, custo, autoria ou estado estão vinculados às respectivas fichas.
- As fontes de dano e tags são classificadores. [Combat Tools](systems/combat-damage.md) mostra onde surgem fatores adicionais e o que o evento realmente observa. A tabela de [55 multiplicadores](systems/damage-multipliers.md) tem granulometria diferente da lista de fontes. Um componente com comportamento reutilizável próprio, como [Arcane Charge](systems/arcane-charge.md), tem contrato individual mesmo quando o produtor já estava certificado.

Os contratos adicionais usam `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`. A prova anterior das magias conserva o grau registrado em cada certificado. Todas as conclusões se limitam ao conteúdo publicado na versão fixada. Mudança relevante de versão, pacote ou evidência de uma lacuna funcional exige reconciliação do que mudou.

Os GameTests do autor referenciados nas fichas pertencem à árvore de fonte fixada. Não há classes no pacote `/gametest/` do JAR publicado. Seus cenários orientam QA futura. A CI do Black Arcana valida outro projeto e não executa esses cenários do provider.

## Como reproduzir sem iniciar o jogo

Na pasta deste documento, com JDK 21, Python 3.9 ou superior e acesso ao CDN, descarregar em diretório temporário. O trecho confere o artefato, as entradas seladas, os sete registros com nomes literais e os dois conjuntos declarados por JSON. A segunda parte reconcilia as cinco tabelas de componentes e resolve as inclusões entre tags de dano do próprio arquivo. Os registros de efeito incluem aqui somente os nomes fixos. A expansão programática está em [School Affinity](alchemy/school-affinity.md).

```bash
export JAR="$(mktemp -d)/apprentice_codex-1.0.1.1-mc1.21.1.jar"
curl -fsSL 'https://mediafilez.forgecdn.net/files/9773/393/apprentice_codex-1.0.1.1-mc1.21.1.jar' -o "$JAR"
python3 - <<'PY'
import hashlib, json, os, pathlib, re, subprocess, zipfile
m = json.loads(pathlib.Path("EXACT-1.0.1.1-N2-EVIDENCE.json").read_text())
jar = pathlib.Path(os.environ["JAR"])
b = jar.read_bytes()
assert len(b) == m["artifact_size_bytes"]
assert hashlib.sha1(b).hexdigest() == m["artifact_sha1"]
assert hashlib.sha256(b).hexdigest() == m["artifact_sha256"]
with zipfile.ZipFile(jar) as z:
    for group in ("class_sha256", "resource_sha256"):
        for k, v in m[group].items():
            assert hashlib.sha256(z.read(k)).hexdigest() == v, k
    for name, expected in m["registries"].items():
        if name.endswith("Registry"):
            cls = "jp.aquafactory.apprenticecodex.registry." + name
            code = subprocess.check_output(["javap", "-p", "-s", "-c", "-classpath", str(jar), cls], text=True)
            keys = re.findall(r"// String ([a-z_0-9]+)$", code.split("static {};")[-1], re.M)
            actual = list(dict.fromkeys(k for k in keys if k != "apprenticecodex"))
        else:
            prefix = "data/apprenticecodex/" + name + "/"
            actual = sorted(pathlib.Path(k).stem for k in z.namelist() if k.startswith(prefix) and k.endswith(".json"))
        assert actual == list(expected), name
        print(name, len(actual))
paths = m["registries"]["SpellRegistry"].values()
assert len(set(paths)) == 94 and all(pathlib.Path(k).is_file() for k in paths)

# O mapa usa os nomes sem o namespace local. IDs compostos e nomes de arquivos
# são confrontados pelas tabelas, mantendo a ordem original dos itens.
page = pathlib.Path("EXACT-1.0.1.1-N2-COMPONENTS.md").read_text()
sections = [s for s in page.split("\n## ")[1:] if "\n| " in s]
assert len(sections) == 5
def rows(n):
    return [[c.strip().strip("`") for c in line.strip("|").split("|")]
            for line in sections[n].splitlines() if line.startswith("| `") or re.match(r"^\| [0-9]+ \|", line)]
regs = m["registries"]
assert [r[1] for r in rows(0)] == regs["ItemRegistry"]
assert set(r[1] for r in rows(1)) - {"—"} == set(regs["BlockEntityRegistry"])
for i, name in enumerate(["BlockRegistry", "EffectRegistry", "EntityRegistry"], 1):
    assert sorted(r[0] for r in rows(i)) == sorted(regs[name])
with zipfile.ZipFile(jar) as z:
    damage = [k for k in z.namelist() if k.startswith("data/apprenticecodex/damage_type/") and k.endswith(".json")]
    assert sorted(pathlib.Path(k).stem for k in damage) == sorted(r[0] for r in rows(4))
    tags = {}
    for k in z.namelist():
        if "/tags/damage_type/" in k and k.endswith(".json"):
            for member in json.loads(z.read(k))["values"]:
                tags.setdefault(member, set()).add(k.split("/")[1] + ":" + pathlib.Path(k).stem)
    for key, display, _ in rows(4):
        seen, todo = set(), ["apprenticecodex:" + key]
        while todo:
            for tag in tags.get(todo.pop(), set()) - seen:
                seen.add(tag)
                todo.append("#" + tag)
        names = sorted(t.removeprefix("apprenticecodex:") for t in seen)
        assert display.replace("`", "") == (", ".join(names) or "—"), key
for i in range(5):
    for row in rows(i):
        links = re.findall(r"\]\(([^)]+\.md)\)", row[-1])
        assert links or (i == 0 and row[1] == "mithril_weave_offcuts")
        assert all(pathlib.Path(k).is_file() for k in links)
print("Linhas reconciliadas", [len(rows(i)) for i in range(5)])
PY
```

Nos comandos por ficha, usar `javap -p -s -c -constants -classpath "$JAR"` com a classe indicada. Para um recurso usar `unzip -p "$JAR" caminho/interno.json`. Os offsets são relativos ao método. Os hashes identificam bytes exatos, enquanto o percurso até o consumidor determina o significado de cada parâmetro. As traduções funcionais são interpretações em português. As chaves de registro permanecem em inglês. Um identificador técnico de família ou de sistema não constitui um novo ID registrável.

## Fronteiras

Os valores publicados são padrões ou expressões. Tags, substituições por datapack, ordem de eventos, permissões, configurações efetivas e resultados em multiplayer exigem teste no servidor. O provider e suas dependências continuam responsáveis pelo cast, pelo recurso debitado e pela aplicação. Uma interação com vários callbacks, ecos ou projéteis não concede por si vários créditos de Mastery. Conferir a ação aceita e preservar proprietário, origem e ciclo no servidor. Black Arcana responde pelas políticas de mundo, RPG Skill Tree pela progressão e Enshrouded pela apresentação.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
