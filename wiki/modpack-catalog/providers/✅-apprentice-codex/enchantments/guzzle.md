# Guzzle

**Encantamento** · `apprenticecodex:guzzle` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.guzzle` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Encurta o tempo para terminar uma bebida do frasco.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/guzzle.json` usa `#apprenticecodex:drinkable_flask_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/drinkable_flask_enchantable.json` abrange 1 ID(s) de `apprenticecodex` após resolver referências locais.

- `spellcasters_flask`

Nível normal `L = 1…5`, peso 5, custo de bigorna declarado 1. A janela de seleção vai de `5 + 11 × (L − 1)` a `25 + 11 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Sem grupo de exclusão próprio.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.GUZZLE` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

Em `item.flask.AbstractPotionFlaskItem`, a encantabilidade é 10. `supportsEnchantment` aceita o resultado herdado ou o conjunto próprio, e `isBookEnchantable` exige permissão da superclasse e suporte a todas as chaves do livro. `SpellcastersFlask` acrescenta Guzzle às três opções comuns. A capacidade disponível e os efeitos são consultados na pilha usada.

Em `SpellcastersFlask.use` ou `onItemUseFirst`, beber exige dose disponível e efeitos extraíveis. A interação com caldeirão tem precedência e Alchemy Brewer recebe PASS após o tratamento comum. `finishUsingItem(ItemStack, Level, LivingEntity)` revalida os efeitos. Sem efeitos retorna a pilha. Com efeitos, no servidor, tenta aplicar cada um ao próprio consumidor e então diminui as doses mesmo se um efeito for recusado. Efeito instantâneo chama `applyInstantenousEffect` com intensidade 1, os demais passam por `addEffect`. O fluxo também aciona o critério de consumo para ServerPlayer, estatística de uso para Player e evento DRINK.

## Cálculo, consumidores e resultado

Em `SpellcastersFlask.getDrinkDurationMultiplier` (7–20) e `getUseDuration(ItemStack, LivingEntity)` (9–12), o tempo é `max(1, round(32 × max(0,1, 1 − 0,1 × min(L, 9))))` ticks em float. Níveis 0 a V dão 32, 29, 26, 22, 19 e 16 ticks. A partir de IX forçado, são 3 ticks. Interromper antes do término não passa pelo débito de `finishUsingItem`. N/A para mana, alcance e projéteis, pois altera somente o uso pessoal. `recipe.smithing.AlchemistsFlaskSmithingRecipe.removeGuzzleEnchantment` exclui a chave do frasco convertido.

## Estado e autoria

O conteúdo pertence à pilha em `DataComponents.CUSTOM_DATA` → `SpellcastersFlask` (`StoredItem`, `StoredDoses`, `ParticlesSuppressed`). Uma utilização ordinária custa uma dose. Para poções vanilla fora do tipo preferido, são duas, limitadas pelo saldo. A de beber prefere a poção comum e a do alquimista prefere splash ou lingering. A leitura exige saldo positivo, inclusive quando a cobrança prevista é dupla. Não há contador por jogador, pacote próprio do encantamento ou recarga autônoma.

## Interoperabilidade e Mastery

A API de uso de item consulta a duração. A redução por nível seria candidata a perk, com risco de encurtar a janela de interrupção. Mastery só no término com consumo, uma vez por uso. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [AbstractPotionFlaskItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/AbstractPotionFlaskItem.java) · [SpellcastersFlask](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/SpellcastersFlask.java) · [AlchemistsFlask](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/AlchemistsFlask.java) · [AlchemistsFlaskSmithingRecipe](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/recipe/smithing/AlchemistsFlaskSmithingRecipe.java) · [FlaskAndGuidebookGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/flask/FlaskAndGuidebookGameTests.java) · [EnchantmentAnvilGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/application/EnchantmentAnvilGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.flask.AbstractPotionFlaskItem` · SHA-256 da classe `b2750c8d705625797430aeb7905c3d9756c90f2e8d0c9d3f42d2834d2d774ff9`. SHA-256 do JSON `df9fd3a4b60c3245daf0a03e059d3d2f3493bf129fd8d9c692a240404f92dde9`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, interromper no penúltimo tick, concluir no limite IX e conferir a conversão na ferraria.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
