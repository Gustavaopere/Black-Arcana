# Magic Power Tier 1

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:magic_power_tier_1`, factory `ItemRegistry.lambda$static$36()Lnet/minecraft/world/item/Item;` @registro 1040, class SHA-256 `4d61d8304015270a67dcc555a2a41c291bf2fc15ba7a6652da9aa684672127e9`, code SHA-256 `d1da8bb56e98eb713d19bb17e77d682bb8aa5b56d7c248aecc2a1a4bee887b0d`. Stack 64, raridade COMMON, componente FamiliarsLib FAMILIAR_CONSUMABLE com tipo SPELL_POWER e tier 1 (@22–44). Minecraft 1.21.1, NeoForge, Java 21; publisher pinado no [selo do altar](../EXACT-5.1-RITUAL-ALTAR.json). A modlist declara 5.1; identidade física instalada não verificada.

## Ativação, condições e parâmetros

Fluxo comum `AbstractSpellCastingPet.mobInteract` verifica dono (incluindo rota de familiar alojado) e delega ao `FamiliarConsumableIntegration.handleConsumableInteraction`. O consumidor verifica componente, acumulado e tier; consulta getMaxUsableTier, exige C abaixo do limite e condições nativas, grava C'=min(C+bonus(tier),limit(tier)), atualiza dados, reaplica modificadores, então shrink(1). Efeito: SPELL_POWER ADD_MULTIPLIED_BASE com valor C'/100. Bônus stock deste tier = 3; limite acumulado = 15. Assim, C'=min(C+3,15) quando aceito; C≥15 é rejeitado antes de consumir. [Enum e fluxo exatos](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Sem cast ativo, AOE ou projétil; alvo é familiar elegível, não jogador. O valor acumulado é persistido no componente de progressão do familiar; não atribuir o bônus a uma magia independente.

## Aquisição e consumidores

Nenhuma receita não ritual com esta saída no replay. O loot table `data/alshanex_familiars/loot_table/entities/additional_power_essence.json` declara uma rolagem, killed_by_player e chance 0,50 sem Looting ou 0,55+0,05×(L−1) para L≥1; o vínculo do modificador aos tipos de alvo ainda não foi demonstrado. [Prova](../EXACT-5.1-CONSUMABLE-PARAMETERS.md).

A aplicação remove/reinstala modificadores permanentes e salva dados por UUID (ver [contrato comum](../EXACT-5.1-RITUAL-ALTAR.md)). Não confundir craft com consumo nem atribuir Mastery por alteração de estado.

## Validação e pendências

`FamiliarConsumableIntegration.handleConsumableInteraction(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/item/ItemStack;)Lnet/minecraft/world/InteractionResult;` code SHA-256 `faa494619e3c1fdf179430b183fc3dcef1b1f9043bbc020cfc2298e98e597e01`; @222–247 novo total, @253 update, @259 modifiers, @269–272 ramo HEALTH, @277 shrink. `FamiliarConsumableSystem.applyAttributeModifiers(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Lnet/alshanex/familiarslib/util/consumables/FamiliarConsumableSystem$ConsumableData;)V` code SHA-256 `8ed6958f3ca25e657bf0f206754f467cb94a61ab384c872189464df61752a20d`. [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. [Replay 47682325633](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success: enum e parâmetros fechados. Pendente vínculo do loot modifier e alvo. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Fechamento estático — replay 47685863463

`data/alshanex_familiars/loot_modifiers/entity_loot/additional_power_essence.json` SHA-256 `2c14afcd5e5b179a3182f1625a61a4413247ffa54c6bb93f51067c9f11797108` vincula insert aos loot tables de apothecarist, archevoker, cryomancer, cultist, ice_spider, necromancer, priest e pyromancer, namespace irons_spellbooks; consta na lista global. A rolagem killed_by_player e chance com Looting descritas referem-se a esses IDs de tabela, não a todo mob mágico. Consumo de uma unidade no ramo nativo aceito. [Vínculos stock](../EXACT-5.1-LOOT-BINDINGS.md).

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098) success. Contrato estático stock; não garante resultado físico. `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `provider_universe_closed=false`.
