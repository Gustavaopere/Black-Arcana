# Plunder

**Encantamento** · `apprenticecodex:plunder` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.plunder` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Faz o melhor nível de Plunder nas mãos participar dos cálculos de Looting ao resolver saques.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/plunder.json` usa `#apprenticecodex:plunder_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/plunder_enchantable.json` abrange 12 ID(s) de `apprenticecodex` após resolver referências locais.

- `iron_spellcaster_gun`, `copper_spellcaster_gun`, `gold_spellcaster_gun`, `diamond_spellcaster_gun`, `malignant_spellcaster_gun`, `wooden_wand`, `focus_staffbow`
- `smashcast_scepter`, `multipurpose_staffrifle`, `fullauto_rapidcast_spellrifle`, `chargecast_catalystbook`, `elemental_bow`

Nível normal `L = 1…3`, peso 2, custo de bigorna declarado 2. A janela de seleção vai de `15 + 9 × (L − 1)` a `65 + 9 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Sem grupo de exclusão próprio.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`, `non_treasure`, `on_random_loot`, `tradeable`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.PLUNDER` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

Em `mixins.apprenticecodex.json`, `mixin.EnchantedChancePlunderMixin` atua em `LootItemRandomChanceWithEnchantedBonusCondition.test(LootContext)` e `mixin.EnchantedCountIncreasePlunderMixin` em `EnchantedCountIncreaseFunction.run`. Ambas as intervenções por `ModifyExpressionValue` atuam na leitura de parâmetro e na consulta de nível. Só há substituição para o holder de `minecraft:looting`. Resolução no contexto do saque, sem exigir evento de cast.

## Cálculo, consumidores e resultado

`enchantment.PlunderLootingEvent.resolvePlunderPlayer` procura Player em `DAMAGE_SOURCE.getEntity()`. Se faltar, tenta `THIS_ENTITY` viva com `getKillCredit()` de Player. Para esse jogador, `getActivePlunderLevel(ItemStack)` (23) exige pilha não vazia de um `PlunderTarget`. `getApplicablePlunderLevel` (14) usa `P = max(mão principal, secundária)`. Não soma as mãos nem corta níveis forçados em III.

`resolveLootingAttacker(Object, Holder, LootContext)` preserva o agressor original quando é LivingEntity. Caso contrário pode fornecer o jogador resolvido se P > 0. Separadamente, `applyLootingLevel(int, Holder, LootContext)` (28) devolve `max(nível original, P)` se houver jogador, ou conserva a entrada. Os dois mixins chamam os auxiliares no offset 6 dos respectivos métodos. A tabela e a função vanilla ainda determinam probabilidade, sorteio, limite e quantidade. A ação não garante item adicional.

## Estado e autoria

Atribuição ao jogador resolvido no instante do saque. Trocar a pilha após lançar uma magia pode alterar o resultado. Sem inferência nova de dono de invocação, alteração persistente de Looting ou pacote próprio. N/A para mana, geometria, cargas e recarga, pois a intervenção é local ao cálculo de saque.

## Interoperabilidade e Mastery

Os mixins são intervenções internas existentes, sem API pública específica de Plunder. Uma perk poderia limitar P antes de `applyLootingLevel`. Para Mastery usar uma morte atribuída ou saque confirmado por contexto, evitando repetir por entrada, condição e função. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [PlunderLootingEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/PlunderLootingEvent.java) · [EnchantedChancePlunderMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EnchantedChancePlunderMixin.java) · [EnchantedCountIncreasePlunderMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EnchantedCountIncreasePlunderMixin.java) · [PlunderLootGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/loot/PlunderLootGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.enchantment.PlunderLootingEvent` · SHA-256 da classe `f785168219f14e9e5fa2dd52e001b94443a6eae0221035d4c61cbca5b7c1a338`. SHA-256 do JSON `6633d4da8a0c24bb0da59f6b7f436b7f09c4405e195ade2708a8cb5dcf23dca5`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, testar jogador direto, crédito indireto, ausência de jogador e Looting superior a P em ambas as operações.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
