# Life Fruit Tier 2

**✅ Contrato técnico estático — Alshanex 5.1; consumo e receita stock.**

## Identidade e proveniência

`alshanex_familiars:life_fruit_tier_2`, factory `ItemRegistry.lambda$static$34()Lnet/minecraft/world/item/Item;` @registro 1006, class SHA-256 `4d61d8304015270a67dcc555a2a41c291bf2fc15ba7a6652da9aa684672127e9`, code SHA-256 `9dc4055cc2bb02c70349a8055fa8e6e7d00b04c7c666bb89c2f8b8d9f1482439`. Stack 64, raridade RARE, componente FamiliarsLib FAMILIAR_CONSUMABLE com tipo HEALTH e tier 2 (@22–44). Minecraft 1.21.1, NeoForge, Java 21; publisher pinado no [selo do altar](../EXACT-5.1-RITUAL-ALTAR.json). A modlist declara 5.1; identidade física instalada não verificada.

## Ativação, condições e parâmetros

Fluxo comum `AbstractSpellCastingPet.mobInteract` verifica dono (incluindo rota de familiar alojado) e delega ao `FamiliarConsumableIntegration.handleConsumableInteraction`. O consumidor verifica componente, acumulado e tier; consulta getMaxUsableTier, exige C abaixo do limite e condições nativas, grava C'=min(C+bonus(tier),limit(tier)), atualiza dados, reaplica modificadores, então shrink(1). Efeito: MAX_HEALTH ADD_MULTIPLIED_BASE com valor C'/100; no ramo HEALTH, após reaplicação, @269–272 solicita setHealth(getMaxHealth()). Bônus stock deste tier = 25; limite acumulado = 100. Assim, C'=min(C+25,100) quando aceito; C≥100 é rejeitado antes de consumir. [Enum e fluxo exatos](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Sem cast ativo, AOE ou projétil; alvo é familiar elegível, não jogador. O valor acumulado é persistido no componente de progressão do familiar; não atribuir o bônus a uma magia independente.

## Aquisição e consumidores

- `data/alshanex_familiars/recipe/health_consumable_conversion.json`, SHA-256 `b13638c38fd452bdea00a3b8a7c6e58c6249b90746645144396eae43189a13e9`; declaração {"type":"minecraft:crafting_shapeless","category":"misc","ingredients":[{"item":"alshanex_familiars:life_gem"}],"result":{"id":"alshanex_familiars:life_fruit_tier_2"}}.
- `data/alshanex_familiars/recipe/health_tier_2.json`, SHA-256 `51a70129ac8afd50b782f5bb1a78644b3e5b6cbc022555ff4ae0c8bd971f5290`; declaração {"type":"minecraft:crafting_shaped","category":"misc","key":{"#":{"item":"minecraft:gold_ingot"},"X":{"item":"alshanex_familiars:life_fruit_tier_1"}},"pattern":["###","#X#","###"],"result":{"count":1,"id":"alshanex_familiars:life_fruit_tier_2"}}.
- `data/alshanex_familiars/recipe/health_tier_2_alt.json`, SHA-256 `8aca48e8b2e4df8ffabc05a233e325f9e792b61b06e803f246f19a7ba173e891`; declaração {"type":"minecraft:crafting_shapeless","category":"misc","ingredients":[{"item":"minecraft:golden_apple"},{"item":"irons_spellbooks:arcane_essence"}],"result":{"id":"alshanex_familiars:life_fruit_tier_2"}}.

Receitas stock de crafting vanilla; não há dependência de shrinking para esta aquisição. A aplicação remove/reinstala modificadores permanentes e salva dados por UUID (ver [contrato comum](../EXACT-5.1-RITUAL-ALTAR.md)). Não confundir craft com consumo nem atribuir Mastery por alteração de estado.

## Validação e pendências

`FamiliarConsumableIntegration.handleConsumableInteraction(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/item/ItemStack;)Lnet/minecraft/world/InteractionResult;` code SHA-256 `faa494619e3c1fdf179430b183fc3dcef1b1f9043bbc020cfc2298e98e597e01`; @222–247 novo total, @253 update, @259 modifiers, @269–272 ramo HEALTH, @277 shrink. `FamiliarConsumableSystem.applyAttributeModifiers(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/alshanex/familiarslib/util/consumables/FamiliarConsumableSystem$ConsumableData;)V` code SHA-256 `8ed6958f3ca25e657bf0f206754f467cb94a61ab384c872189464df61752a20d`. [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. [Replay 47682325633](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success: enum e parâmetros fechados. Contrato de consumo e aquisição stock comprovados; sem inferir sucesso físico. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
