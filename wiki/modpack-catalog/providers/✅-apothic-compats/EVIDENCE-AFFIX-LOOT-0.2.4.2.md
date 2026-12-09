# Affix loot entries — contrato de seleção e geração

Apothic Compats 0.2.4.2, source [0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4](https://github.com/ianm1647/apothic-compats/tree/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4), SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Host Apotheosis 8.8.0 [e825cd9dcb9a6fff5e163659812ff32390e343a6](https://github.com/Shadows-of-Fire/Apotheosis/tree/e825cd9dcb9a6fff5e163659812ff32390e343a6); modlist blob 5886f09c5e89dc556f402de26edd017e20c705be. Sem equivalência binária SHA-256 ou QA física inferida.

## Escopo

397 recursos: 351 namespace apothic_compats, 46 namespace apotheosis/twilight. Cada ID dinâmico tem seleção e stack próprias; uma ficha por entrada, não uma por item do terceiro, afixo sorteado ou callback. Não contar item-base novamente como habilidade do addon. Para namespace apotheosis, confrontar ID com dados host antes de presumir adição ou override. Ausência de target na modlist implica estado condicionado, não contrato ativo. A decisão de inventário poderá ser reconciliada se houver duplicação semântica comprovada.

## Consumidores host (revisão fixa, paths sob src/main/java/dev/shadowsoffire/apotheosis/)

- `loot/AffixLootEntry.java` blob d86f9530a42305a2214873fec8647b8cd2ca1e2a: record weights, constraints, stack, rarities; constraints e rarities omitidos tornam-se vazios; stack() retorna cópia. getType() chama LootCategory.forItem.
- `loot/AffixLootRegistry.java` bcfdf70b5d19386636a515387ccd4c93bbd15413: registry affix_loot_entries, codec apotheosis:affix_loot_entry, rejeita categoria NONE em validateItem; getRandomItem(GenContext) passa Constraints.eval(ctx).
- `tiers/Constraints.java` 22d0486896e56713f42a827d6bf2fb55a3b87edf: tier/dimensão/bioma AND entre eixos; estágios não vazios exigem ao menos um match; vazio não restringe. `tiers/TieredWeights.java` 9338fd8efda0d341ab5106a0f2d9e977bf76dd51: weight 0..65536, quality -16..16 default 0, peso único aplica a todos os tiers, mapa omite tier = zero; peso efetivo max(0, weight+Math.round(luck*quality)). `tiers/TieredDynamicRegistry.java` f5f9cbd8f0400c819de8dec3816c44030baa6983: filtro seguido de WeightedRandom, null se sem seleção; overload Set tem fallback aleatório, não generalizar para todos os caminhos. Probabilidade condicional = peso efetivo / soma dos pesos positivos do pool elegível; não é chance absoluta de drop.
- `loot/LootCategory.java` ad198894e7937b776f5cb21f4724fef94f4073f9: override de data map ITEM antes das categorias ordenadas; não inferir categoria pela extensão/nome. `loot/LootRarity.java` 390a466a946215d6b115c6ebd779d8fdc6900264: random delega RarityRegistry, com ou sem pool explícito.
- `loot/LootController.java` 21587136a1725c66677d76e3b3906acaeaa43379: createRandomLootItem(ctx, rarity) retorna EMPTY se registry não selecionar; raridade só sorteada da entrada quando parâmetro null; createLootItem grava AFFIXES vazio e raridade, executa regras da categoria, pode retornar sem afixos se nenhuma regra produziu. createAffixItemFromPools usa filtro resolved::contains no overload explícito (não aplica automaticamente Constraints.eval), pode usar raridade explícita do caller.
- `loot/entry/AffixLootPoolEntry.java` b45f6de3d21c4044146c8025434c97f6c8f70e01: createItemStack valida holders uma vez, delega createAffixItemFromPools, aceita apenas stack não vazia; rarities e entries opcionais.
- `loot/modifiers/AffixLootModifier.java` 2670b86a9b020759270e141d25cc0f414a6d57bc: doApply seleciona primeira pattern compatível; random.nextFloat() <= chance; pool explícito resolve holders e WeightedRandom diretamente, sem filtro de constraints, chama get() no Optional; pool vazio consulta registry contextual. Raridades explícitas do modifier têm precedência. Sem checagem de null antes do acesso lootEntry.rarities/stack nesse trecho; não prometer fallback seguro. Se stack não vazia grava FROM_CHEST e adiciona ao loot. Não afirmar que esses caminhos estão configurados para cada ID; são pontos de consumo host.

Reprodução: git show no commit fixado, conferir blobs e JSONs, validar gates e registros alvo na versão declarada. Autoridade de geração, afixos, raridade e persistência de stack é do host. Sem cast, mana, cooldown ou custo próprio do perfil. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Lote AE2 1

- [loot-entry-apothic-compats-ae2-certus-quartz-axe.md](loot-entry-apothic-compats-ae2-certus-quartz-axe.md): `9745c898d49a5be5e152814996ee6f8a8eb7f86f`.
- [loot-entry-apothic-compats-ae2-certus-quartz-pickaxe.md](loot-entry-apothic-compats-ae2-certus-quartz-pickaxe.md): `9354e3b4508dbd3276908c27fff2b597647c7533`.
- [loot-entry-apothic-compats-ae2-certus-quartz-shovel.md](loot-entry-apothic-compats-ae2-certus-quartz-shovel.md): `ce750b04a7059175790a49d7c84f93d4aafff860`.
- [loot-entry-apothic-compats-ae2-certus-quartz-sword.md](loot-entry-apothic-compats-ae2-certus-quartz-sword.md): `225e54afba6a6ae5086b72b070db889a31fdbe85`.
- [loot-entry-apothic-compats-ae2-fluix-axe.md](loot-entry-apothic-compats-ae2-fluix-axe.md): `62d740a59009fae29107aa05b1141bbb04b4f3e0`.
- [loot-entry-apothic-compats-ae2-fluix-pickaxe.md](loot-entry-apothic-compats-ae2-fluix-pickaxe.md): `fa68b5dea22b47a619469a6f55268df75bc15bd6`.
- [loot-entry-apothic-compats-ae2-fluix-shovel.md](loot-entry-apothic-compats-ae2-fluix-shovel.md): `02f62e13de55692804f886354a5717f6ef97e748`.
- [loot-entry-apothic-compats-ae2-fluix-sword.md](loot-entry-apothic-compats-ae2-fluix-sword.md): `53c332920089b626c45979f552aa17a2070b8fff`.

## Reutilização — Curios 11/11

Os onze IDs de loot Curios já estão documentados nos contratos certificados dos respectivos itens próprios (peso 20, quality 5, cinco tiers, stack 1, gate curios e divergência config). Confrontados ID e blob da árvore source com cada ficha; não criar objetos adicionais nem reabrir certificação sem lacuna material. Revisão do escopo: a regra de uma ficha por entrada não se aplica a este conjunto já absorvido pelas fichas dos itens próprios.

| ID relativo | Blob | Ficha existente |
|---|---|---|
| `curios/adorned_boots` | `0944ac2bba17a540ae7e9dc204d489e70c055e09` | [curio-adorned-boots.md](curio-adorned-boots.md) |
| `curios/back_plate` | `ef7e04e21256442c46c4dd90783700656c721bda` | [curio-back-plate.md](curio-back-plate.md) |
| `curios/body_chain` | `516b7eee0d90c055eddf700e91f2530cb1cf63bc` | [curio-body-chain.md](curio-body-chain.md) |
| `curios/embellished_curio` | `1ebc5b6d09dfb9678f9e337be1f018b016990beb` | [curio-embellished-curio.md](curio-embellished-curio.md) |
| `curios/fancy_charm` | `dae8d8cd5a23272940e7de9e687ed00e55b04831` | [curio-fancy-charm.md](curio-fancy-charm.md) |
| `curios/flashy_bracelet` | `6e0ee525f7960bed2e0dcba21e2cc6277f84e4c6` | [curio-flashy-bracelet.md](curio-flashy-bracelet.md) |
| `curios/florid_belt` | `902df2799a202277ebebd26b1e82262b4835eca0` | [curio-florid-belt.md](curio-florid-belt.md) |
| `curios/head_cover` | `f817efbf23b1c00d1c3a3c6dffe3f2fe27862bd3` | [curio-head-cover.md](curio-head-cover.md) |
| `curios/ornamented_necklace` | `cbc6d71cc6eb991f9e33e492adaca666c3d3dd4b` | [curio-ornamented-necklace.md](curio-ornamented-necklace.md) |
| `curios/ornate_ring` | `7999508fcb472a2d5177a7c5a9708d6e67d6dc6e` | [curio-ornate-ring.md](curio-ornate-ring.md) |
| `curios/showy_gloves` | `bbef74fe6b346096279a60b2dcc0f66caf57aae9` | [curio-showy-gloves.md](curio-showy-gloves.md) |

## Twilight — colisão de IDs com host

Confronto das árvores recursivas não truncadas addon 0b9c900… e host e825cd9…: 46/46 nomes iguais, zero blobs iguais, zero IDs adicionais. Amostras arctic_boots, ender_bow e knightmetal_shield: JSON addon acrescenta constraints.dimensions=[twilightforest:twilight_forest], demais campos iguais aos do host. Não extrapolar igualdade de outros campos para 43 recursos ainda não comparados. Produtor addon `data/twilight/TwilightAffixLootProvider.java` blob bc9abcb4d4bb79db1036bda1d60a429505f80c2a usa Apotheosis.loc(twilight/...) e Constraints.forDimension(TWILIGHT) em addEntry. São potenciais overrides, não IDs novos; prioridade de datapack e presença de Twilight não verificadas em runtime.

## AE2 restante e Aether lote 1

- [loot-entry-apothic-compats-ae2-nether-quartz-axe.md](loot-entry-apothic-compats-ae2-nether-quartz-axe.md): `3f19e584e637828d1b6f4408afd698adbeb5cbc4`.
- [loot-entry-apothic-compats-ae2-nether-quartz-pickaxe.md](loot-entry-apothic-compats-ae2-nether-quartz-pickaxe.md): `8723b01fbb732a36a7aa1967d613ceda72401230`.
- [loot-entry-apothic-compats-ae2-nether-quartz-shovel.md](loot-entry-apothic-compats-ae2-nether-quartz-shovel.md): `c8e931e977ec1fae6f12578283da351c1411631c`.
- [loot-entry-apothic-compats-ae2-nether-quartz-sword.md](loot-entry-apothic-compats-ae2-nether-quartz-sword.md): `2a9152f84212e15b3d1333aa7278c1fbcc64ab63`.
- [loot-entry-apothic-compats-aether-candy-cane-sword.md](loot-entry-apothic-compats-aether-candy-cane-sword.md): `3b88c377e776e06848f871c3cf4cfdafdffbcd80`.
- [loot-entry-apothic-compats-aether-enchanted-dart-shooter.md](loot-entry-apothic-compats-aether-enchanted-dart-shooter.md): `f2cf02e4645705394ab81531a3c8119c859d4abd`.
- [loot-entry-apothic-compats-aether-flaming-sword.md](loot-entry-apothic-compats-aether-flaming-sword.md): `ebf53021b70adfc51fa60d4a2e47a3ea07ddc784`.
- [loot-entry-apothic-compats-aether-golden-dart-shooter.md](loot-entry-apothic-compats-aether-golden-dart-shooter.md): `8def00ffee85d2b5ed5c55af52e392a06c501214`.
- [loot-entry-apothic-compats-aether-gravitite-axe.md](loot-entry-apothic-compats-aether-gravitite-axe.md): `3f8ef5f3c0e4b3f91d4968d3416e895c3671cc11`.
- [loot-entry-apothic-compats-aether-gravitite-boots.md](loot-entry-apothic-compats-aether-gravitite-boots.md): `a09610fdeb6d738d53e87411045c7dbfade21456`.

## Aether — reconstrução verificada dos 55 recursos

Gerador AetherAffixLootProvider.java blob 03b467f061081d31249e60e9dec1f3789d3d5646: generate filtra namespace/categoria, consulta TieredItem/ArmorItem e itens explícitos; addEntry fixa dimensão aether:the_aether e gate aether. Para cada nome de arquivo, reconstruídos candidatos com os cinco mapas distintos do gerador, ordem de campos do JSON publicado, indentação 4, quality não zero como float, sem newline final. Comparação SHA-1 de Git `sha1("blob "+byte_length+NUL+bytes)` à árvore recursiva fixada confirmou exatamente um candidato por cada 55 arquivos (teste SHA-1 abc e reprodução gravitite_chestplate). Não confundir blob Git com hash do JAR. Os 6 primeiros recursos já consultados diretamente foram preservados. Os 49 restantes têm parâmetros reconstruídos e validados pelo hash de conteúdo, não alegação de download individual. Gates condicionados.

- [loot-entry-apothic-compats-aether-gravitite-chestplate.md](loot-entry-apothic-compats-aether-gravitite-chestplate.md): `e5ea7c676f1ef92e443ea4b6946ba8b0b3452041`.
- [loot-entry-apothic-compats-aether-gravitite-helmet.md](loot-entry-apothic-compats-aether-gravitite-helmet.md): `506ad1da1d9514869af73298bab610cf575a2195`.
- [loot-entry-apothic-compats-aether-gravitite-leggings.md](loot-entry-apothic-compats-aether-gravitite-leggings.md): `2f9dd39483e44431c26fa7b7b33698aa3bd0dd3a`.
- [loot-entry-apothic-compats-aether-gravitite-pickaxe.md](loot-entry-apothic-compats-aether-gravitite-pickaxe.md): `54d9b0c4f6b955e2f07d0522b8392caebeb8f8e0`.
- [loot-entry-apothic-compats-aether-gravitite-shovel.md](loot-entry-apothic-compats-aether-gravitite-shovel.md): `fc0242e4b462c664039118aebc5fb04a8a9141d3`.
- [loot-entry-apothic-compats-aether-gravitite-sword.md](loot-entry-apothic-compats-aether-gravitite-sword.md): `a5d52a814fa5c66ad3022afd0741619f778755d1`.
- [loot-entry-apothic-compats-aether-holy-sword.md](loot-entry-apothic-compats-aether-holy-sword.md): `122a32d8ed3b9b0b5a4d46619b744f362e5418be`.
- [loot-entry-apothic-compats-aether-holystone-axe.md](loot-entry-apothic-compats-aether-holystone-axe.md): `2318e35a1e88dbb544075cc96143299c7eb3ba19`.
- [loot-entry-apothic-compats-aether-holystone-pickaxe.md](loot-entry-apothic-compats-aether-holystone-pickaxe.md): `51afa2268b8b2e8264fb983febf42f598b968542`.
- [loot-entry-apothic-compats-aether-holystone-shovel.md](loot-entry-apothic-compats-aether-holystone-shovel.md): `05f56cf2ce4d8da5348ba70e619602cebe02c10e`.
- [loot-entry-apothic-compats-aether-holystone-sword.md](loot-entry-apothic-compats-aether-holystone-sword.md): `49b552c6a0226b7a2899c41c96a4fd5580f23386`.
- [loot-entry-apothic-compats-aether-lightning-sword.md](loot-entry-apothic-compats-aether-lightning-sword.md): `bef11f3adc9c6762725dae08e96cde7b1c798a07`.
- [loot-entry-apothic-compats-aether-neptune-boots.md](loot-entry-apothic-compats-aether-neptune-boots.md): `9abfae7dcfcb592ecaf0d0723b9244e68d71709b`.
- [loot-entry-apothic-compats-aether-neptune-chestplate.md](loot-entry-apothic-compats-aether-neptune-chestplate.md): `3a818287a6fc063a06eea27d2e35bcd1fa38d50b`.
- [loot-entry-apothic-compats-aether-neptune-helmet.md](loot-entry-apothic-compats-aether-neptune-helmet.md): `953d590ff3aafbfc6389feb83eb09d016b4d050f`.
- [loot-entry-apothic-compats-aether-neptune-leggings.md](loot-entry-apothic-compats-aether-neptune-leggings.md): `d4ca1aa9b44f5b634645837ee44244646ae3c23b`.
- [loot-entry-apothic-compats-aether-obsidian-boots.md](loot-entry-apothic-compats-aether-obsidian-boots.md): `23b4c62cbb071cdfb0d2931b7b93147194d170f6`.
- [loot-entry-apothic-compats-aether-obsidian-chestplate.md](loot-entry-apothic-compats-aether-obsidian-chestplate.md): `338720cccc4795cb3ca0b62f059d25d0d0852a7b`.
- [loot-entry-apothic-compats-aether-obsidian-helmet.md](loot-entry-apothic-compats-aether-obsidian-helmet.md): `46d0cd8133b63843eb841071dc87e6574bf862ce`.
- [loot-entry-apothic-compats-aether-obsidian-leggings.md](loot-entry-apothic-compats-aether-obsidian-leggings.md): `4b6e7118fb820d2f4eda6fe8a3ec4db3f498dada`.
- [loot-entry-apothic-compats-aether-phoenix-boots.md](loot-entry-apothic-compats-aether-phoenix-boots.md): `6f02705b7c63c55f64131f64ff420013cba0ce67`.
- [loot-entry-apothic-compats-aether-phoenix-bow.md](loot-entry-apothic-compats-aether-phoenix-bow.md): `b750a9f898c691f37aaaf7d558bc0387d89ac2af`.
- [loot-entry-apothic-compats-aether-phoenix-chestplate.md](loot-entry-apothic-compats-aether-phoenix-chestplate.md): `7eccc0b579b1909d96dc33155d4e8191dd7dc8d7`.
- [loot-entry-apothic-compats-aether-phoenix-helmet.md](loot-entry-apothic-compats-aether-phoenix-helmet.md): `fe259e8cdc68301cd91766ac4fa7d2f1bacaa839`.
- [loot-entry-apothic-compats-aether-phoenix-leggings.md](loot-entry-apothic-compats-aether-phoenix-leggings.md): `ecf0cf9b96d73ba8351670745b1e9626c0572ae5`.
- [loot-entry-apothic-compats-aether-poison-dart-shooter.md](loot-entry-apothic-compats-aether-poison-dart-shooter.md): `9c0a14315758f8d9c44ee3e06b72fcd5e65d7894`.
- [loot-entry-apothic-compats-aether-sentry-boots.md](loot-entry-apothic-compats-aether-sentry-boots.md): `64b8ce05a5ec810f7b6bb449c657b323ef7e2731`.
- [loot-entry-apothic-compats-aether-skyroot-axe.md](loot-entry-apothic-compats-aether-skyroot-axe.md): `1ff478a5b032d02d1eeafbae69ab7cbbe243308f`.
- [loot-entry-apothic-compats-aether-skyroot-pickaxe.md](loot-entry-apothic-compats-aether-skyroot-pickaxe.md): `5e7d602b354c6f6274a294ca9f09f9e5a628fd40`.
- [loot-entry-apothic-compats-aether-skyroot-shovel.md](loot-entry-apothic-compats-aether-skyroot-shovel.md): `e3ead3d6eaccb6f039279be32d0e7286c11fc9f4`.
- [loot-entry-apothic-compats-aether-skyroot-sword.md](loot-entry-apothic-compats-aether-skyroot-sword.md): `2e8585312909c968643a3f7c2f775175d37f49fb`.
- [loot-entry-apothic-compats-aether-valkyrie-axe.md](loot-entry-apothic-compats-aether-valkyrie-axe.md): `e2764a5daf2af28c4384403513cba26b09c27c1d`.
- [loot-entry-apothic-compats-aether-valkyrie-boots.md](loot-entry-apothic-compats-aether-valkyrie-boots.md): `65eef308a5bee8b7a44a7dcef4154a2608315491`.
- [loot-entry-apothic-compats-aether-valkyrie-chestplate.md](loot-entry-apothic-compats-aether-valkyrie-chestplate.md): `ade7f7852ca944e4469891693223cab21bf28a39`.
- [loot-entry-apothic-compats-aether-valkyrie-helmet.md](loot-entry-apothic-compats-aether-valkyrie-helmet.md): `429670f2f772b71dfd547508f3a3385b41a344ef`.
- [loot-entry-apothic-compats-aether-valkyrie-hoe.md](loot-entry-apothic-compats-aether-valkyrie-hoe.md): `f16de940111ed62bf2d561979e4ccaac3de6a927`.
- [loot-entry-apothic-compats-aether-valkyrie-lance.md](loot-entry-apothic-compats-aether-valkyrie-lance.md): `45eb3ba5d92b72c55717824c92edd4bc9fe28871`.
- [loot-entry-apothic-compats-aether-valkyrie-leggings.md](loot-entry-apothic-compats-aether-valkyrie-leggings.md): `abb250ae71d94b4f5c0c7a1c746c781b41aef361`.
- [loot-entry-apothic-compats-aether-valkyrie-pickaxe.md](loot-entry-apothic-compats-aether-valkyrie-pickaxe.md): `ce43dc8f8e1787726cf8b29deabf92a9c7c97c90`.
- [loot-entry-apothic-compats-aether-valkyrie-shovel.md](loot-entry-apothic-compats-aether-valkyrie-shovel.md): `5fecc5953706f89fda27524d7e33b12d06fb8989`.
- [loot-entry-apothic-compats-aether-vampire-blade.md](loot-entry-apothic-compats-aether-vampire-blade.md): `19a8a2bf09e6bb80960e5c94c13fcaecb719318c`.
- [loot-entry-apothic-compats-aether-zanite-axe.md](loot-entry-apothic-compats-aether-zanite-axe.md): `cb3f3b5bbe780c7eb5e4eb180053458435c8c8cf`.
- [loot-entry-apothic-compats-aether-zanite-boots.md](loot-entry-apothic-compats-aether-zanite-boots.md): `c69eb7f1c472ca73a2e51fecf6b0ee575ef96bf2`.
- [loot-entry-apothic-compats-aether-zanite-chestplate.md](loot-entry-apothic-compats-aether-zanite-chestplate.md): `20794d088b1fb68902bfa86add167e77570dcc25`.
- [loot-entry-apothic-compats-aether-zanite-helmet.md](loot-entry-apothic-compats-aether-zanite-helmet.md): `10744ed03192b6b36bc74d211b97e8d761d1c4e3`.
- [loot-entry-apothic-compats-aether-zanite-leggings.md](loot-entry-apothic-compats-aether-zanite-leggings.md): `48bcbe507c6f1def93bdb28cf39201308992a883`.
- [loot-entry-apothic-compats-aether-zanite-pickaxe.md](loot-entry-apothic-compats-aether-zanite-pickaxe.md): `3da24d6ae8ab3a76063ecfd2cb0079d1df82335f`.
- [loot-entry-apothic-compats-aether-zanite-shovel.md](loot-entry-apothic-compats-aether-zanite-shovel.md): `6e0141c9ecab53c01aa2524ad1c362fab78f4a7c`.
- [loot-entry-apothic-compats-aether-zanite-sword.md](loot-entry-apothic-compats-aether-zanite-sword.md): `ac987e0eff017c911a64fca7eafbbff5dc779624`.
