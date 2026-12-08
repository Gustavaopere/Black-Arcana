# Armor Plate Tier 3

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:armor_plate_tier_3`, factory `ItemRegistry.lambda$static$32()Lnet/minecraft/world/item/Item;` @registro 972, class SHA-256 `4d61d8304015270a67dcc555a2a41c291bf2fc15ba7a6652da9aa684672127e9`, code SHA-256 `1eb5b1317ebd0245a2755bcb9dfc7bc7f6c78ef7a26f39cc3768c61458d0a374`. Stack 64, raridade EPIC, componente FamiliarsLib FAMILIAR_CONSUMABLE com tipo ARMOR e tier 3 (@22–44). Minecraft 1.21.1, NeoForge, Java 21; publisher pinado no [selo do altar](../EXACT-5.1-RITUAL-ALTAR.json). A modlist declara 5.1; identidade física instalada não verificada.

## Ativação, condições e parâmetros

Fluxo comum `AbstractSpellCastingPet.mobInteract` verifica dono (incluindo rota de familiar alojado) e delega ao `FamiliarConsumableIntegration.handleConsumableInteraction`. O consumidor verifica componente, acumulado e tier; consulta getMaxUsableTier, exige C abaixo do limite e condições nativas, grava C'=min(C+bonus(tier),limit(tier)), atualiza dados, reaplica modificadores, então shrink(1). Efeito: ARMOR ADD_VALUE com valor C'. Bônus stock deste tier = 4; limite acumulado = 20. Assim, C'=min(C+4,20) quando aceito; C≥20 é rejeitado antes de consumir. [Enum e fluxo exatos](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Sem cast ativo, AOE ou projétil; alvo é familiar elegível, não jogador. O valor acumulado é persistido no componente de progressão do familiar; não atribuir o bônus a uma magia independente.

## Aquisição e consumidores

- `data/alshanex_familiars/recipe/shrinking/armor_consumable_conversion.json`, SHA-256 `159016cc3fae23cff765075c05dce6d3f930d811d73dd38e40e2c7e8420c358f`; declaração {"type":"familiarslib:shrinking_recipe","input":{"item":"alshanex_familiars:rusty_helmet"},"result":{"id":"alshanex_familiars:armor_plate_tier_3","count":1}}.
- `data/alshanex_familiars/recipe/shrinking/armor_plate_tier_3.json`, SHA-256 `fe45d3c79b23b3ba2957cc1186378194858e3943ff96e5fea4d19e868e805e1a`; declaração {"type":"familiarslib:shrinking_recipe","input":{"item":"minecraft:netherite_scrap"},"result":{"id":"alshanex_familiars:armor_plate_tier_3","count":1}}.

O consumidor de shrinking da FamiliarsLib está localizado no complemento abaixo; a estação é uma dependência, não o efeito do item. A aplicação remove/reinstala modificadores permanentes e salva dados por UUID (ver [contrato comum](../EXACT-5.1-RITUAL-ALTAR.md)). Não confundir craft com consumo nem atribuir Mastery por alteração de estado.

## Validação e pendências

`FamiliarConsumableIntegration.handleConsumableInteraction(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/item/ItemStack;)Lnet/minecraft/world/InteractionResult;` code SHA-256 `faa494619e3c1fdf179430b183fc3dcef1b1f9043bbc020cfc2298e98e597e01`; @222–247 novo total, @253 update, @259 modifiers, @269–272 ramo HEALTH, @277 shrink. `FamiliarConsumableSystem.applyAttributeModifiers(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/alshanex/familiarslib/util/consumables/FamiliarConsumableSystem$ConsumableData;)V` code SHA-256 `8ed6958f3ca25e657bf0f206754f467cb94a61ab384c872189464df61752a20d`. [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. [Replay 47682325633](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success: enum e parâmetros fechados. Consumo e aquisição stock fechados no escopo deste item; tempo exato da estação permanece escopo de dependência. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Complemento de aquisição — FamiliarsLib 2.1

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. `ShrinkingStationBlockEntity.updateShrinkableState` code SHA-256 `69ec047aa4f26b70ddd82656e2e412efeace02b2308069ff94e1704ccfcb2c02`: entrada não vazia/saída vazia, seleção de receita de maior prioridade e reset do contador. `FixedShrinkingRecipe.matches` code SHA-256 `05e708bb3d0f1922a75a87046ca8ff4e6cc8b18bf776119d92e4648873fe5cb5`: testa ingrediente e rejeita componentes de consumo iguais quando ambos presentes. `ShrinkingStationBlockEntity.completeShrink` code SHA-256 `9e164eb40c2435b3f389a062d3e5e8e4eea3898fa0519225c8d728a0b96cd977`: resultado não vazio no slot 1, shrink(1) do slot 0, atualização do estado e dirty flag. Fonte oficial corroborativa [tick da estação](https://github.com/Alshanex/FamiliarsLib/blob/6b237b5f56797f1910503f95297e97eac1388cc7/src/main/java/net/alshanex/familiarslib/block/entity/ShrinkingStationBlockEntity.java#L267-L314) declara 100 ticks; não promover esse tempo a bytecode comprovado sem replay do método. O contrato deste item cobre o consumo, efeitos, custo unitário e aquisição stock; o ciclo temporal da estação compartilhada pertence à FamiliarsLib e não é parâmetro da aplicação deste consumível. Não há certificação de hook mutador ou QA física.
