# Crystal Berry

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:crystal_berry`, ItemRegistry.<clinit> @534–545, holder BLUEBERRY; factory lambda$static$23 @537. Stack 64, RARE, Item genérico com FoodRegistry.BLUEBERRY da FamiliarsLib. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md). Identidade física instalada não verificada.

## Comportamento e aquisição

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098) success. Factory `net/alshanex/alshanex_familiars/registry/ItemRegistry.lambda$static$23()Lnet/minecraft/world/item/Item;`, class SHA-256 `4d61d8304015270a67dcc555a2a41c291bf2fc15ba7a6652da9aa684672127e9`, code SHA-256 `326c3763e7929aa218587f1e46831caed7dc812206ebcd54b74d439894e7b627`: @11–19 stack/raridade; @22–25 food; @28 construtor Item. O modificador stock `data/alshanex_familiars/loot_modifiers/entity_loot/items_from_sniffing.json` SHA-256 `f93230f619db48376bcea2bb0128f35de54d0839da8b42cd14cde88354bff0d6` integra a tabela minecraft:gameplay/sniffer_digging, chance 0,1, lista unitária crystal_berry; [consumidor e registro global](../EXACT-5.1-LOOT-BINDINGS.md).

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items) descreve a alimentação de familiar para obter Memory Fragment. A cadeia específica de interação, alvo, custo, chance/cooldown, alimentação humana e FoodProperties.BLUEBERRY ainda não está selada no publisher 5.1. Não inferir sucesso, consumo, efeito de alimento ou recompensa da factory. A identidade independente merece ficha, não nova magia. [Consumidor de Memory Fragment](memory-fragment.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Uso independente como template de smithing — replay 47708945519

Os quatro recursos stock `data/alshanex_familiars/recipe/familiar_{boots,chestplate,helmet,leggings}.json` usam Crystal Berry como template de `minecraft:smithing_transform`, peça Wizard correspondente de Iron's como base e `irons_spellbooks:arcane_essence` como addition. Cada saída é uma peça Familiologist, count 1. A saída da chestplate declara adicionalmente spell_container de um slot com `mustEquip=true` e `spellWheel=true`. Hashes SHA-256 dos recursos: boots `dadbd0903e514e059239a07f410edf45e82ef288203e7c93aa64f1eb2d47dfd1`; chestplate `a5fa2dab2b48ca57efd50fb1a77b7226f0e0b83c6cfa05eb960cbfc1c94b3657`; helmet `2f4a97c4967bd601e39d3886511d40767506be58298b2670d1fb9bb59fb8c18b`; leggings `cc01cefafc056bc022b9b240e066ab047100265a5ed571d610df507e4f91c4c8`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). Links: [boots](familiar-boots.md), [chestplate](familiar-chestplate.md), [helmet](familiar-helmet.md), [leggings](familiar-leggings.md). A prova de receita não fecha o consumidor de alimentação; contrato permanece parcial.

## Alimento e interação por tag — replay 47891099803

`FoodRegistry.<clinit>()V` da FamiliarsLib: class SHA-256 `279f93d31e061399964fc03eb15868a88190bb88b5d49b1c714e1e40c0d6b790`, code SHA-256 `f527b512a629a9c6d3bcfdb749aeb552efca19481b6cbaaa446d33f16bc9a181`: nutrition(2), saturationModifier(0.2f), fast(), build, BLUEBERRY. `AbstractSpellCastingPet.mobInteract(Player,InteractionHand)InteractionResult` (`3cd6bfacdca443920480297d3d693d23483a6f959810b001ff9e19a60ad3edf7`) @283–310 lado servidor e owner UUID igual; após integração de consumíveis retornar PASS, @369 consulta ModTags.BERRY, @380 shrink(1), @386 resolve FRAGMENTS via registry.getTag e Optional.map/or/map/orElse(EMPTY), @459 cria ItemEntity na posição do pet e @462 solicita addFreshEntity (boolean descartado). @467–482 heal(4) se HP abaixo do máximo, EAT e sidedSuccess. ModTags.<clinit> @45/53 BERRY = familiarslib:crystal_berry, @65/73 FRAGMENTS = familiarslib:fragments. A sonda ainda precisa selar os recursos de tag e as lambdas $3,$4,$5 (seleção/fallback/stack), não assumir recompensa invariável. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135).
