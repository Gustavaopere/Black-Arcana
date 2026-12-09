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

## Allthemodium — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/allthemodium/ATMAffixLootProvider.java) blob `7f537ccf4f667456816c53c2c90069f39a59341d`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target não localizado por nome na modlist. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-allthemodium-allthemodium-axe.md](loot-entry-apothic-compats-allthemodium-allthemodium-axe.md): `3a907d9faedca3da3ab1a52218e01b748fe2a39a`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-boots.md](loot-entry-apothic-compats-allthemodium-allthemodium-boots.md): `3981956794aea0509256b3cea87ee9dc0ab8a4c4`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-chestplate.md](loot-entry-apothic-compats-allthemodium-allthemodium-chestplate.md): `b73f7a3eff439e40b627eb4f20e2a5ac183c8451`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-helmet.md](loot-entry-apothic-compats-allthemodium-allthemodium-helmet.md): `a1bce3ab85baa6aea1e368c483bbaf3ebd31e1e5`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-hoe.md](loot-entry-apothic-compats-allthemodium-allthemodium-hoe.md): `a4aa55b1f4d1d4c057987c369bc46088fe576334`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-leggings.md](loot-entry-apothic-compats-allthemodium-allthemodium-leggings.md): `65a540adf5e3cb0e1bd19f049f7bd0a51dd42c69`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-mace.md](loot-entry-apothic-compats-allthemodium-allthemodium-mace.md): `ba44cd060f6a0f10d200ea71d474e0ed1ba5ed92`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-pickaxe.md](loot-entry-apothic-compats-allthemodium-allthemodium-pickaxe.md): `e508a0b6bb40a114101e5f148d20201271846adf`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-shovel.md](loot-entry-apothic-compats-allthemodium-allthemodium-shovel.md): `022f5718518d33e70a7d5a1885988e39150b40d3`.
- [loot-entry-apothic-compats-allthemodium-allthemodium-sword.md](loot-entry-apothic-compats-allthemodium-allthemodium-sword.md): `654db7d269a33638c8bd8a34c8fdc4257a43a51b`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-axe.md](loot-entry-apothic-compats-allthemodium-unobtainium-axe.md): `c0729bea47ff09814fe7193b975928290ffae9bf`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-boots.md](loot-entry-apothic-compats-allthemodium-unobtainium-boots.md): `39ce04e67bb15db861050ef5d495c6c57b1a21a2`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-chestplate.md](loot-entry-apothic-compats-allthemodium-unobtainium-chestplate.md): `9bb7110275b0fe2a5572ef805ed57a491d9e66c2`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-helmet.md](loot-entry-apothic-compats-allthemodium-unobtainium-helmet.md): `973a60b6960fd987c5a4b56c86397c14b6e11229`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-hoe.md](loot-entry-apothic-compats-allthemodium-unobtainium-hoe.md): `7829b9096f7e43a14560e39a8e91e4d1891d68da`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-leggings.md](loot-entry-apothic-compats-allthemodium-unobtainium-leggings.md): `053f3dc5fc5e6dd77dfd61d00c8b667f62033e3f`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-mace.md](loot-entry-apothic-compats-allthemodium-unobtainium-mace.md): `06dca6c363adacd8a1faefaae29903c71a35536e`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-pickaxe.md](loot-entry-apothic-compats-allthemodium-unobtainium-pickaxe.md): `928580856a8561354c9885b85bc23b39f5e8569d`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-shovel.md](loot-entry-apothic-compats-allthemodium-unobtainium-shovel.md): `c3a5d1cde61e46ec3c9394be7cfccb6db2c434b8`.
- [loot-entry-apothic-compats-allthemodium-unobtainium-sword.md](loot-entry-apothic-compats-allthemodium-unobtainium-sword.md): `43552a9dcde25cf50c53049fa047bce78bfc5c75`.
- [loot-entry-apothic-compats-allthemodium-vibranium-axe.md](loot-entry-apothic-compats-allthemodium-vibranium-axe.md): `2f1d031a29487ea8137c2fe91d0e9719f3532f90`.
- [loot-entry-apothic-compats-allthemodium-vibranium-boots.md](loot-entry-apothic-compats-allthemodium-vibranium-boots.md): `6f67f0551cd2bf03d7cbad103a746533b499cbab`.
- [loot-entry-apothic-compats-allthemodium-vibranium-chestplate.md](loot-entry-apothic-compats-allthemodium-vibranium-chestplate.md): `8cf24a5d29558ae526abe441040e20a45c597eea`.
- [loot-entry-apothic-compats-allthemodium-vibranium-helmet.md](loot-entry-apothic-compats-allthemodium-vibranium-helmet.md): `2f011fb0d8d4d2a279048d102f385d12c40614e8`.
- [loot-entry-apothic-compats-allthemodium-vibranium-hoe.md](loot-entry-apothic-compats-allthemodium-vibranium-hoe.md): `fbc3008f32306deca58b7c9601cd9497b00dd637`.
- [loot-entry-apothic-compats-allthemodium-vibranium-leggings.md](loot-entry-apothic-compats-allthemodium-vibranium-leggings.md): `f5360617bf82bdb8718ae6cb690dde6f65792cdb`.
- [loot-entry-apothic-compats-allthemodium-vibranium-mace.md](loot-entry-apothic-compats-allthemodium-vibranium-mace.md): `e88ab5e0e567e00fbc2e485e9fee149f939df744`.
- [loot-entry-apothic-compats-allthemodium-vibranium-pickaxe.md](loot-entry-apothic-compats-allthemodium-vibranium-pickaxe.md): `e25ae70e51898c11436c24f59abb5de0da7a7577`.
- [loot-entry-apothic-compats-allthemodium-vibranium-shovel.md](loot-entry-apothic-compats-allthemodium-vibranium-shovel.md): `99329f6a6f78baa211415ea75655975465ab919a`.
- [loot-entry-apothic-compats-allthemodium-vibranium-sword.md](loot-entry-apothic-compats-allthemodium-vibranium-sword.md): `2b2f62e358e130b11e34d582353dc0dd81729a49`.

## Ars Nouveau 5.14.0 — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/ars_nouveau/ArsAffixLootProvider.java) blob `ec0584f953da4ef49985e42a00d0701c79cac106`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target declarado na modlist; não inferir categoria final. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-ars-nouveau-arcanist-boots.md](loot-entry-apothic-compats-ars-nouveau-arcanist-boots.md): `2e96599c423dada95d8af4dc68011e962d8303c8`.
- [loot-entry-apothic-compats-ars-nouveau-arcanist-hood.md](loot-entry-apothic-compats-ars-nouveau-arcanist-hood.md): `efafed671b77d588223fb5dcca3d961cbe48c08a`.
- [loot-entry-apothic-compats-ars-nouveau-arcanist-leggings.md](loot-entry-apothic-compats-ars-nouveau-arcanist-leggings.md): `baaa16b18509831812cec3b492592b20ef6ac3a6`.
- [loot-entry-apothic-compats-ars-nouveau-arcanist-robes.md](loot-entry-apothic-compats-ars-nouveau-arcanist-robes.md): `8cc241921fa4c95d9e195f9cfad7ae006864dbe2`.
- [loot-entry-apothic-compats-ars-nouveau-battlemage-boots.md](loot-entry-apothic-compats-ars-nouveau-battlemage-boots.md): `660b568d3663ef401476895495f808dfb2a1f391`.
- [loot-entry-apothic-compats-ars-nouveau-battlemage-hood.md](loot-entry-apothic-compats-ars-nouveau-battlemage-hood.md): `d34fe5a8c48e0128ec529f1623601b78856f9f2e`.
- [loot-entry-apothic-compats-ars-nouveau-battlemage-leggings.md](loot-entry-apothic-compats-ars-nouveau-battlemage-leggings.md): `4b4ae5a7f02a7a0a01d66b672a764e16d9990a4a`.
- [loot-entry-apothic-compats-ars-nouveau-battlemage-robes.md](loot-entry-apothic-compats-ars-nouveau-battlemage-robes.md): `db79457133f5efdf8b9601d5cef9872d8e4e063b`.
- [loot-entry-apothic-compats-ars-nouveau-enchanters-shield.md](loot-entry-apothic-compats-ars-nouveau-enchanters-shield.md): `49e8f760f34b1cedf8e755df0886185daaa470c0`.
- [loot-entry-apothic-compats-ars-nouveau-enchanters-sword.md](loot-entry-apothic-compats-ars-nouveau-enchanters-sword.md): `51a71f61c2ab2d252fa2c1d27979706b1357e54c`.
- [loot-entry-apothic-compats-ars-nouveau-sorcerer-boots.md](loot-entry-apothic-compats-ars-nouveau-sorcerer-boots.md): `d77236183d606c4ae71558ff74e943a44da3b1bd`.
- [loot-entry-apothic-compats-ars-nouveau-sorcerer-hood.md](loot-entry-apothic-compats-ars-nouveau-sorcerer-hood.md): `e57231b490e56cc2b072496ad9ece5ef0ff7a62a`.
- [loot-entry-apothic-compats-ars-nouveau-sorcerer-leggings.md](loot-entry-apothic-compats-ars-nouveau-sorcerer-leggings.md): `abbe59b7833558dca3238e29f585fbaa021c2d89`.
- [loot-entry-apothic-compats-ars-nouveau-sorcerer-robes.md](loot-entry-apothic-compats-ars-nouveau-sorcerer-robes.md): `9817ffcb5ae8d0db129f769f09511d797eed24f0`.

## Cataclysm 3.33 — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/cataclysm/CataclysmAffixLootProvider.java) blob `afa72b733526b4756665edd7e2740cf9e8c483cb`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target declarado na modlist; não inferir categoria final. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-cataclysm-black-steel-axe.md](loot-entry-apothic-compats-cataclysm-black-steel-axe.md): `6301f7762864cc1d3a3d500f4297e8d458c9c491`.
- [loot-entry-apothic-compats-cataclysm-black-steel-pickaxe.md](loot-entry-apothic-compats-cataclysm-black-steel-pickaxe.md): `4fc41f036b78e1e06d3de6a2a5d71189fb72e4e1`.
- [loot-entry-apothic-compats-cataclysm-black-steel-shovel.md](loot-entry-apothic-compats-cataclysm-black-steel-shovel.md): `217b1072c2863245d2a6c91bc0663756e781d638`.
- [loot-entry-apothic-compats-cataclysm-black-steel-sword.md](loot-entry-apothic-compats-cataclysm-black-steel-sword.md): `3ee22729d55ed184911a699f897215beda0ce090`.

## Deep Aether — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/deep_aether/DeepAetherAffixLootProvider.java) blob `daa4815ab15a4d9b3e05eec3a51f573bafd0189f`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target não localizado por nome na modlist. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-deep-aether-skyjade-boots.md](loot-entry-apothic-compats-deep-aether-skyjade-boots.md): `89821bf39c837194750da0c8504cb1dc8e2a7a38`.
- [loot-entry-apothic-compats-deep-aether-skyjade-chestplate.md](loot-entry-apothic-compats-deep-aether-skyjade-chestplate.md): `3cb4f3961e452da8aac14068495686fc3cda54c2`.
- [loot-entry-apothic-compats-deep-aether-skyjade-helmet.md](loot-entry-apothic-compats-deep-aether-skyjade-helmet.md): `7458808d0166bc441944e6db19122db1fc069420`.
- [loot-entry-apothic-compats-deep-aether-skyjade-leggings.md](loot-entry-apothic-compats-deep-aether-skyjade-leggings.md): `3f6cc20402839cfb3a1b59876a4700ecaae4602d`.
- [loot-entry-apothic-compats-deep-aether-skyjade-pickaxe.md](loot-entry-apothic-compats-deep-aether-skyjade-pickaxe.md): `a8d114b9a1c28e64168f6476a1d70dcfd84e9713`.
- [loot-entry-apothic-compats-deep-aether-skyjade-shovel.md](loot-entry-apothic-compats-deep-aether-skyjade-shovel.md): `a9c47b1bcc16ef2b86bc48ebdde85c4c865e95b7`.
- [loot-entry-apothic-compats-deep-aether-skyjade-sword.md](loot-entry-apothic-compats-deep-aether-skyjade-sword.md): `a79caf6e32f88bcaa582ebe138b862f09b3d0444`.
- [loot-entry-apothic-compats-deep-aether-storm-bow.md](loot-entry-apothic-compats-deep-aether-storm-bow.md): `9d96e6a9f9cf1e7d6430c685fb42aeabbb6b33db`.
- [loot-entry-apothic-compats-deep-aether-storm-sword.md](loot-entry-apothic-compats-deep-aether-storm-sword.md): `7d1882d4b1d010e892f669c3bfe29670bd9f2419`.
- [loot-entry-apothic-compats-deep-aether-stormforged-boots.md](loot-entry-apothic-compats-deep-aether-stormforged-boots.md): `4ecbd5a24021e6261ac64aaa5922ae0e40b440e5`.
- [loot-entry-apothic-compats-deep-aether-stormforged-chestplate.md](loot-entry-apothic-compats-deep-aether-stormforged-chestplate.md): `54eebc5c22bd567d233439b6ee6c15087f0f2fe7`.
- [loot-entry-apothic-compats-deep-aether-stormforged-helmet.md](loot-entry-apothic-compats-deep-aether-stormforged-helmet.md): `7ea79f0f444ef7e9227fd53167a67c8066590f2d`.
- [loot-entry-apothic-compats-deep-aether-stormforged-leggings.md](loot-entry-apothic-compats-deep-aether-stormforged-leggings.md): `0baff1e443039369f5712d110ddbeab8d19fcc1f`.
- [loot-entry-apothic-compats-deep-aether-stratus-axe.md](loot-entry-apothic-compats-deep-aether-stratus-axe.md): `dc052bc5ad7a162b3e6bba839cef0c493a0d3410`.
- [loot-entry-apothic-compats-deep-aether-stratus-boots.md](loot-entry-apothic-compats-deep-aether-stratus-boots.md): `5a5578efba57e4569c06972dafc3e12a566462ff`.
- [loot-entry-apothic-compats-deep-aether-stratus-chestplate.md](loot-entry-apothic-compats-deep-aether-stratus-chestplate.md): `ce89bc841f5271a1d2ed8d6626a93f334d2bbded`.
- [loot-entry-apothic-compats-deep-aether-stratus-helmet.md](loot-entry-apothic-compats-deep-aether-stratus-helmet.md): `b24b0c6e8fa945e42f9166a2ceb74e80fe0ee546`.
- [loot-entry-apothic-compats-deep-aether-stratus-leggings.md](loot-entry-apothic-compats-deep-aether-stratus-leggings.md): `e4140559f8e303689364122eca756a96f6ddf645`.
- [loot-entry-apothic-compats-deep-aether-stratus-pickaxe.md](loot-entry-apothic-compats-deep-aether-stratus-pickaxe.md): `f2a99f2db518b61273823f5c80b7ba45db126ff8`.
- [loot-entry-apothic-compats-deep-aether-stratus-shovel.md](loot-entry-apothic-compats-deep-aether-stratus-shovel.md): `580d6793e6d555cb65794b530ebd0a57a88a6694`.
- [loot-entry-apothic-compats-deep-aether-stratus-sword.md](loot-entry-apothic-compats-deep-aether-stratus-sword.md): `821f3e13c8f4b2c33846881981ba571db9418965`.

## Deeper and Darker 1.4.1 — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/deeperdarker/DeeperDarkerAffixLootProvider.java) blob `1677527c73563dc46ca1dbf279b6521a053731f2`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target declarado na modlist; não inferir categoria final. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-deeperdarker-resonarium-axe.md](loot-entry-apothic-compats-deeperdarker-resonarium-axe.md): `716a76f89a5f6c31afe47f680357ab29a579b12a`.
- [loot-entry-apothic-compats-deeperdarker-resonarium-boots.md](loot-entry-apothic-compats-deeperdarker-resonarium-boots.md): `08d725ea64c609f52a79538ec63f592b7525111e`.
- [loot-entry-apothic-compats-deeperdarker-resonarium-chestplate.md](loot-entry-apothic-compats-deeperdarker-resonarium-chestplate.md): `64ec0b311a70e19607a84f39238568218f5c719a`.
- [loot-entry-apothic-compats-deeperdarker-resonarium-helmet.md](loot-entry-apothic-compats-deeperdarker-resonarium-helmet.md): `94a7dc7a110b7a5b79b4cbbcfb5721697ccc329b`.
- [loot-entry-apothic-compats-deeperdarker-resonarium-leggings.md](loot-entry-apothic-compats-deeperdarker-resonarium-leggings.md): `9d89a6e41b50df2012e9e188baa4849f06e0fde9`.
- [loot-entry-apothic-compats-deeperdarker-resonarium-pickaxe.md](loot-entry-apothic-compats-deeperdarker-resonarium-pickaxe.md): `79d280b906dceb822b239ba2e03d82f3c70c9674`.
- [loot-entry-apothic-compats-deeperdarker-resonarium-shovel.md](loot-entry-apothic-compats-deeperdarker-resonarium-shovel.md): `2da35fa6d80b2a5d99288e55dad2d02cf56f2e7f`.
- [loot-entry-apothic-compats-deeperdarker-resonarium-sword.md](loot-entry-apothic-compats-deeperdarker-resonarium-sword.md): `9020b37a9c7cf646ec8fb1ae044c2583c40604c3`.
- [loot-entry-apothic-compats-deeperdarker-warden-axe.md](loot-entry-apothic-compats-deeperdarker-warden-axe.md): `4a4749b7ffbd315a31afa80cfa196caca5f5938f`.
- [loot-entry-apothic-compats-deeperdarker-warden-boots.md](loot-entry-apothic-compats-deeperdarker-warden-boots.md): `7a49bc1fb7d88f619024d958ca85e8d570747444`.
- [loot-entry-apothic-compats-deeperdarker-warden-chestplate.md](loot-entry-apothic-compats-deeperdarker-warden-chestplate.md): `744a034144ada805d31027c5daaff2be3349a72f`.
- [loot-entry-apothic-compats-deeperdarker-warden-helmet.md](loot-entry-apothic-compats-deeperdarker-warden-helmet.md): `05d62cd29f1d7edced4a6376f82906e0aa303e26`.
- [loot-entry-apothic-compats-deeperdarker-warden-leggings.md](loot-entry-apothic-compats-deeperdarker-warden-leggings.md): `7bd29a8df42309965ebb9bfd213e6d9194246536`.
- [loot-entry-apothic-compats-deeperdarker-warden-pickaxe.md](loot-entry-apothic-compats-deeperdarker-warden-pickaxe.md): `a15e77d373f50bcb6ff4a402434d4f11fc1806b9`.
- [loot-entry-apothic-compats-deeperdarker-warden-shovel.md](loot-entry-apothic-compats-deeperdarker-warden-shovel.md): `b966dab549d15a0f4436bcb81ccb2c7c94110535`.
- [loot-entry-apothic-compats-deeperdarker-warden-sword.md](loot-entry-apothic-compats-deeperdarker-warden-sword.md): `023fe71b6da98ea13ea975df186b093e6557c12c`.

## Eternal Starlight — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/eternal_starlight/StarlightAffixLootProvider.java) blob `0cc4b0e1c9e39ad21f77f57a320496cd6cb6beb1`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target não localizado por nome na modlist. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-eternal-starlight-aethersent-boots.md](loot-entry-apothic-compats-eternal-starlight-aethersent-boots.md): `337b2991db4f638d8e780ee23fe9aff93597b874`.
- [loot-entry-apothic-compats-eternal-starlight-aethersent-bottoms.md](loot-entry-apothic-compats-eternal-starlight-aethersent-bottoms.md): `9f0202d6825432d0d6b2e84dd2699be4654f81fd`.
- [loot-entry-apothic-compats-eternal-starlight-aethersent-cape.md](loot-entry-apothic-compats-eternal-starlight-aethersent-cape.md): `09e360ee354405bd97a66f7ea3cdf3be8ace686f`.
- [loot-entry-apothic-compats-eternal-starlight-aethersent-hood.md](loot-entry-apothic-compats-eternal-starlight-aethersent-hood.md): `fbe9bc145920996218f54ef2815b12dc0e203c24`.
- [loot-entry-apothic-compats-eternal-starlight-air-sac-boots.md](loot-entry-apothic-compats-eternal-starlight-air-sac-boots.md): `328a901e10dfd4293b8cb11b582e830d5a311488`.
- [loot-entry-apothic-compats-eternal-starlight-air-sac-mask.md](loot-entry-apothic-compats-eternal-starlight-air-sac-mask.md): `c8e3870a06cc5970afbfb2bf2a3d09f2bf05dac8`.
- [loot-entry-apothic-compats-eternal-starlight-alchemist-mask.md](loot-entry-apothic-compats-eternal-starlight-alchemist-mask.md): `77d7f082831a7040c87dfc36fdec7925ed723e25`.
- [loot-entry-apothic-compats-eternal-starlight-alchemist-robe.md](loot-entry-apothic-compats-eternal-starlight-alchemist-robe.md): `5c093887ce8d205d50be2a5e93a6535c167861d9`.
- [loot-entry-apothic-compats-eternal-starlight-amaramber-axe.md](loot-entry-apothic-compats-eternal-starlight-amaramber-axe.md): `ee656659949614bded0cb61372d2d377b147fbb3`.
- [loot-entry-apothic-compats-eternal-starlight-amaramber-chestplate.md](loot-entry-apothic-compats-eternal-starlight-amaramber-chestplate.md): `06ca304dcb489723f64f81e76651236ad23a3f5c`.
- [loot-entry-apothic-compats-eternal-starlight-amaramber-mask.md](loot-entry-apothic-compats-eternal-starlight-amaramber-mask.md): `3e3fda696140b2c9a2779dbd1a20d55653214dda`.
- [loot-entry-apothic-compats-eternal-starlight-amaramber-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-amaramber-pickaxe.md): `bb93083ff46b4a0a9a79ff3a19b84850f0a92898`.
- [loot-entry-apothic-compats-eternal-starlight-amaramber-shovel.md](loot-entry-apothic-compats-eternal-starlight-amaramber-shovel.md): `f8252b7e3e57f62453b7d0e16299187e1199cea7`.
- [loot-entry-apothic-compats-eternal-starlight-amaramber-sickle.md](loot-entry-apothic-compats-eternal-starlight-amaramber-sickle.md): `3a5f8784f28472cb47c6cf9c5325de00bcb6cd3c`.
- [loot-entry-apothic-compats-eternal-starlight-amaramber-sword.md](loot-entry-apothic-compats-eternal-starlight-amaramber-sword.md): `0c338c4e1d3e1f5648a82121410a8db8a58266f5`.
- [loot-entry-apothic-compats-eternal-starlight-candlash.md](loot-entry-apothic-compats-eternal-starlight-candlash.md): `6a93e8243ad2bb8dba53789def389fb6761a2c8f`.
- [loot-entry-apothic-compats-eternal-starlight-crescent-spear.md](loot-entry-apothic-compats-eternal-starlight-crescent-spear.md): `9539b4f4d882d19b783e288e4ea0249bf58958a9`.
- [loot-entry-apothic-compats-eternal-starlight-crystal-crossbow.md](loot-entry-apothic-compats-eternal-starlight-crystal-crossbow.md): `84ac6eaab9b216306319c254409d5d2bdbcf6ced`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-axe.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-axe.md): `24eb75852dc80cf2ffdfaa3abdff5642b52752c7`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-boots.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-boots.md): `5df07b1a4e3b137999885e7dc15d73eee470e69b`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-chestplate.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-chestplate.md): `6d80fb5150dda506fce1c018328b287aca709de1`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-helmet.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-helmet.md): `455708c25ec9b7ed1bb90ce2d49306dd5579d6b3`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-leggings.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-leggings.md): `0ea1584324a0bf9120c9262cc56dd1c01bce42a1`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-pickaxe.md): `c15830a3f05c09e3d0e27ecc91113c01e011222f`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-shovel.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-shovel.md): `aff70b0eac07ed6de950dc6b0697a83955b5c4b0`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-sickle.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-sickle.md): `df336c7e7b3c3a8a139bcee612a17c492a23bf62`.
- [loot-entry-apothic-compats-eternal-starlight-deepsilver-sword.md](loot-entry-apothic-compats-eternal-starlight-deepsilver-sword.md): `f6733be5c8021554049d9c4bcf3ed6f33668a727`.
- [loot-entry-apothic-compats-eternal-starlight-flowglaze-axe.md](loot-entry-apothic-compats-eternal-starlight-flowglaze-axe.md): `7e7245d03d26deb3ea364baf7cce66690e5dbc87`.
- [loot-entry-apothic-compats-eternal-starlight-flowglaze-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-flowglaze-pickaxe.md): `05cfae98ff6d5e9ca9a11a77e34a55e2dab62e98`.
- [loot-entry-apothic-compats-eternal-starlight-flowglaze-scythe.md](loot-entry-apothic-compats-eternal-starlight-flowglaze-scythe.md): `4219d4e118b8f83b99f9e885cedfb5ba3bc0e616`.
- [loot-entry-apothic-compats-eternal-starlight-flowglaze-shovel.md](loot-entry-apothic-compats-eternal-starlight-flowglaze-shovel.md): `51d63759c62d9e1a483955716dd6be6dcaf0c6ce`.
- [loot-entry-apothic-compats-eternal-starlight-flowglaze-sword.md](loot-entry-apothic-compats-eternal-starlight-flowglaze-sword.md): `021ec955833e62b4680f6483350d8519d8ebf4fe`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-axe.md](loot-entry-apothic-compats-eternal-starlight-glacite-axe.md): `bcbb7c9802d5fb6876104497f83598aad889a1a0`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-boots.md](loot-entry-apothic-compats-eternal-starlight-glacite-boots.md): `1e6876bb47720c648d83f39c0ada359ca8f4197b`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-chestplate.md](loot-entry-apothic-compats-eternal-starlight-glacite-chestplate.md): `a2313b96676f25c3fb33dfe0d7c5dc7d8d9a5d64`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-helmet.md](loot-entry-apothic-compats-eternal-starlight-glacite-helmet.md): `b984d5a2163452b31320da63343620ef740ed44b`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-leggings.md](loot-entry-apothic-compats-eternal-starlight-glacite-leggings.md): `e55356002d1b7294b7114dd243e3bd9dca9eee38`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-glacite-pickaxe.md): `7a8bfb0c2c56a3270bc2d8e79309eeb93809849d`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-scythe.md](loot-entry-apothic-compats-eternal-starlight-glacite-scythe.md): `24f8c61acd4f605703571a6c7814e487d50bd09e`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-shield.md](loot-entry-apothic-compats-eternal-starlight-glacite-shield.md): `dfa446a7caf92b6598bceb7dc4f93f3e6cdce77c`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-shovel.md](loot-entry-apothic-compats-eternal-starlight-glacite-shovel.md): `fbc0131bad83fd350b26a46186d7678d1ef25fc4`.
- [loot-entry-apothic-compats-eternal-starlight-glacite-sword.md](loot-entry-apothic-compats-eternal-starlight-glacite-sword.md): `e2b994b7d4b696821687bd08ba17a53f76cfa73f`.
- [loot-entry-apothic-compats-eternal-starlight-gravity-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-gravity-pickaxe.md): `eda670cd79a041ca464205cb2545006ab6cc2942`.
- [loot-entry-apothic-compats-eternal-starlight-malarite-axe.md](loot-entry-apothic-compats-eternal-starlight-malarite-axe.md): `27b469658cb234d6825213758dadaaee7f0030e3`.
- [loot-entry-apothic-compats-eternal-starlight-malarite-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-malarite-pickaxe.md): `93b91bce9b397dfc544901abbd153f8ec7ee2dd4`.
- [loot-entry-apothic-compats-eternal-starlight-malarite-shovel.md](loot-entry-apothic-compats-eternal-starlight-malarite-shovel.md): `a2ac9aac7f5602cd587b9d86ce8224fbffe73898`.
- [loot-entry-apothic-compats-eternal-starlight-malarite-sickle.md](loot-entry-apothic-compats-eternal-starlight-malarite-sickle.md): `8141adec8bb23fcb3ebcfee7bf8c207bf1d1ac0b`.
- [loot-entry-apothic-compats-eternal-starlight-malarite-spear.md](loot-entry-apothic-compats-eternal-starlight-malarite-spear.md): `980614a431599d2979795df1446c813be991ed6a`.
- [loot-entry-apothic-compats-eternal-starlight-malarite-sword.md](loot-entry-apothic-compats-eternal-starlight-malarite-sword.md): `007c18e9b125687ab1ea29dc794904944b4cedd6`.
- [loot-entry-apothic-compats-eternal-starlight-mechanical-crossbow.md](loot-entry-apothic-compats-eternal-starlight-mechanical-crossbow.md): `3055a857482997a75eb22c9d1b763af50139a628`.
- [loot-entry-apothic-compats-eternal-starlight-moonring-bow.md](loot-entry-apothic-compats-eternal-starlight-moonring-bow.md): `56f1f78e0e11a667d03769813c1c2b127f0eeddf`.
- [loot-entry-apothic-compats-eternal-starlight-moonring-greatsword.md](loot-entry-apothic-compats-eternal-starlight-moonring-greatsword.md): `f012254206e03c3a3e03cb2d27fe8c5d33699ac1`.
- [loot-entry-apothic-compats-eternal-starlight-petal-scythe.md](loot-entry-apothic-compats-eternal-starlight-petal-scythe.md): `c0268e1aa4021152e974e879f7e20c9cb015105e`.
- [loot-entry-apothic-compats-eternal-starlight-rage-of-stars.md](loot-entry-apothic-compats-eternal-starlight-rage-of-stars.md): `465851b6fba778da414def42e7854eb2cd0b4261`.
- [loot-entry-apothic-compats-eternal-starlight-shattered-sword.md](loot-entry-apothic-compats-eternal-starlight-shattered-sword.md): `1e14917e829a9ee1792234d499afb752eadfe135`.
- [loot-entry-apothic-compats-eternal-starlight-starfall-longbow.md](loot-entry-apothic-compats-eternal-starlight-starfall-longbow.md): `371ed3fb02e58af28f25c0a850f6bd8f1e7a131b`.
- [loot-entry-apothic-compats-eternal-starlight-starfire-axe.md](loot-entry-apothic-compats-eternal-starlight-starfire-axe.md): `f2177c18a0251f3b32793284eae84305395bf1ba`.
- [loot-entry-apothic-compats-eternal-starlight-starfire-hammer.md](loot-entry-apothic-compats-eternal-starlight-starfire-hammer.md): `39588c14141aa03976a8eceb88d7faa163e90c0c`.
- [loot-entry-apothic-compats-eternal-starlight-starfire-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-starfire-pickaxe.md): `bb5fcb04485d6f1f9d61455d71fe48d4d12c0a33`.
- [loot-entry-apothic-compats-eternal-starlight-starfire-scythe.md](loot-entry-apothic-compats-eternal-starlight-starfire-scythe.md): `e0531276cb33b930911a19b80f24a601172e77c9`.
- [loot-entry-apothic-compats-eternal-starlight-starfire-shovel.md](loot-entry-apothic-compats-eternal-starlight-starfire-shovel.md): `0a95d205a49135daab9a28548b3a33e0269493d2`.
- [loot-entry-apothic-compats-eternal-starlight-starfire-sword.md](loot-entry-apothic-compats-eternal-starlight-starfire-sword.md): `70e170d44eced2402506167e5d4f85485d85b4a3`.
- [loot-entry-apothic-compats-eternal-starlight-starlit-diamond-axe.md](loot-entry-apothic-compats-eternal-starlight-starlit-diamond-axe.md): `8468f558312e867619fc0fe1e3739808ddf094a6`.
- [loot-entry-apothic-compats-eternal-starlight-starlit-diamond-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-starlit-diamond-pickaxe.md): `9e9b0e89e705614a742733df39c23bf8ec3753d3`.
- [loot-entry-apothic-compats-eternal-starlight-starlit-diamond-shovel.md](loot-entry-apothic-compats-eternal-starlight-starlit-diamond-shovel.md): `573af3336848a113c1cd89cfaac34d80b1933de2`.
- [loot-entry-apothic-compats-eternal-starlight-starlit-diamond-sword.md](loot-entry-apothic-compats-eternal-starlight-starlit-diamond-sword.md): `222cc2a31734108eb327cdcb5cd8b8e4d4d8054b`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-axe.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-axe.md): `b346ee59ab05d31ed4bdd0cced4936d7768bbb52`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-boots.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-boots.md): `f625f55adb8355556128cc9512cb2b3d310e9cf2`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-chestplate.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-chestplate.md): `c4ad989a34c3d4f12a644003b99d5bf3b4bb9970`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-hammer.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-hammer.md): `8a664369299ca733bfc382e53efceb4997a38fb2`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-helmet.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-helmet.md): `d3684b572a87552caff1db1ddd48bf6a3169fb9e`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-leggings.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-leggings.md): `328f33790d82d0d8ebb87ba180d20613e8362a25`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-pickaxe.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-pickaxe.md): `73f833403c0397f31a61e6a93c4302706df25e4d`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-scythe.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-scythe.md): `e3bbedbab01d8663d8bffb745f7fd5c6e8088495`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-shovel.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-shovel.md): `aa3cfbdd6da65fd6b0a9e25dcc3e0ce8d4d78cad`.
- [loot-entry-apothic-compats-eternal-starlight-thermal-springstone-sword.md](loot-entry-apothic-compats-eternal-starlight-thermal-springstone-sword.md): `148567c788b5b9a7c78ee30c06ed2c7495bb8c9a`.

## Farmer's Delight 1.3.4 — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/farmersdelight/FarmersDelightAffixLootProvider.java) blob `ca7aa41efad82f4944713a60dc496153276ccc94`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target declarado na modlist; não inferir categoria final. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-farmersdelight-diamond-knife.md](loot-entry-apothic-compats-farmersdelight-diamond-knife.md): `a1d87d8abaa7d44668b664b30c9ed41d5c12741d`.
- [loot-entry-apothic-compats-farmersdelight-iron-knife.md](loot-entry-apothic-compats-farmersdelight-iron-knife.md): `0f1331292b62e7d3110946e2006fe7716e1dbd16`.

Pendente leitura direta: nether/diamond_knife, nether/netherite_knife.

## Farmer's Delight 1.3.4 — affix loot (Nether restante)

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/farmersdelight/FarmersDelightAffixLootProvider.java) blob `ca7aa41efad82f4944713a60dc496153276ccc94`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target declarado na modlist; não inferir categoria final. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-farmersdelight-nether-diamond-knife.md](loot-entry-apothic-compats-farmersdelight-nether-diamond-knife.md): `586ba51e590c0188f8fcb06b2a2d98282c9ebf24`.
- [loot-entry-apothic-compats-farmersdelight-nether-netherite-knife.md](loot-entry-apothic-compats-farmersdelight-nether-netherite-knife.md): `f31c23f1314bfa20f4ca02dbeec241825eb3060e`.

## Mekanism Tools — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/mekanism/MekanismAffixLootProvider.java) blob `acdb22aab32cbdd1f26184fdce63eba007246674`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target não localizado por nome na modlist. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-mekanismtools-bronze-axe.md](loot-entry-apothic-compats-mekanismtools-bronze-axe.md): `023a1aed879c331f3cf9a1a013709bf300325155`.
- [loot-entry-apothic-compats-mekanismtools-bronze-boots.md](loot-entry-apothic-compats-mekanismtools-bronze-boots.md): `cfd273ddc6c04b31248b5039e68e57314b3cc7d0`.
- [loot-entry-apothic-compats-mekanismtools-bronze-chestplate.md](loot-entry-apothic-compats-mekanismtools-bronze-chestplate.md): `6ca693757ac1383280a81e0b42599d25c8b14d8f`.
- [loot-entry-apothic-compats-mekanismtools-bronze-helmet.md](loot-entry-apothic-compats-mekanismtools-bronze-helmet.md): `a6342ee22b1b7c1ccc7d7573df8088778dcbff37`.
- [loot-entry-apothic-compats-mekanismtools-bronze-leggings.md](loot-entry-apothic-compats-mekanismtools-bronze-leggings.md): `0104b29dde1474d74be4029fbc0f6cc2a83bd026`.
- [loot-entry-apothic-compats-mekanismtools-bronze-paxel.md](loot-entry-apothic-compats-mekanismtools-bronze-paxel.md): `e90edf418161093bcdfb829448b2a6d9ee37f6e9`.
- [loot-entry-apothic-compats-mekanismtools-bronze-pickaxe.md](loot-entry-apothic-compats-mekanismtools-bronze-pickaxe.md): `0d944fc0d6b96ca83c6bc133133664c91f232ac0`.
- [loot-entry-apothic-compats-mekanismtools-bronze-shield.md](loot-entry-apothic-compats-mekanismtools-bronze-shield.md): `9c37b8a01c6f5cd052a705af0f037b975c4efc69`.
- [loot-entry-apothic-compats-mekanismtools-bronze-shovel.md](loot-entry-apothic-compats-mekanismtools-bronze-shovel.md): `07cf24f27c083d4625630f3e5ac3db9110a8eb8e`.
- [loot-entry-apothic-compats-mekanismtools-bronze-sword.md](loot-entry-apothic-compats-mekanismtools-bronze-sword.md): `37eb1f449399e8c802c0cb005a53c4d3750eab24`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-axe.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-axe.md): `8aaa7f790838b3797735397c3e6f7d1f078e5fea`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-boots.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-boots.md): `0450b29aebdedb5a72214cd91f82be28dfb0c69b`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-chestplate.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-chestplate.md): `c6649e708283137d579b1c6693d1092f6ed5c154`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-helmet.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-helmet.md): `d8315ee412c03d82f2db13b9a94e5203c1df636f`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-leggings.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-leggings.md): `22cf209733703b44848712db0f350d445665a711`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-paxel.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-paxel.md): `07667a80d59c05176e538de37398b88bee02b482`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-pickaxe.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-pickaxe.md): `44cf68eb607a1c8e8e65462ca65241c5c2b532df`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-shield.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-shield.md): `dd08b91a73e350e616ffbe41dc9a59dd4e56acde`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-shovel.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-shovel.md): `2c178c6a6c0022c9557aa32b6766a30540b5e01a`.
- [loot-entry-apothic-compats-mekanismtools-lapis-lazuli-sword.md](loot-entry-apothic-compats-mekanismtools-lapis-lazuli-sword.md): `1bfad170b0ff5d579b280271bfcd2e24c19adaa9`.
- [loot-entry-apothic-compats-mekanismtools-osmium-axe.md](loot-entry-apothic-compats-mekanismtools-osmium-axe.md): `70d403d24d356ffa53c4ff69414371a3f02ee33f`.
- [loot-entry-apothic-compats-mekanismtools-osmium-boots.md](loot-entry-apothic-compats-mekanismtools-osmium-boots.md): `9f5e55c411dbe300a24b63737d4ced29ae15592d`.
- [loot-entry-apothic-compats-mekanismtools-osmium-chestplate.md](loot-entry-apothic-compats-mekanismtools-osmium-chestplate.md): `4906e119fad5f04d0255d1cc8dee2e26dca249af`.
- [loot-entry-apothic-compats-mekanismtools-osmium-helmet.md](loot-entry-apothic-compats-mekanismtools-osmium-helmet.md): `a13237a79ad17e751f4ac9607f91152978c4d8f6`.
- [loot-entry-apothic-compats-mekanismtools-osmium-hoe.md](loot-entry-apothic-compats-mekanismtools-osmium-hoe.md): `6c1a37b24798bc4e327db0ee8dc42977683ffed9`.
- [loot-entry-apothic-compats-mekanismtools-osmium-leggings.md](loot-entry-apothic-compats-mekanismtools-osmium-leggings.md): `c67b729ee2a4b3563b08997551ec62f6dadfdf95`.
- [loot-entry-apothic-compats-mekanismtools-osmium-paxel.md](loot-entry-apothic-compats-mekanismtools-osmium-paxel.md): `dd0c619a63ee14851665fad339831015942cf869`.
- [loot-entry-apothic-compats-mekanismtools-osmium-pickaxe.md](loot-entry-apothic-compats-mekanismtools-osmium-pickaxe.md): `55e0af6f3e5b9221b269c1946b6409a902f9f3b9`.
- [loot-entry-apothic-compats-mekanismtools-osmium-shield.md](loot-entry-apothic-compats-mekanismtools-osmium-shield.md): `99a4add93a63096b13c83e2da13d1d47b16a1f34`.
- [loot-entry-apothic-compats-mekanismtools-osmium-shovel.md](loot-entry-apothic-compats-mekanismtools-osmium-shovel.md): `0c539984eb629a4fca06c964d195fd05b0f50d75`.
- [loot-entry-apothic-compats-mekanismtools-osmium-sword.md](loot-entry-apothic-compats-mekanismtools-osmium-sword.md): `4e78091e2b8a8056c62d77b65c5d4b5182f87ff3`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-axe.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-axe.md): `ba512296f4962d226fbff0be4ed5df6343dcaa8f`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-boots.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-boots.md): `716ff7bb3a53167e6fb355362fa8a303d8814703`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-chestplate.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-chestplate.md): `00b9c6974cd0733eb3993b250535c4e66ae4027c`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-helmet.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-helmet.md): `5c3323e8bc32808c4f9d400082ca0998f040a59d`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-leggings.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-leggings.md): `f966325810e7cdb6f9bcaaab3a725a2ec79c9f34`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-paxel.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-paxel.md): `5b61656bd20a752818d190fcac4c692e6ee678f2`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-pickaxe.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-pickaxe.md): `1fb3068d83aa7e7df188ebed7a41fb067a3f4bfb`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-shield.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-shield.md): `84905b37dc84b675a0fdcfc970b20ffcfab5b56e`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-shovel.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-shovel.md): `f6484beca15f693811da00f8067701ed346eb4b2`.
- [loot-entry-apothic-compats-mekanismtools-refined-glowstone-sword.md](loot-entry-apothic-compats-mekanismtools-refined-glowstone-sword.md): `28b2211f376a392c9fb645b0910a39f8087b9c1d`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-axe.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-axe.md): `dc4849478787e2e191f9d7313060883e1c2479f6`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-boots.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-boots.md): `87207bfb96476917b5a71a199ba025b48982236f`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-chestplate.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-chestplate.md): `20786b9a30cb7f02644ee2ebc9a755e47856d39d`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-helmet.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-helmet.md): `f52b0f53d56423a84605e136882ace23d495edc8`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-hoe.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-hoe.md): `b938fe344ebbcdbe4b62fd7a6fa6edcc19d947a8`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-leggings.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-leggings.md): `602b11ab2ac9a476a15f67c3b00ce4c73c547035`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-paxel.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-paxel.md): `52d4c20e3ebfb8fabfce3a5a165c5e8811b43250`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-pickaxe.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-pickaxe.md): `e70382d53a1f0f303ee1fa0622e3f16de6541500`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-shield.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-shield.md): `3181e973fa2c18e3cbd2ebea109a896f20c5ee7e`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-shovel.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-shovel.md): `2cfcbdaec899d586c4e1c81d364815ec2485a636`.
- [loot-entry-apothic-compats-mekanismtools-refined-obsidian-sword.md](loot-entry-apothic-compats-mekanismtools-refined-obsidian-sword.md): `e047f0a2079453f4b8e5795e9515de3f7f6df7a7`.
- [loot-entry-apothic-compats-mekanismtools-steel-axe.md](loot-entry-apothic-compats-mekanismtools-steel-axe.md): `386f418e7a3195dd93a70fbf71fcf8f1150bb3c2`.
- [loot-entry-apothic-compats-mekanismtools-steel-boots.md](loot-entry-apothic-compats-mekanismtools-steel-boots.md): `fb9ff469cecde87487fb60de985b919de2d01967`.
- [loot-entry-apothic-compats-mekanismtools-steel-chestplate.md](loot-entry-apothic-compats-mekanismtools-steel-chestplate.md): `9acfa60a0b64d3d1dae6ffb4f4a6b42de588bc70`.
- [loot-entry-apothic-compats-mekanismtools-steel-helmet.md](loot-entry-apothic-compats-mekanismtools-steel-helmet.md): `c84cc8869b5facc53b22e3642b211f4577c6426e`.
- [loot-entry-apothic-compats-mekanismtools-steel-leggings.md](loot-entry-apothic-compats-mekanismtools-steel-leggings.md): `d6ecf9252d85d65d1043e26564944f7b696fb844`.
- [loot-entry-apothic-compats-mekanismtools-steel-paxel.md](loot-entry-apothic-compats-mekanismtools-steel-paxel.md): `8bfa1476677b086b928b3f24796c1fd0e6ad0786`.
- [loot-entry-apothic-compats-mekanismtools-steel-pickaxe.md](loot-entry-apothic-compats-mekanismtools-steel-pickaxe.md): `0b712a864bcd71a345585a64f55ada235574aade`.
- [loot-entry-apothic-compats-mekanismtools-steel-shield.md](loot-entry-apothic-compats-mekanismtools-steel-shield.md): `9f1ddf7ad6849eac899d097e787d5089a3bfa6a3`.
- [loot-entry-apothic-compats-mekanismtools-steel-shovel.md](loot-entry-apothic-compats-mekanismtools-steel-shovel.md): `8af51194275488d41e9bab37ebf2bfee04668449`.
- [loot-entry-apothic-compats-mekanismtools-steel-sword.md](loot-entry-apothic-compats-mekanismtools-steel-sword.md): `eb7842b71471bfde1725aca3339fdf32592e6b8a`.

## Bumblezone — affix loot

[Gerador](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/the_bumblezone/BumblezoneAffixLootProvider.java) blob `6c7911ac82baa7578f5fe3df8402f2fb0e1238d5`: generate/addEntry; candidatos de weights e constraints derivados da fonte. Target não localizado por nome na modlist. Reconstrução de JSON e verificação de SHA-1 Git conforme procedimento Aether.

- [loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-1.md](loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-1.md): `d08ef032b7ac2587e3551ceb5b8c62752f6c9801`.
- [loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-2.md](loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-2.md): `8853ba03db0856ce88f80be07928ea1c801c9668`.
- [loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-trans-1.md](loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-trans-1.md): `2b9bd9bf6787bc58f4def7ccf989920df790eaef`.
- [loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-trans-2.md](loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-trans-2.md): `f74181c560a8c887f9ee6ec310a6449d24f7626f`.
- [loot-entry-apothic-compats-the-bumblezone-carpenter-bee-boots-1.md](loot-entry-apothic-compats-the-bumblezone-carpenter-bee-boots-1.md): `0ea53ed423f6ba557b0dfc64be2899b6603e5fea`.
- [loot-entry-apothic-compats-the-bumblezone-carpenter-bee-boots-2.md](loot-entry-apothic-compats-the-bumblezone-carpenter-bee-boots-2.md): `f49ec2812090a01ea37a3490bcd085716e27d6ef`.
- [loot-entry-apothic-compats-the-bumblezone-honey-bee-leggings-1.md](loot-entry-apothic-compats-the-bumblezone-honey-bee-leggings-1.md): `ff2e430b389579fedacf3b87f7689974bd67a69e`.
- [loot-entry-apothic-compats-the-bumblezone-honey-bee-leggings-2.md](loot-entry-apothic-compats-the-bumblezone-honey-bee-leggings-2.md): `e2eabfdb05cab36db25d841ed47ee53452a1a8e8`.
- [loot-entry-apothic-compats-the-bumblezone-honey-crystal-shield.md](loot-entry-apothic-compats-the-bumblezone-honey-crystal-shield.md): `91c93679c4c795d020c5eb75d885a487a5cdd788`.
- [loot-entry-apothic-compats-the-bumblezone-stinger-spear.md](loot-entry-apothic-compats-the-bumblezone-stinger-spear.md): `fce4edb8ce14ee58b17cddc72caaeaba057660c4`.
- [loot-entry-apothic-compats-the-bumblezone-stingless-bee-helmet-1.md](loot-entry-apothic-compats-the-bumblezone-stingless-bee-helmet-1.md): `7f16cda92d57dd4d45d79ca5612095dd5e186ef4`.
- [loot-entry-apothic-compats-the-bumblezone-stingless-bee-helmet-2.md](loot-entry-apothic-compats-the-bumblezone-stingless-bee-helmet-2.md): `4499817d3727b6a7a8cac18057f333511ebabc3c`.

## Undergarden — affix loot

Gerador `undergarden/UndergardenAffixLootProvider.java`, blob `946b35e1d43c688f83d0bea1457d0b5ab8683915`, generate/addEntry; reconstrução por candidatos do gerador, hash Git confrontado com árvore. Gate undergarden; target não localizado por nome na modlist declarada.

- [loot-entry-apothic-compats-undergarden-ancient-chestplate.md](loot-entry-apothic-compats-undergarden-ancient-chestplate.md): `5c854229368dd8185af7dd2966a35f3e85e39b14`.
- [loot-entry-apothic-compats-undergarden-ancient-helmet.md](loot-entry-apothic-compats-undergarden-ancient-helmet.md): `2b82f3da0d4ef81a2502c67169322582ab8cf3f7`.
- [loot-entry-apothic-compats-undergarden-ancient-leggings.md](loot-entry-apothic-compats-undergarden-ancient-leggings.md): `17071ffc9340efdb32c9bd0564857d3f07be3c30`.
- [loot-entry-apothic-compats-undergarden-cloggrum-axe.md](loot-entry-apothic-compats-undergarden-cloggrum-axe.md): `3c4a97e99cdd35b3d2e13f9917b8002f5e04cc2a`.
- [loot-entry-apothic-compats-undergarden-cloggrum-battleaxe.md](loot-entry-apothic-compats-undergarden-cloggrum-battleaxe.md): `1b6393eeb8e8f7eccb8a654fd1557c20a767f68a`.
- [loot-entry-apothic-compats-undergarden-cloggrum-boots.md](loot-entry-apothic-compats-undergarden-cloggrum-boots.md): `b8c105106ba577ba9190d6ea3d1f017c6a640568`.
- [loot-entry-apothic-compats-undergarden-cloggrum-chestplate.md](loot-entry-apothic-compats-undergarden-cloggrum-chestplate.md): `bef55ab74287ffdec585d891e1d636232851eb09`.
- [loot-entry-apothic-compats-undergarden-cloggrum-helmet.md](loot-entry-apothic-compats-undergarden-cloggrum-helmet.md): `8c2495a9b4bc26f65ff3b2a81bbe6de3cd3cd6bb`.
- [loot-entry-apothic-compats-undergarden-cloggrum-leggings.md](loot-entry-apothic-compats-undergarden-cloggrum-leggings.md): `70cfcd6d33dd965653a94f77eeb9fdf4727911c8`.
- [loot-entry-apothic-compats-undergarden-cloggrum-pickaxe.md](loot-entry-apothic-compats-undergarden-cloggrum-pickaxe.md): `ddaa5c66f1a04c34b1f8a7e0a5a99f14987aa7da`.
- [loot-entry-apothic-compats-undergarden-cloggrum-shovel.md](loot-entry-apothic-compats-undergarden-cloggrum-shovel.md): `b21a61f5ad8172e58d71f017a11da5cfea5643af`.
- [loot-entry-apothic-compats-undergarden-cloggrum-sword.md](loot-entry-apothic-compats-undergarden-cloggrum-sword.md): `903e91f0776b9142c013549dcf61fac63a95c178`.
- [loot-entry-apothic-compats-undergarden-forgotten-axe.md](loot-entry-apothic-compats-undergarden-forgotten-axe.md): `34fd78e75c6ce286f9322e914f79658784f51463`.
- [loot-entry-apothic-compats-undergarden-forgotten-battleaxe.md](loot-entry-apothic-compats-undergarden-forgotten-battleaxe.md): `2f440bb072795f943430985cc0d04da8b79a3b2a`.
- [loot-entry-apothic-compats-undergarden-forgotten-pickaxe.md](loot-entry-apothic-compats-undergarden-forgotten-pickaxe.md): `480f2c4d6d29b25f1c637dd206767426ff1c8e2e`.
- [loot-entry-apothic-compats-undergarden-forgotten-shovel.md](loot-entry-apothic-compats-undergarden-forgotten-shovel.md): `7857d9435fbeb8b4e129bd22f56058152d75fc75`.
- [loot-entry-apothic-compats-undergarden-forgotten-sword.md](loot-entry-apothic-compats-undergarden-forgotten-sword.md): `74cd8063a890b4213fa301dcb2d5f2ff60ebc9db`.
- [loot-entry-apothic-compats-undergarden-froststeel-axe.md](loot-entry-apothic-compats-undergarden-froststeel-axe.md): `22f3b691736882f3da79760bc0ccec9a048c2990`.
- [loot-entry-apothic-compats-undergarden-froststeel-boots.md](loot-entry-apothic-compats-undergarden-froststeel-boots.md): `fa19266fb224640ae6ab7c853c5f87f6e8672ba6`.
- [loot-entry-apothic-compats-undergarden-froststeel-chestplate.md](loot-entry-apothic-compats-undergarden-froststeel-chestplate.md): `b3f4a463020fa1bda67f15e249e247f2d7029603`.
- [loot-entry-apothic-compats-undergarden-froststeel-helmet.md](loot-entry-apothic-compats-undergarden-froststeel-helmet.md): `b572e7daa4b1313bd6caedc2d831c6bb5c19e2fa`.
- [loot-entry-apothic-compats-undergarden-froststeel-leggings.md](loot-entry-apothic-compats-undergarden-froststeel-leggings.md): `9912fbcde6f5b7080fe7bd104db1d4dcc5a096ed`.
- [loot-entry-apothic-compats-undergarden-froststeel-pickaxe.md](loot-entry-apothic-compats-undergarden-froststeel-pickaxe.md): `4d935f5156f562a5bb15667463aed0192f01c3f2`.
- [loot-entry-apothic-compats-undergarden-froststeel-shovel.md](loot-entry-apothic-compats-undergarden-froststeel-shovel.md): `4b8d3f3008a43566f8449503aef0d6426ca5c915`.
- [loot-entry-apothic-compats-undergarden-froststeel-sword.md](loot-entry-apothic-compats-undergarden-froststeel-sword.md): `72e5393f03efbd4389293db78060fa46c1e9d6a4`.
- [loot-entry-apothic-compats-undergarden-utherium-axe.md](loot-entry-apothic-compats-undergarden-utherium-axe.md): `f4890823946e19d593267254d2ce34a5632f9ff4`.
- [loot-entry-apothic-compats-undergarden-utherium-boots.md](loot-entry-apothic-compats-undergarden-utherium-boots.md): `0d7c0d2ad2601bb6e1b9788c1f0510e54dbd4933`.
- [loot-entry-apothic-compats-undergarden-utherium-chestplate.md](loot-entry-apothic-compats-undergarden-utherium-chestplate.md): `4dc75e2249af928c88f956472503e722b7b4897d`.
- [loot-entry-apothic-compats-undergarden-utherium-helmet.md](loot-entry-apothic-compats-undergarden-utherium-helmet.md): `e6701b2fd8422113871eafa51f16437d8dec9bbc`.
- [loot-entry-apothic-compats-undergarden-utherium-hoe.md](loot-entry-apothic-compats-undergarden-utherium-hoe.md): `c43dbb88f0b757bc1255c62ae5e2881b6fc307ab`.
- [loot-entry-apothic-compats-undergarden-utherium-leggings.md](loot-entry-apothic-compats-undergarden-utherium-leggings.md): `80c11b7adb61cde6ec50f84907f459658e5b5d79`.
- [loot-entry-apothic-compats-undergarden-utherium-pickaxe.md](loot-entry-apothic-compats-undergarden-utherium-pickaxe.md): `a148b6ca4aced86b3db16ef76a6cef7bdeadc1ea`.
- [loot-entry-apothic-compats-undergarden-utherium-shovel.md](loot-entry-apothic-compats-undergarden-utherium-shovel.md): `3b6c913da3509bbf2ff78d99f045b4890f89bff6`.
- [loot-entry-apothic-compats-undergarden-utherium-sword.md](loot-entry-apothic-compats-undergarden-utherium-sword.md): `47a9717bc9962d198caad0a8f937ed9da48d7cc4`.

## Twilight — comparação integral concluída

46/46 pares verificados por reconstrução SHA-1 Git, em ambos os commits; cada objeto do host permanece com o mesmo ID, stack, weights, codec e gate. Única diferença é constraints.dimensions. [Ficha da regra de override](loot-entry-twilight-dimension-override.md) contém tabela de 46 pares e delimita consumidores. Uma regra semântica do addon, não 46 novos IDs. Não presumir prioridade efetiva do datapack. 397/397 recursos loot mapeados: 340 fichas próprias de perfis (351 menos 11 Curios), 11 Curios reutilizados, 46 overrides na ficha única. Cobertura de recursos não é certificação N2.
