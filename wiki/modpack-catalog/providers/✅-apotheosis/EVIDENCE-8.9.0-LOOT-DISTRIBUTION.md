# Evidência — distribuição de loot 8.9.0

## Escopo e revisão

Quatro raízes semânticas adicionais: conversão de loot existente, injeção de equipamento, injeção de gemas em tabelas e recompensa de gemas por morte (dois modificadores associados, um contrato). Recorte 231→235; 3 novos certificados estáticos e uma ficha parcial por dependência do predicado vanilla. Não duplicar os sigilos de aprimoramento/reforja, as raridades/gemas/afixos ou o dispatcher code_hook. Não é universo integral. Prova por fonte release 7dd7cec26830074f1745529eb8f1f533092733d0 e identidade física prévia [8.9.0](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md); modlist publicada e dossiê #030 indicam 8.8.0. Nenhum novo javap ou QA. Os 96 recursos de affix_loot_entries do inventário físico são parâmetros/pools de equipamentos, não 96 novas habilidades; a enumeração e eventuais efeitos independentes ainda devem ser triados.

## Contexto, filtros e ordem

A lista stock NeoForge declara replace=false e ordem affix_conversion, affix_loot_injection, gem_loot_injection, gem_entity_drops, gem_entity_drops_from_real_players, affix_hook. Não garante a mesma ordem relativa a datapacks de terceiros. ContextualLootModifier exige GenContext.forLoot: busca Player em THIS_ENTITY, ATTACKING_ENTITY, DIRECT_ATTACKING_ENTITY e LAST_DAMAGE_PLAYER, nessa ordem, retorna null sem jogador. Contexto usa RNG e luck do LootContext, tier do jogador, dimensão do nível de loot, bioma na posição do jogador e stages de compat. Não equivale a testar apenas atacante real. LootPatternMatcher compara namespace opcional e regex integral do path. As chances são comparadas por nextFloat() <= chance. O code_hook é consumidor dos contratos de afixos/gemas, não novo efeito: TOOL tem precedência sobre DIRECT_ATTACKING_ENTITY.getWeaponItem(); gemas primeiro, afixos depois, sem exigir GenContext nessa classe. Não executar novamente a partir de perk.

TieredWeights: peso efetivo max(0, weight + Math.round(luck * quality)); codec weight 0..65536, quality -16..16 default zero. Constraints: conjuntos não vazios de tiers e dimensões devem conter contexto; biomas não vazios devem conter holder; stages não vazio exige ao menos um stage em comum. Registry global sem candidato positivo retorna null; método com Set explícito resolve holders vinculados, usa pool vazio como registry inteiro e fallback uniforme se não houver peso positivo. Distinções das rotas diretas em cada ficha. PurityWeightsRegistry lê apenas apotheosis:weights, substitui pesos na recarga; se ausente usa cracked com peso 1 e outros 0. Purity.random com pool restrito de peso zero pode retornar uniformemente outro grau; não generalizar fallback cracked a todos os pools.

## Pesos stock de pureza

Cada célula é peso/quality; quality omitida = 0. Ordem cracked, chipped, flawed, normal, flawless, perfect.

| Tier | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---:|---:|---:|---:|---:|---:|
| Haven | 550/0 | 410/2.5 | 40/5 | 0/0 | 0/0 | 0/0 |
| Frontier | 230/0 | 540/0 | 180/2.5 | 50/1 | 0/0 | 0/0 |
| Ascent | 20/0 | 250/0 | 560/2.5 | 160/5 | 10/1 | 0/0 |
| Summit | 0/0 | 80/0 | 310/2.5 | 580/5 | 20/5 | 10/0 |
| Pinnacle | 0/0 | 0/0 | 100/0 | 330/0 | 470/0 | 100/5 |

## Reprodução

Fixar a revisão upstream acima, executar git show <revision>:<path> e git rev-parse <revision>:<path> para os membros abaixo; conferir blob SHA-1 e o comportamento, não confundir hash Git com hash binário de classe. Dados sob src/generated/resources/data; classes sob src/main/java/dev/shadowsoffire/apotheosis. Os hashes foram retornados pela consulta GitHub dos arquivos exatos.

| Caminho relativo | Blob SHA-1 |
|---|---|
| [loot/modifiers/AffixConvertLootModifier.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixConvertLootModifier.java) | ecbf1597b7957caf3f160e2f48884b384bda8971 |
| [loot/modifiers/AffixLootModifier.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixLootModifier.java) | 2670b86a9b020759270e141d25cc0f414a6d57bc |
| [loot/modifiers/GemLootModifier.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/GemLootModifier.java) | b3b0324ea84f4131c84ee31284ede54a6e9b2056 |
| [loot/modifiers/AffixHookLootModifier.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixHookLootModifier.java) | 6bcbab229bb438363fed06108063e1fe0eaeff82 |
| [loot/modifiers/ContextualLootModifier.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/ContextualLootModifier.java) | 290a0f9fef3b346a59351d9bbb4e3b24e830ba73 |
| [tiers/GenContext.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/GenContext.java) | a0c86979a54a3ecc34ce4d36b02b2049f618e103 |
| [util/LootPatternMatcher.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/util/LootPatternMatcher.java) | d3db0d6fbd86531814da5f61adcc43c00e6cd207 |
| [tiers/TieredWeights.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/TieredWeights.java) | 9338fd8efda0d341ab5106a0f2d9e977bf76dd51 |
| [tiers/TieredDynamicRegistry.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/TieredDynamicRegistry.java) | f5f9cbd8f0400c819de8dec3816c44030baa6983 |
| [tiers/Constraints.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/Constraints.java) | 22d0486896e56713f42a827d6bf2fb55a3b87edf |
| [loot/LootController.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/LootController.java) | 21587136a1725c66677d76e3b3906acaeaa43379 |
| [loot/LootRule.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/LootRule.java) | 78e3aeb19daaaf2f1ba8984244f9d06e5032a2b9 |
| [loot/LootCategory.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/LootCategory.java) | ad198894e7937b776f5cb21f4724fef94f4073f9 |
| [loot/LootRarity.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/LootRarity.java) | 390a466a946215d6b115c6ebd779d8fdc6900264 |
| [loot/AffixLootEntry.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/AffixLootEntry.java) | d86f9530a42305a2214873fec8647b8cd2ca1e2a |
| [loot/AffixLootRegistry.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/AffixLootRegistry.java) | bcfdf70b5d19386636a515387ccd4c93bbd15413 |
| [socket/gem/GemRegistry.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemRegistry.java) | 64304aef0441df2cd00265103249d42a2ca79c73 |
| [socket/gem/Gem.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Gem.java) | f547648e25f5ee2bdbde09c14fe1b75d774e20cd |
| [socket/gem/GemItem.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemItem.java) | 57d5ad9deb1a7b1291214ebd7d4126d67700fa9b |
| [socket/gem/Purity.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Purity.java) | 94e3d70a02117c0786cc137096ae950e42e6440c |
| [socket/gem/PurityWeightsRegistry.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/PurityWeightsRegistry.java) | 4057cbed7c2a14639d435f2f89d1e85e41295a0d |
| [loot/conditions/KilledByRealPlayerCondition.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/loot/conditions/KilledByRealPlayerCondition.java) | d47df48f80a170e455919d051425342c158c39f5 |
| [advancements/predicates/MonsterPredicate.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/advancements/predicates/MonsterPredicate.java) | 2e09ebee121e7852507ca0d607507b02dfe7f76e |
| [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) | 8d769dc50cccffe83e668564c94b743c0dbbdd35 |
| [apotheosis/loot_modifiers/affix_conversion.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/loot_modifiers/affix_conversion.json) | 3a72ef5095ec33d292aa30e224115183aa391849 |
| [apotheosis/loot_modifiers/affix_hook.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/loot_modifiers/affix_hook.json) | 8447d8275dc4fe8012332cb2bcbf51e45c81509e |
| [apotheosis/loot_modifiers/affix_loot_injection.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/loot_modifiers/affix_loot_injection.json) | 1a553334536e7006c2b9789903ac2647a1273e18 |
| [apotheosis/loot_modifiers/gem_entity_drops.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/loot_modifiers/gem_entity_drops.json) | b249b7a5dce4f9cde3d10e1063757fc289e13cb3 |
| [apotheosis/loot_modifiers/gem_entity_drops_from_real_players.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/loot_modifiers/gem_entity_drops_from_real_players.json) | 1e14941230ae8ec88d8b766c25716de68edc03a6 |
| [apotheosis/loot_modifiers/gem_loot_injection.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/loot_modifiers/gem_loot_injection.json) | 3f8da0f4011d8224614a18fe3b671b613d097a69 |
| [apotheosis/purity_weights/weights.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/purity_weights/weights.json) | cdd9b84e7a4049de72f4c6d254f3c8688d1fe668 |
| [neoforge/loot_modifiers/global_loot_modifiers.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/neoforge/loot_modifiers/global_loot_modifiers.json) | b8c7855ed0bb342228a1fff38a84e9dde201c487 |

## Próximas fronteiras

Fechar condição minecraft:killed_by_player exata do host; triagem de loot pool types e loot function reforge_item (registrados, não confundir com cliques de mesas), pool de 96 affix_loot_entries e eventuais rotas independentes de invocação. Não presumir equivalência de versão ou configs/datapacks ativos. NO_MUTATION, fail-closed, NOT_VERIFIED, NOT_TESTED.
