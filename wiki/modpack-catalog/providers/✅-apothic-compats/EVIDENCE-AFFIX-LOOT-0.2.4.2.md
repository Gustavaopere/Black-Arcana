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
