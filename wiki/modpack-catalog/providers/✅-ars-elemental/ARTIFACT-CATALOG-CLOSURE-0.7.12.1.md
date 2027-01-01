# Ars Elemental 0.7.12.1 — evidência e fechamento do universo catalogado

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0` · 2.508.450 bytes · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Fechamento do universo catalogável (escopo estático comprovado):** 146 fichas individuais certificadas, cobrindo todos os objetos de interoperabilidade independente identificados no artefato 0.7.12.1: 40 glifos, 8 rituais, 14 efeitos de status/mob, 3 encantamentos, 6 tipos de dano, 4 familiares, 4 charms, 9 focos, 7 braceletes, 48 peças de armadura e 3 perks/threads. As fichas de dano representam superfícies de dano/reações atribuídas aos efeitos/contratos; não duplicam contagem de magia. Nenhum outro glifo/ritual/familiar/perk/efeito/encantamento registrado independente foi encontrado fora desse conjunto no registro do addon.

```text
CATALOG_PUBLISHER_ARTIFACT_SCOPE_ONLY
version=0.7.12.1
artifact_sha1=adfe386f02b4e09fa495e60f5f96374d9fdef2e0
artifact_sha256=ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2
artifact_size_bytes=2508450
installed_artifact_identity=NOT_VERIFIED
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED
```

| Grupo | Contratos |
| --- | ---: |
| [armor](armor/INDEX.md) | 48 |
| [bangles](bangles/INDEX.md) | 7 |
| [charms](charms/INDEX.md) | 4 |
| [damage](damage/INDEX.md) | 6 |
| [effects](effects/INDEX.md) | 14 |
| [enchantments](enchantments/INDEX.md) | 3 |
| [familiars](familiars/INDEX.md) | 4 |
| [foci](foci/INDEX.md) | 9 |
| [glyphs](glyphs/INDEX.md) | 40 |
| [perks](perks/INDEX.md) | 3 |
| [rituals](rituals/INDEX.md) | 8 |

## Identidade

A [modlist do RPG](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md#L1072), blob `5886f09c5e89dc556f402de26edd017e20c705be`, indica a versão #044 como instalada. O [dossiê](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Adventure%20and%20RPG%20%2B%20Armor%2C%20Tools%2C%20and%20Weapons%20%2B%20Magic/%E2%9C%85-ars-elemental%20v0.7.12.1.md) tem blob `6edaf5b230beda1cb1815c50727e0576741b4307`. O [arquivo oficial CF 10042550](https://www.curseforge.com/minecraft/mc-mods/ars-elemental/files/10042550) tem **2.508.450 bytes**, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`. O SHA-256 acima identifica a publicação analisada. O arquivo local do usuário não foi relido como parte desta reconciliação documental; a identidade física local foi confirmada por hash.

O [manifesto de integridade](EXACT-0.7.12.1-N2-EVIDENCE.json) registra URLs, hashes dos JARs, classes e dados. O host #047 é Ars Nouveau 5.14.0 e #211 Curios 9.6.1. O addon fornece Sauce 0.0.77.116 por JarJar, faixa `[0.0.77,)`. A resolução real do loader e os eventos de outros mods dependem do servidor. Os dados se referem ao artefato antes de transformações, configurações implantadas e substituição de datapacks.

## Revisão de fechamento (status/encantamentos/entidades/sistemas/ferramentas)

- **Status/efeitos:** 14 efeitos registrados em `ModPotions` (`hellfire`, `frozen`, `watery_grave`, `mana_shield`, `enthralled`, `hymn_of_order`, `life_link`, `enderference`, `static_charged`, `repel`, `venom`, `rust`, `mist`, `slip_feet`) possuem fichas individuais certificadas.
- **Encantamentos:** 3 encantamentos do data/enchantment (`mirror_shield`, `soulbound`, `curse_mana`) possuem fichas individuais certificadas.
- **Entidades:** 34 `EntityType` registrados em `ModEntities` (4 base + 4 familiares + 1 flashing weald walker + 4 magos + 9 summons + 12 projéteis/marcadores/spikes/efeitos de feitiço). Os familiares têm fichas próprias; summons/projéteis/marcadores/spikes são superfícies de execução de glifos/efeitos já catalogados e não constituem objetos mágicos independentes adicionais. Nenhum `EntityType` sem cobertura contratual de origem foi identificado.
- **Sistemas/ferramentas/blocos/itens:** registros de infraestrutura (turrets, relays, upstreams, prism, mirror, urn, brazier/altar/mermaid rock, caster tools, bags, mark, essências/shards, ovos, arcos de madeira/plantas) foram inventariados por `ModItems`/`ModTiles`/`ModRegistry` e permanecem documentados como superfícies de suporte/sistema nos docs existentes (`SYSTEMS.md`, `REGISTRIES.md`, `HOST-CONSUMERS.md`, `ACQUISITION.md`, `MIXIN-BOUNDARIES.md`); não foram promovidos a fichas de magia/perk independentes para não inflar o denominador.
- **Universo de mecânicas de interoperabilidade independente:** fechado em 146 objetos certificados para este artefato/versão.

## Reconciliação

A [PR #1374](https://github.com/Gustavaopere/Black-Arcana/pull/1374) referenciava a publicação CF 9716535 da versão 0.7.11.3 em parte do histórico e mantinha Wisp e Squirrel como familiares. O cruzamento com `ArsNouveauRegistry` 0.7.12.1 estabelece as correções seguintes.

- [40 glifos](EXACT-STATIC-CONTRACTS-0.7.12.1.md) incluem 12 filtros, três métodos e 25 efeitos incluindo propagadores. O comparativo de classe preserva os resultados de 37 glifos e corrige os predicados de Homing, Propagate Homing e Carian. O registro de Carian não garante uma receita.
- [Oito rituais](EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) têm classes idênticas ao artefato 0.7.11.3 e foram vinculados aos custos e aos dados da versão presente.
- [Quatro familiares](FAMILIARS.md), [quatro charms](charms/INDEX.md) e [três Threads](PERKS.md) têm efeitos próprios. Os animais de trabalho do mundo, os familiares ligados ao dono e as ações do item não são intercambiáveis.
- [Focos](foci/INDEX.md), [braceletes](bangles/INDEX.md) e [48 peças](armor/INDEX.md) documentam os modificadores específicos, os [consumidores do host](HOST-CONSUMERS.md) e os [testes de foco](FOCUS-VARIANTS.md). O caminho `sauce:armor_upgrade` verifica tier do centro 2 no padrão, aplica o patch de componentes e reinicia o dano em `ElementalArmorRecipe.matches/assemble`.

## Reprodução

Salvar os arquivos das URLs `elemental`, `nouveau` e `curios` como `elemental.jar`, `nouveau.jar`, `curios.jar` na pasta do manifesto. A chave `sauce.url` é o caminho interno da dependência. A verificação a seguir usa Python 3 e não carrega o jogo.

```python
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256, sha1
import json
m = json.loads(Path('EXACT-0.7.12.1-N2-EVIDENCE.json').read_bytes())
Path('sauce.jar').write_bytes(ZipFile('elemental.jar').read(m['sauce']['url']))
for k, v in m.items():
    p = Path(k + '.jar')
    b = p.read_bytes()
    assert len(b) == v['size_bytes']
    assert sha1(b).hexdigest() == v['sha1']
    assert sha256(b).hexdigest() == v['sha256']
    with ZipFile(p) as z:
        for n, h in v['entries_sha256'].items():
            assert sha256(z.read(n)).hexdigest() == h
```

```sh
javap -p -s -c -v -classpath elemental.jar alexthw.ars_elemental.ArsNouveauRegistry
javap -p -s -c -v -classpath elemental.jar alexthw.ars_elemental.registry.ModItems
javap -p -s -c -v -classpath sauce.jar com.alexthw.sauce.api.item.IElementalArmor
```

Para os outros métodos, usar o JAR e a chave da classe no manifesto, retirando `.class` e substituindo `/` por ponto. O número após `@` indica o deslocamento decimal dentro do método. Comparar as classes compartilhadas com o [arquivo 9716535](https://www.curseforge.com/minecraft/mc-mods/ars-elemental/files/9716535) com SHA-256 `f2cae385ccf7f84b321537dad00c41d8c4a461b66ec240fa9c1b72c18f1adc7d`.

## Limites

Black Arcana conserva a autoridade sobre suas magias e segurança de mundo, o RPG Skill Tree só observa progressão validada e o Enshrouded não deve inferir sucesso a partir de um pacote visual ou de um pedido de dano. Ars Nouveau e Ars Elemental continuam responsáveis pelo cast, custo, persistência e efeitos nativos. Não há nova implementação, mutação autorizada, homologação física ou avanço de Stage.
