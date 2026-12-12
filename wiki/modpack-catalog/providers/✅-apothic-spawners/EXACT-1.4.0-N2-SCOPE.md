# Apothic Spawners 1.4.0 · universo e reprodução do Nível 2

**59/59 contratos técnicos estáticos** no [índice do provider](INDEX.md). A [PR #156](https://github.com/Gustavaopere/Black-Arcana/pull/156) já identificava as famílias em conjunto. A revisão de 12/12/2026 parte de zero fichas individuais detectadas na [base](https://github.com/Gustavaopere/Black-Arcana/commit/04e2f95f205af5ba030ed9d9c09c380363f74705) e fixa o denominador em 59. Os 59 caminhos do índice são as inclusões. Nenhuma remoção ou magia nova.

## Alvo e proveniência

| Referência | Evidência |
|---|---|
| [Modlist de 09/12, entrada 036](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md#L1064) | `Gustavaopere/neoforge-rpg-skilltree@ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`, blob `5886f09c5e89dc556f402de26edd017e20c705be`. Minecraft 1.21.1, NeoForge 21.1.250 (#001), Java 21, Apotheosis 8.8.0 (#030) e Placebo 9.9.2 (#444). |
| [Dossiê do provider](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/Automation%20%2B%20Utility%20%26%20QoL/%E2%9C%85-apothic-spawners%20v1.4.0.md) | Blob `339e09f094125c645f21e9599c14b314c28cee4c`. SHA-1 histórico igual ao arquivo publicado. O [registro de 04/12](../✅-apotheosis/EVIDENCE-8.9.0-PHYSICAL-DRIFT.md) também coincide para Spawners nos dois hashes. Lá as dependências são diferentes. O alvo aqui segue a modlist posterior. |
| [Publicação CurseForge 986583/8469405](https://www.curseforge.com/minecraft/mc-mods/apothic-spawners/files/8469405) | `ApothicSpawners-1.21.1-1.4.0.jar`, 129784 bytes, SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`, SHA-256 `f0cbc52ad606997789c36fac94ae651ab7e2e21c841e26a952c64041cad9cdbe`. |
| [Código do autor](https://github.com/Shadows-of-Fire/Apothic-Spawners/tree/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3) | `Shadows-of-Fire/Apothic-Spawners@d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3`. 24 unidades Java na árvore principal. Os 51 recursos de dados coincidem com o JAR, 49 byte a byte e duas tags após normalizar CRLF. |
| [Selo compartilhado](EXACT-1.4.0-N2-EVIDENCE.json) | 33 classes publicadas, 244 corpos de métodos com descritores, hashes e contagens, 62 entradas de recursos, metadados e traduções. Âncoras seletivas de fluxo. Os 18 métodos selecionados de Placebo, os recursos do Apotheosis e os fontes do host têm espaços de evidência separados. |

O alvo é a versão declarada e o binário do autor, obtido por distribuição CurseMaven. Os registros anteriores de NeoForge 21.1.248 ficam como [histórico](EVIDENCE-AND-PROVENANCE.md). Nenhum acesso à instalação do jogador, execução de classes do mod ou alegação de recompilação idêntica do mod foi necessário. Descrições em português são interpretações técnicas, exceto onde a ficha identifica nomes de localização. A árvore contém hashes, identificadores e descrição autoral, sem redistribuição de assets ou bytecode.

## Critério do universo

| Família | Quantidade | Fronteira comprovada |
|---|---:|---|
| [Encantamentos](enchantments/INDEX.md) | 1 | Único arquivo de `data/apothic_spawners/enchantment`. Capturing vincula o componente de efeito homônimo, a tag de acesso e a rolagem em `ASEvents`. |
| [Modificadores](modifiers/INDEX.md) | 32 | Todos os recursos do tipo `apothic_spawners:spawner_modifier`. Cada direção tem ID e operação próprios. Há 16 pares com uma alteração por JSON, sem outra família de receita nativa. |
| [Estatísticas](stats/INDEX.md) | 16 | As 16 chaves registradas por [SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java), seis campos vanilla, oito booleanos, uma fração e um nível. São estado e regras de consumo independentes da forma de obtenção. |
| [Sistemas](systems/INDEX.md) | 10 | Dez contratos abaixo, consolidados por ação, persistência e responsabilidade. |

- [Configuração](systems/configuration.md) cobre cinco valores, refresh e uma mensagem de sincronização. [Aplicação](systems/modifier-application.md) cobre registro, seleção de receitas, custo e update. [Inspeção](systems/inspection.md) cobre o que o jogador consegue observar no item e via integrações condicionais com Jade e JEI.
- [Seleção de entidade](systems/entity-selection.md) inclui ovo, filtro e mudança de tipo. [Geração](systems/spawn-cycle.md) reconcilia as substituições de bloco, item e fábrica com a execução e os retornos do host. [Despawn](systems/despawn.md) delimita a proteção por idade e origem.
- [Coleta](systems/silk-touch.md), [persistência](systems/persistence.md) e [instabilidade](systems/instability.md) têm entradas e consequências próprias. A tabela de saque, o estado capturado e o contador integram a mesma reação de instabilidade.
- [Progressão](systems/progression.md) inclui os 15 recursos de advancement, o gatilho e o predicado de item. São critérios observadores, sem 15 ações utilizáveis independentes.

As duas tags de dados pertencem a Capturing e à seleção. Os dois mixins comuns, o access transformer, a fábrica, os métodos auxiliares de luz, as lambdas, o suporte a tooltip e os callbacks não geram casts adicionais. O descritor de coremods está vazio. O manifesto de mixins declara `BlocksMixin` e `ItemsMixin`, sem mixins de cliente. As traduções, duas texturas e a entrada na aba de criativo não acrescentam outra mecânica. Não há feitiço, ritual, glifo, mana, cooldown de cast, escola ou projétil próprio registrado. O mod modifica `minecraft:spawner`.

As 32 máscaras de receita e as 26 alternativas do **Apotheosis** estão cruzadas com as fichas afetadas. A tabela de saque e os presets externos estão nas ações que os consomem. Esses dados não aumentam o denominador de Apothic Spawners. Os 58 recursos de modificadores externos de 8.8.0 também coincidiram com os do [registro 8.9.0](https://cdn.modrinth.com/data/rqFWfVlz/versions/veL1ccTb/Apotheosis-1.21.1-8.9.0.jar) de SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. A comparação é restrita a esses recursos. Ordem real de packs, alterações por scripts, configurações privadas, cancelamentos e persistência em jogo são **NÃO VERIFICADO**.

## Reprodução estática

Na raiz deste repositório, usar JDK 21 com `javap` no PATH, Python 3, curl, tar e unzip. Os downloads ficam fora da wiki. O roteiro aproveita o leitor de classes existente do repositório. Nenhuma dependência de Alshanex ou Alex's Caves é carregada pelo leitor.

```bash
D=$(mktemp -d)
JAR="$D/ApothicSpawners-1.21.1-1.4.0.jar"
PLACEBO="$D/Placebo-1.21.1-9.9.2.jar"
APOTHEOSIS_880="$D/Apotheosis-1.21.1-8.8.0.jar"
SCOPE="wiki/modpack-catalog/providers/✅-apothic-spawners"
curl -fsSL --retry 3 https://cursemaven.com/curse/maven/apothic-spawners-986583/8469405/apothic-spawners-986583-8469405.jar -o "$JAR"
curl -fsSL --retry 3 https://cdn.modrinth.com/data/tCkE8p2N/versions/1Ypo4tf4/Placebo-1.21.1-9.9.2.jar -o "$PLACEBO"
curl -fsSL --retry 3 https://cdn.modrinth.com/data/rqFWfVlz/versions/nEWTeHFF/Apotheosis-1.21.1-8.8.0.jar -o "$APOTHEOSIS_880"
curl -fsSL --retry 3 https://codeload.github.com/Shadows-of-Fire/Apothic-Spawners/tar.gz/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3 -o "$D/src.tgz"
tar -xzf "$D/src.tgz" --strip-components=1 -C "$D"
javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'
PYTHONPATH=docs/qa python3 - "$SCOPE" "$JAR" "$PLACEBO" "$APOTHEOSIS_880" "$D" <<'PY'
import json, sys, zipfile
from pathlib import Path
from alshanex_403_end_mayhem import audit_jar
from alexscaves_1010_armor_material_audit import digest
scope, jar, placebo, apoth, work = map(Path, sys.argv[1:])
proof = json.loads((scope/'EXACT-1.4.0-N2-EVIDENCE.json').read_text())
for artifact, field in [(jar, 'binary_methods'), (placebo, 'external_placebo_9_9_2')]:
    ref = proof[field]
    pin = tuple(ref['publisher_artifact'][k] for k in ('bytes','sha1','sha256'))
    methods = {owner: {m['name']: [(a['offset'], a['fact']) for a in m.get('anchors', [])]
                       for m in desc['methods']} for owner, desc in ref['classes'].items()}
    assert audit_jar(artifact, pin, 'javap', '', methods, ref['resource_sha256']) == ref
base = work/'src/main/java'
assert {f.relative_to(base).as_posix():digest(f.read_bytes()) for f in base.rglob('*.java')} == proof['release_java_sha256']
with zipfile.ZipFile(jar) as z:
    files = {k for k in z.namelist() if not k.endswith('/')}
    assert {k[:-6] for k in files if k.endswith('.class')} == set(proof['binary_methods']['classes'])
    data = {k for k in files if k.startswith('data/')}
    assert len(data) == 51
    for k in data:
        assert z.read(k).replace(b'\r\n', b'\n') == (work/'src/main/resources'/k).read_bytes().replace(b'\r\n', b'\n')
    recipes = {k:json.loads(z.read(k)) for k in data if '/recipe/' in k}
    stats = {f'apothic_spawners:{f.stem.replace("-","_")}' for f in (scope/'stats').glob('*.md') if f.name != 'INDEX.md'}
    assert len(recipes) == 32 and len(stats) == 16
    for inverse in (True, False):
        group = {k:j for k,j in recipes.items() if ('/_inverse/' in k) == inverse}
        assert len(group) == 16 and {j['stat_changes'][0]['type'] for j in group.values()} == stats
        for k,j in group.items():
            assert len(j['stat_changes']) == 1 and j['type'] == 'apothic_spawners:spawner_modifier'
            assert j.get('offhand') == ({'item':'minecraft:quartz'} if inverse else None)
            card = Path(k).stem.replace('_','-') + ('-inverse' if inverse else '') + '.md'
            text = (scope/'modifiers'/card).read_text()
            assert 'apothic_spawners:'+k.split('/recipe/')[1][:-5] in text and digest(z.read(k)) in text
ext = proof['external_apotheosis_8_8_0']
assert digest(apoth.read_bytes()) == ext['artifact_sha256']
with zipfile.ZipFile(apoth) as z:
    assert {k:digest(z.read(k)) for k in z.namelist() if '/recipe/spawner_modifiers/' in k and k.endswith('.json')} == ext['modifier_resources_sha256']
print('OK — binários, fontes, recursos e pares de receitas')
PY
```

### Consumidores do host

Foram examinados os caminhos do host usados pelas fichas. Para repetir em ambiente com acesso aos repositórios de dependências, no mesmo shell, gerar os fontes mapeados de NeoForm `1.21.1-20240808.144430` com NeoForm Runtime 2.0.24 e JDK 21.0.8. Os hashes por arquivo evitam depender da ordem e data das entradas ZIP. Usar o JAR mapeado para os comandos de host das fichas, separado do JAR do mod.

```bash
M=https://maven.neoforged.net/releases/net/neoforged
curl -fsSL "$M/neoform-runtime/2.0.24/neoform-runtime-2.0.24-all.jar" -o "$D/nfrt.jar"
curl -fsSL "$M/neoforge/21.1.250/neoforge-21.1.250-userdev.jar" -o "$D/userdev.jar"
curl -fsSL "$M/neoforge/21.1.250/neoforge-21.1.250-sources.jar" -o "$D/neo-sources.jar"
(cd "$D" && sha256sum -c <<'HASH'
c8359d8c569fa81f33563ce029acb41d4e87ba3c07ec94633236d93a2e8e20a9  nfrt.jar
deb6dd1e002aa85406e92501f49d5429cc8eaefe32fc353433e67030c32d8372  userdev.jar
a2811d794544ec67dc3fa43b900158f058ea534881ba1c160373554384311a0d  neo-sources.jar
HASH
)
java -jar "$D/nfrt.jar" run --dist joined --neoforge "$D/userdev.jar" --write-result gameSourcesWithNeoForge:"$D/host-sources.jar" --write-result gameJarWithNeoForge:"$D/host.jar"
python3 - "$SCOPE" "$D" <<'PY'
import hashlib,json,sys,zipfile
from pathlib import Path
p,d=map(Path,sys.argv[1:])
s=json.loads((p/'EXACT-1.4.0-N2-EVIDENCE.json').read_text())
for file,field in [('host-sources.jar','host_21_1_250_neoform_transformed_sources_sha256'), ('neo-sources.jar','neoforge_21_1_250_source_sha256')]:
    with zipfile.ZipFile(d/file) as z:
        for k,h in s[field].items():
            assert hashlib.sha256(z.read(k)).hexdigest()==h, k
print('OK — fontes do host')
PY
```

Nesta revisão foram usados cache e manifesto de dependências do NFRT. Para uma checagem pontual, usar `unzip -p "$D/host-sources.jar" net/minecraft/world/level/BaseSpawner.java`. Os métodos de consumidores externos têm nomes completos e comandos nas fichas. O [ledger](../../meta/PERK-READY-CERTIFICATIONS.json) referencia os sete eixos de evidência por ficha. Revalidar com `python3 scripts/catalog/generate_perk_ready_indexes.py --check`, `python3 scripts/catalog/check_perk_ready_indexes.py` e `python3 -m unittest discover -s scripts/catalog -p '*test.py'`.

**Limite.** `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`. Permanecem separados o controle nativo do gerador, a política de mundo do Black Arcana, a progressão do RPG Skill Tree e a apresentação do Enshrouded. A aprovação documental não promove Stage ou integração de gameplay.
