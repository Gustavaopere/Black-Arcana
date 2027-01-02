# Ars Polymorphia - resolução de crafting (1.0.4)

Status: EXACT 1.0.4 PHYSICAL/SOURCE-PINNED / RUNTIME QA FAIL-CLOSED

Fonte exata: Vonr/Ars-Polymorphia@97c0838b5a89645cc60217e8e15e85dfefc75a2c (tag 1.0.4). Artefato físico: ars_polymorphia-1.0.4.jar SHA1 a846a4945c0a0b4cecf171f7d1b352d8a69f43c5.

## Superfície

Adapter entre Ars Nouveau CraftingLecternTile/terminal e Polymorph recipe selection. Sem spells/glyphs/rituais/itens/blocos/efeitos próprios.

## Fluxo server-side (CraftingLecternTileMixin)

- Hook: @Inject HEAD cancellable em CraftingLecternTile.onCraftingMatrixChanged(UUID).
- Condições: só age quando RecipeManager é o manager vanilla e existe player por UUID.
- Lógica: obtém crafting matrix do lectern (container player-scoped), pede receitas de crafting ao recipe manager, filtra resultados vazios, consulta seleção Polymorph (PlayerRecipeData), preserva seleção válida, senão usa primeiro resultado; monta RecipePair list e envia SPacketRecipesList/SPacketPlayerRecipeSync via Polymorph; define `te.currentRecipe` e craftingResultSlot.set(currentRecipe.value().getResultItem(level.registryAccess())); se lista vazia limpa slot/receita; cancela original.

## Payload provider-owned (reset)

- ars_polymorphia:reset_crafting_result (play-to-server, unit codec, protocol v1).
- Handler (server): requer ServerPlayer com CraftingTerminalMenu; resolve receita válida via PolymorphApi.common().getRecipeManager().getPlayerRecipe(...) contra matriz atual; no-op se ausente/inválida; seleciona receita no Polymorph, chama invokeOnCraftingMatrixChanged, atualiza currentRecipe, broadcastChanges().

## Contrato de autoridade

- Seleção final é re-resolvida server-side contra matriz atual. Cliente não envia ItemStack/recipe id arbitrário.
- Estado de conflito pertence à infraestrutura Polymorph; terminal pertence ao Ars Nouveau; este mod só adapta.
- Black Arcana: não duplicar resolver/estado; não confiar em GUI/payload como settlement; observar apenas outcome provider-owned se algum dia houver hook de progressão (não implementado).

## Limites/NÃO VERIFICADO

- Compatibilidade runtime real no host atual: **NÃO VERIFICADO / NÃO PRESUMIDA**. O range Minecraft declarado `[1.21,1.21.1)` exclui 1.21.1 (host 1.21.1), portanto não há compatibilidade MC presumida; demais deps/modloader e mixins `required=true` não comprovam runtime.
- Isolamento multiplayer (2 jogadores, mesmo lectern): NÃO VERIFICADO.
- Persistência reload/reconnect da seleção: NÃO VERIFICADO.
- Comportamento com polymorph_plus coexistindo: NÃO VERIFICADO (dep declarada é polymorph).
