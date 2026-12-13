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

| [alchemy](alchemy/INDEX.md) | 5 |
| [amplifiers](amplifiers/INDEX.md) | 7 |
| [jewelry](jewelry/INDEX.md) | 8 |
| [materials](materials/INDEX.md) | 2 |

**116 fichas** no recorte documentado, com 94 magias preservadas e 22 contratos complementares. A classificação do conjunto permanece aberta. Faltam os grupos de equipamentos, bancadas, encantamentos, sistemas compartilhados e habilidades condicionais.

## Como reproduzir sem iniciar o jogo

Na pasta deste documento, com JDK 21, Python 3 e acesso ao CDN, descarregar em diretório temporário. O trecho confere o artefato, as entradas seladas, os cinco registros com nomes literais e os dois conjuntos declarados por JSON. Os registros de efeito incluem aqui somente os nomes fixos. A expansão programática está em [School Affinity](alchemy/school-affinity.md).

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
            keys = re.findall(r"// String ([a-z_0-9]+)$", code, re.M)
            actual = list(dict.fromkeys(k for k in keys if k != "apprenticecodex"))
        else:
            prefix = "data/apprenticecodex/" + name + "/"
            actual = sorted(pathlib.Path(k).stem for k in z.namelist() if k.startswith(prefix) and k.endswith(".json"))
        assert actual == list(expected), name
        print(name, len(actual))
paths = m["registries"]["SpellRegistry"].values()
assert len(set(paths)) == 94 and all(pathlib.Path(k).is_file() for k in paths)
PY
```

Nos comandos por ficha, usar `javap -p -s -c -constants -classpath "$JAR"` com a classe indicada. Para um recurso usar `unzip -p "$JAR" caminho/interno.json`. Os offsets são relativos ao método. Os hashes identificam bytes exatos, enquanto o percurso até o consumidor determina o significado de cada parâmetro. As traduções funcionais são interpretações em português. As chaves de registro permanecem em inglês. Um identificador técnico de família ou de sistema não constitui um novo ID registrável.

## Fronteiras

Os valores publicados são padrões ou expressões. Tags, substituições por datapack, ordem de eventos, permissões, configurações efetivas e resultados em multiplayer exigem teste no servidor. O provider e suas dependências continuam responsáveis pelo cast, pelo recurso debitado e pela aplicação. Uma interação com vários callbacks, ecos ou projéteis não concede por si vários créditos de Mastery. Conferir a ação aceita e preservar proprietário, origem e ciclo no servidor. Black Arcana responde pelas políticas de mundo, RPG Skill Tree pela progressão e Enshrouded pela apresentação.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
