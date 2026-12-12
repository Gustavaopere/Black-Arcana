# Warden Tendril e modificador de loot

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

`Ench` registra o serializer `apothic_enchanting:warden_tendril`. O JSON de loot modifier não contém condições externas e é incluído no registro global NeoForge do JAR. `WardenLootModifier.doApply` exige ID da tabela consultada `minecraft:entities/warden`.

O handler adiciona uma stack com **um** `apothic_enchanting:warden_tendril`. Se `nextFloat() ≤ 0,10 + 0,10 × Looting`, incrementa a mesma stack para **dois**. `Looting` é o nível efetivo consultado na ferramenta do contexto. Quando `LootContextParams.TOOL` falta, o método usa `ItemStack.EMPTY`. Não há clamp explícito do limiar e o handler preserva a lista de drops que recebeu. O alvo é o resultado da tabela, sem seleção por raio, novo dano, cooldown ou cobrança de recurso.

O Tendril é insumo de progressão das prateleiras. Uma integração de perks distingue alteração do loot, crédito de kill e o evento de nível de encantamento; o modificador usa contexto de tabela e ferramenta e não cria autoria adicional. A ordem com outras tabelas/modificadores e eventos em jogo segue pendente de QA. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [WardenLootModifier](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/WardenLootModifier.java)
