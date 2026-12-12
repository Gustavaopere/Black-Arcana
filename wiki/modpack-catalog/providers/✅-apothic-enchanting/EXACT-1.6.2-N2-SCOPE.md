# Apothic Enchanting 1.6.2 — escopo técnico para perks

**83 contratos estáticos** de encantamentos, sistemas e dados do provider. O [índice](INDEX.md) relaciona as fichas e o [selo reproduzível](EXACT-1.6.2-N2-EVIDENCE.json) identifica os recursos e métodos correspondentes. A revisão aproveita o [dossiê de identidade](EVIDENCE-AND-PROVENANCE.md) e o [inventário anterior](../../meta/PHASE2AU-APOTHIC-ENCHANTING-CHECKPOINT.md) da [PR 158](https://github.com/Gustavaopere/Black-Arcana/pull/158). A divisão em contratos mantém as mesmas 20 chaves nativas de encantamento. O provider não registra magias, glifos, rituais ou recurso de conjuração próprios.

## Versão e limites da evidência

| Evidência | Resultado |
| --- | --- |
| [Modlist, item 035](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md#L1063) | `Gustavaopere/neoforge-rpg-skilltree@ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`, blob `5886f09c5e89dc556f402de26edd017e20c705be`. Declara `ApothicEnchanting-1.21.1-1.6.2.jar`. Placebo 9.9.2 e Apothic Attributes 2.10.1 constam da mesma listagem. |
| [Artefato publicado](https://www.curseforge.com/minecraft/mc-mods/apothic-enchanting/files/8797650) | Projeto 1063926, arquivo 8797650, 5.415.666 bytes. SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab` igual ao inventário físico histórico. SHA-256 da publicação `652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6`. |
| [Fonte imutável do autor](https://github.com/Shadows-of-Fire/Apothic-Enchanting/tree/00fbcf00a2f42701645daf8906e54f67ec65a5dc) | `Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`. Java 21. Mod ID `apothic_enchanting`. A comparação dos recursos sob `data/` com `src/main/resources` e `src/generated/resources` encontrou 183 iguais byte a byte e `tags/block/deepslate.json` equivalente após leitura do JSON. |
| Selo | 153 classes do pacote, 90 de primeiro nível, 184 arquivos de dados, manifesto de mixins, metadados NeoForge, access transformer e três scripts de transformação. A inspeção dirigida de 99 métodos em 40 classes inclui descritores e hashes dos corpos. As âncoras destacam decisões relevantes para as fichas. |

A versão instalada é a declarada na modlist. A revisão comparou o JAR publicado com o SHA-1 registrado anteriormente. Não houve coleta nova no computador do jogador nem compilação reproduzível integral do código-fonte. As referências a NeoForge 21.1.248 e aos 595 itens do primeiro inventário descrevem aquele levantamento histórico. Os dados de configuração, a composição de datapacks e a aplicação das transformações em jogo podem mudar os resultados. A licença e a origem estão discriminadas na [proveniência](EVIDENCE-AND-PROVENANCE.md).

## Como o universo foi contado

| Família | Fichas | Unidade e cobertura |
| --- | ---: | --- |
| [Encantamentos](enchantments/INDEX.md) | 20 | Uma por chave de `Ench.Enchantments` e JSON próprio, incluindo [Infusion](enchantments/infusion.md), o marcador da terceira oferta. Efeitos compostos, componentes e dano `corrupted` ficam no contrato que os consome. |
| [Infusões](infusions/INDEX.md) | 19 | Uma por ID de receita. São 18 do tipo comum e [Ender Library](infusions/ender-library.md) com preservação de componentes. As três conversões de frasco de mel têm requisitos e quantidades de saída distintos. |
| [Sobrescritas](overrides/INDEX.md) | 2 | Os recursos vanilla de Protection e Sharpness e as mudanças nos conjuntos de exclusão. Mantêm as identidades `minecraft`. |
| [Sistemas](systems/INDEX.md) | 16 | Uma por mecanismo. Variantes que percorrem o mesmo contrato são discriminadas na ficha da família. |
| [Perfis de mesa](table-stats/INDEX.md) | 26 | Um por JSON de `enchanting_stats`. Há 23 perfis de blocos do provider, um de ametista, um de crânios por tag e um de crânio de wither. |
| **Total** | **83** | **67 recursos individuais e 16 sistemas.** |

O [registro central](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java) declara 30 blocos. São as 23 prateleiras com perfil, três [prateleiras especiais](systems/special-shelves.md), duas mesas e duas [bibliotecas](systems/enchantment-library.md). A substituição da mesa vanilla usa o mesmo contrato de seleção. Dos 52 itens, 30 representam esses blocos. Os demais são nove [tomos tipados](systems/typed-tomes-and-anvil.md), três [tomos de extração](systems/extraction-and-scrapping.md), três variantes de [Ender Lead](systems/ender-lead.md), Prismatic Web na bigorna, [Warden Tendril](systems/warden-tendril-loot.md), [Inert Trident](infusions/trident.md), [Infused Breath](infusions/infused-breath.md) e três discos obtidos por infusão.

Os 38 crafts com forma e dois sem forma descrevem aquisição. Suas saídas e materiais relevantes ficam com os sistemas consumidores. As 33 tabelas de loot são 30 de blocos e três de [Boon of the Earth](enchantments/boon-of-the-earth.md). O modificador global do Warden e a referência de carga no namespace NeoForge aparecem na ficha da tendril. Os 23 avanços se repartem entre 13 condições do [critério da mesa](systems/enchanting-advancement.md) e dez verificações vanilla de inventário, sem recompensas declaradas. Tags, sons, músicas, partículas, texturas, traduções, abas e geração de dados são dependências ou apresentação. A chave `SPEARFISHING_DROPS` em `Ench` não tem uso adicional observado na fonte 1.6.2 nem JSON de encantamento correspondente.

## Mapa dos consumidores e transformações

O manifesto enumera 17 mixins comuns e três de cliente. Os nomes na tabela omitem o sufixo `Mixin`. As classes são referências da implementação do provider. A existência de uma injeção não comprova uma API de mutação para terceiros.

| Entrada | Contrato consumidor |
| --- | --- |
| `Blocks`, `EnchantingTableBlockEntity`, `Item` | [Oferta, seleção, custo e combustível](systems/enchanting-table.md). A API `EnchantableItem` recebe a seleção calculada. O caminho de encantabilidade usa `fcmpl` e `iflt` no JAR. |
| `Block`, `CandleBlock` | [Agregador, geometria e atributo Max Eterna](systems/table-statistics.md), [velas](systems/candle-arcana.md) e prateleiras. A mesa [Raven](systems/raven-enchanting-table.md) usa o próprio estado e os quatro payloads documentados. [Infusão](systems/infusion-recipes.md) mantém confirmação e liquidação no menu. |
| `AnvilMenu`, `client.AnvilScreen` | Tomos, extração e remoção de maldições. O preço apresentado e a operação do servidor seguem caminhos diferentes. |
| `IShearable`, `ShearsItem`, `Sheep` | [Fortuna](systems/shearing-fortune.md) e sequência de Worker Exploitation, Chromatic e Growth Serum. |
| `CrossbowItem`, `SpellCrossbow` | [Crescendo of Bolts](enchantments/crescendo-of-bolts.md) e caminho opcional do Ars Nouveau. |
| `TemptGoal`, `ThrownTrident`, `TridentItem` | [Tempting](enchantments/tempting.md) e [suporte e perfuração de tridente](systems/trident-piercing.md). |
| `Enchantment`, `ItemStack`, `GoldToolsHaveFortuneModule` | Cor e estrela de nível, apresentação do valor gravado e efetivo, supressão de tooltip concorrente do Quark quando presente. Os [limites configuráveis](systems/enchantment-level-limits.md) têm consumidores próprios. |
| `client.EnchantmentScreen`, `client.EnchantTableRenderer` | Interface de encantamento e renderização do livro. Jade exibe estatísticas e filtro. JEI também encaminha mínimos de receita pela mesa Raven. O arquivo `compat/CuriosCompat.java` está comentado e não existe classe correspondente no JAR. |
| `ench_info_redirector.js`, `ench_info_loot_redirector.js`, `fishing_hook.js` | Limites normal e de loot, e [intervalo de pesca](systems/fishing-lure-delay.md). |

Os demais eventos passam por [ApothEnchEvents](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java). As fichas distinguem quebra e drops, cura e reparo, defesa e dano, morte e experiência, interação com blocos e captura. A disponibilidade efetiva de cada consumidor depende do evento, das tags e dos dados carregados pelo servidor.

## Reprodução e uso

Execute na raiz do Black Arcana com Python 3 e JDK 21. O verificador lê o JAR como arquivo e usa `javap`, sem carregar o mod no jogo.

```sh
mkdir -p build/catalog
jar=build/catalog/ApothicEnchanting-1.21.1-1.6.2.jar
curl -fsSL --retry 3 https://cursemaven.com/curse/maven/apothic-enchanting-1063926/8797650/apothic-enchanting-1063926-8797650.jar -o "$jar"
python3 docs/qa/apothic_enchanting_162_catalog.py --jar "$jar" --verify
python3 scripts/catalog/check_perk_ready_indexes.py
python3 scripts/catalog/generate_perk_ready_indexes.py --check
```

O [verificador](../../../../docs/qa/apothic_enchanting_162_catalog.py) exige tamanho, SHA-1 e SHA-256 exatos antes da análise. Compara o inventário e o bytecode selecionado com o selo, os caminhos individuais com os IDs de dados e os contratos com o [manifesto de certificações](../../meta/PERK-READY-CERTIFICATIONS.json). A validação de índices cobre o painel e as cinco subpastas.

**Limite do Nível 2** — `STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`. Apothic Enchanting mantém a autoridade sobre ofertas, efeitos, dados e custos. Black Arcana preserva conjuração e recursos mágicos. RPG Skill Tree precisa distinguir progresso por ação concluída de uma mera consulta, e Enshrouded precisa distinguir estado observado de confirmação pelo servidor. Nenhum crédito automático de Mastery, alteração de atributo ou efeito executável é concedido por este catálogo.
