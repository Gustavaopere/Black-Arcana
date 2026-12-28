# Ars Additions 21.3.0 com Ars Nouveau 5.14.0

A [modlist do RPG](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md#L1068-L1075) fixa o addon em #040 e declara a nova versão do host em #047. O dossiê de Ars Additions é o blob `b6c2ae2578ce3e9ff489fe41b743bb252698701c` da mesma revisão. O addon publicado coincide com os dois hashes conhecidos. Para o host, a comparação usa a publicação da versão declarada. Não presume uma nova leitura da pasta do jogador.

| Publicação | SHA-1 | SHA-256 |
| --- | --- | --- |
| `ars_additions-1.21.1-21.3.0.jar` · CF 7646325 | `ce2440b606acb20b79a42bf7c6c24d163c93241f` | `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b` |
| `ars_nouveau-1.21.1-5.14.0.jar` · CF 9924713 | `34172009aa3bdef9449e863c4223fdbe947a891d` | `24cb2ec429f830428fb7d133c6240605431d3ea6dfa0a0e5dc513a0f52b22092` |

O [manifesto de reprodução](EXACT-21.3.0-HOST-5.14.0.json) identifica classes, dados empacotados, os 25 blobs NBT e a comparação com o [host anterior](HOST-GLYPH-IDS-EXACT-5.13.1.md). Os offsets abaixo são decimais, locais a cada método, antes de transformações.

## Registro das cinco raízes

`ArsNouveauRegistry.registerGlyphs` lê os singletons @0/6/12. Os três construtores leem `AddonGlyphNames` @1. No addon, `AddonGlyphNames.<clinit>` chama `GlyphLib.prependGlyph(String)` @2/10/18. No host, o `invokedynamic` @1 usa a concatenação de `glyph_` com o argumento e retorna @6. Os rituais usam caminhos literais próprios. Os cinco IDs permanecem estáveis.

| Objeto | Produtor | ID |
| --- | --- | --- |
| [Retaliate](glyphs/retaliate.md) | `MethodRetaliate`, literal @0 | `ars_additions:glyph_retaliate` |
| [Recall](glyphs/recall.md) | `MethodRecall`, literal @8 | `ars_additions:glyph_recall` |
| [Mark](glyphs/mark.md) | `EffectMark`, literal @16 | `ars_additions:glyph_mark` |
| [Arcane Permanence](rituals/arcane-permanence.md) | `RitualChunkLoading.<clinit>` @0 | `ars_additions:ritual_chunk_loading` |
| [Locate Structure](rituals/locate-structure.md) | `RitualLocateStructure.<clinit>` @0 | `ars_additions:ritual_locate_structure` |

## Mudanças do host com efeito sobre as fichas

A busca por nomes internos de Ars Nouveau no addon, excluído o caminho `/datagen/`, encontrou 154 classes comparáveis, incluindo `GlyphLib`. Os hashes de 134 são iguais entre 5.13.1 e 5.14.0. Diferença no arquivo de uma classe não prova mudança de todos os seus métodos. A comparação priorizou os consumidores dos contratos, incluindo os seguintes pontos.

- **Destino de Recall.** `LocationMarkData.cast` @4–20 rejeita outra dimensão. @23 usa a direção do ser vivo. Com `TileCaster`, @51 consulta `getFacingDirection()`. Em 5.14.0, @1–39 usa `Direction.getNearest(shootingAngle)` se houver vetor. Só na ausência do vetor consulta `FACING`, com norte como padrão. O host anterior consultava o bloco diretamente. O centro de `GlobalPos.pos`, a face e o sinal `inside=false` compõem `BlockHitResult` @56–80. O resolver recebe o hit @94 antes do pedido de desgaste @101. A face pode mudar o efeito subsequente mesmo com coordenadas fixas.
- **Inserção.** Em `InventoryManager.insertStack(ItemStack)` @2–9 a chamada passou a `insertStackWithReference(stack,false)`. O booleano chega a `FilterableItemHandler.insertItemStacked` @93–94. `getRemainder` devolve a sobra. Em `HandyHaversack.transportItem` @67–85 o callback recebe a sobra da cópia. Em `CraftingManagerMixin.onCompleteCraft` @194–211 o item remanescente pode voltar à entidade. Não gerar crédito pela quantidade inicial sem conferir a sobra.
- **Cor persistida.** `WarpNexusTile.loadAdditional/saveAdditional` usa `color` e chama o host @13. `ParticleColor.serialize` @1–38 codifica tipos fora de constante e legado pelo codec. Para os demais, @39 em diante inclui RGB. `ParticleColorRegistry.from(CompoundTag)` @27–68 usa o provider encontrado, tenta o codec quando ausente e recorre ao provider padrão na ausência de resultado. Não reutilizar essa informação visual como autorização de teleporte.

## Seis contratos da tag oficial

Os seis registros originalmente certificados por fonte e hash de release mantêm esse grau conservador. A inspeção específica abaixo complementa as condições de ativação e os consumidores. O [dossiê](RELEASE-PROVENANCE-21.3.0.md) delimita as 42 fichas. Os 115 arquivos de receita e os 25 templates empacotados não representam casts adicionais.

- [Lanternas](systems/magelight-lantern.md) seguem `EffectLight.onResolveBlock`, proteção @23 e teste `ILightable` @42. Em `SconceTile.onLight` @85–151, `lit` precede o teste de hit em bloco. O estado recebe `min(15,max(0,15−Dampen))` e `setBlock` com flag 3 tem retorno descartado. `MagelightLanternTile.tick` @4–42 exige cliente, `lit` e propriedade `HANGING` para a emissão visual.
- [Dispenser](systems/experience-gem-dispenser.md) usa `ArsAdditions.lambda$post$1` @0–23. `ItemsRegistry.<clinit>` @940–965 define os nomes das gemas. As fábricas `lambda$static$31/32` criam `ItemsRegistry$8/$9`. `getValue()I` devolve 3 e 12 respectivamente. `DispenserExperienceGemBehavior.execute` separa uma unidade @22. `spawnItem` lê o valor @78, cria o orb e pede inserção @177 sem consumir o retorno booleano.
- [Source Spawner](systems/source-spawner.md) entra em `serverTick` via `SourceSpawnerTile.tick` @20. `calculateSource` @22–44 prefere custo explícito de receita. @45–112 usa 200, +10.000 para a tag de bosses, +1.000 para categoria persistente e, em Mob, `int(50 × vidaMáxima)`. O filtro de entrada ainda pode excluir bosses. `tryAddFreshEntityWithPassengers` @483 precede `takeSource` @511. Na falha, @521–535 descarta a entidade principal e retira a entrada do sorteio. Não assumir reversão de efeitos externos ou passageiros.
- `SourceUtil.canTakeSource` percorre posições com `withinManhattan` @12 e verifica chunks carregados e saldo positivo @47–81. Também consulta `SourceManager` @114. `AddonSourceUtil.takeSource` limita a parcela a 10.000 @30–36, controla a busca de Ender Jar @101–116 e limpa o mapa de reservas diante de Creative Jar @85–96. O fluxo continua, inclusive pelo teste de saldo. Se o tamanho do mapa não mudou, @181–192 pode devolver falso. @196–300 revalida cada saldo antes de `removeSource`, cujo retorno é descartado. Não há transação atômica comprovada.
- [Biblioteca](systems/arcane-library.md), [torre](systems/nexus-tower.md) e [portais](systems/ruined-warp-portals.md) têm modificadores `ars_nouveau:dungeon_loot` filtrados pelo ID exato da tabela. `DungeonLootEnhancerModifier.doApply` @2–5 acrescenta os resultados de `DungeonLootTables.getRandomRoll`. Há testes `nextDouble() ≤ chance` @21–29, @64–72 e @107–115. O laço adicional de tomos depende de `SPAWN_TOMES` @137 e reaproveita a chance e a contagem raras. A aceitação de uma tentativa não garante item útil.

## Reprodução da análise estática

Salvar os arquivos indicados em `url` como `ars_additions.jar` e `ars_nouveau.jar` junto ao manifesto. Rodar em Python 3 e JDK 21. Para a comparação histórica de classes, usar também o artefato 5.13.1 identificado na evidência anterior.

```python
import gzip, hashlib, json, zipfile
from pathlib import Path
m = json.loads(Path("EXACT-21.3.0-HOST-5.14.0.json").read_text())
for name in ("ars_additions", "ars_nouveau"):
    b = Path(name + ".jar").read_bytes()
    r = m[name]
    assert len(b) == r["size_bytes"]
    assert hashlib.sha1(b).hexdigest() == r["sha1"]
    assert hashlib.sha256(b).hexdigest() == r["sha256"]
    z = zipfile.ZipFile(name + ".jar")
    assert z.testzip() is None
    for k, h in r["entries_sha256"].items():
        assert hashlib.sha256(z.read(k)).hexdigest() == h
    if name == "ars_additions":
        assert len(m["template_git_blobs"]) == 25
        for k, h in m["template_git_blobs"].items():
            buf = z.read(k)
            gzip.decompress(buf)
            assert hashlib.sha1(f"blob {len(buf)}\0".encode() + buf).hexdigest() == h
```

```sh
javap -p -c -s -classpath ars_additions.jar com.github.jarva.arsadditions.setup.registry.names.AddonGlyphNames com.github.jarva.arsadditions.common.item.data.mark.LocationMarkData
javap -p -c -v -classpath ars_nouveau.jar com.hollingsworth.arsnouveau.common.lib.GlyphLib
javap -p -c -s -classpath ars_nouveau.jar com.hollingsworth.arsnouveau.api.spell.wrapped_caster.TileCaster
```

`STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Validar em servidor a face da torre, a sobra de inventário, a persistência de cor, a coleta de XP, a alteração de luz, as inserções parciais e a geração de estruturas após reload. A integração permanece desativada na ausência de evidência de autoria e liquidação.
