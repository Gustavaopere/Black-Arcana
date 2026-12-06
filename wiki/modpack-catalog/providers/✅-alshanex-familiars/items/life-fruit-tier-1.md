# Life Fruit Tier 1

**✅ Contrato técnico estático — Alshanex 5.1; consumo e receita stock.**

## Identidade e proveniência

`alshanex_familiars:life_fruit_tier_1`, factory `ItemRegistry.lambda$static$33()Lnet/minecraft/world/item/Item;` @registro 989, class SHA-256 `4d61d8304015270a67dcc555a2a41c291bf2fc15ba7a6652da9aa684672127e9`, code SHA-256 `252313a15edc9bc4d8cb4cc158bee62b3f87ca295cee25b4fde89f2ba4a4ce1c`. Stack 64, raridade COMMON, componente FamiliarsLib FAMILIAR_CONSUMABLE com tipo HEALTH e tier 1 (@22–44). Minecraft 1.21.1, NeoForge, Java 21; publisher pinado no [selo do altar](../EXACT-5.1-RITUAL-ALTAR.json). A modlist declara 5.1; identidade física instalada não verificada.

## Ativação, condições e parâmetros

Fluxo comum `AbstractSpellCastingPet.mobInteract` verifica dono (incluindo rota de familiar alojado) e delega ao `FamiliarConsumableIntegration.handleConsumableInteraction`. O consumidor verifica componente, acumulado e tier; consulta getMaxUsableTier, exige C abaixo do limite e condições nativas, grava C'=min(C+bonus(tier),limit(tier)), atualiza dados, reaplica modificadores, então shrink(1). Efeito: MAX_HEALTH ADD_MULTIPLIED_BASE com valor C'/100; no ramo HEALTH, após reaplicação, @269–272 solicita setHealth(getMaxHealth()). Bônus stock deste tier = 10; limite acumulado = 50. Assim, C'=min(C+10,50) quando aceito; C≥50 é rejeitado antes de consumir. [Enum e fluxo exatos](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Sem cast ativo, AOE ou projétil; alvo é familiar elegível, não jogador. O valor acumulado é persistido no componente de progressão do familiar; não atribuir o bônus a uma magia independente.

## Aquisição e consumidores

- `data/alshanex_familiars/recipe/health_tier_1.json`, SHA-256 `89371321d3ec8c6ef6c8a909b436a74421e8e7e0d08551eeb4521b76b2a933d2`; declaração {"type":"minecraft:crafting_shapeless","category":"misc","ingredients":[{"item":"minecraft:apple"},{"item":"irons_spellbooks:arcane_essence"}],"result":{"id":"alshanex_familiars:life_fruit_tier_1"}}.

Receitas stock de crafting vanilla; não há dependência de shrinking para esta aquisição. A aplicação remove/reinstala modificadores permanentes e salva dados por UUID (ver [contrato comum](../EXACT-5.1-RITUAL-ALTAR.md)). Não confundir craft com consumo nem atribuir Mastery por alteração de estado.

## Validação e pendências

`FamiliarConsumableIntegration.handleConsumableInteraction(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/item/ItemStack;)Lnet/minecraft/world/InteractionResult;` code SHA-256 `faa494619e3c1fdf179430b183fc3dcef1b1f9043bbc020cfc2298e98e597e01`; @222–247 novo total, @253 update, @259 modifiers, @269–272 ramo HEALTH, @277 shrink. `FamiliarConsumableSystem.applyAttributeModifiers(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/alshanex/familiarslib/util/consumables/FamiliarConsumableSystem$ConsumableData;)V` code SHA-256 `8ed6958f3ca25e657bf0f206754f467cb94a61ab384c872189464df61752a20d`. [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. [Replay 47682325633](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success: enum e parâmetros fechados. Contrato de consumo e aquisição stock comprovados; sem inferir sucesso físico. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
