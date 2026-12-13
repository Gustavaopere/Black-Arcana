# Wooden Wand

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:wooden_wand` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.wooden_wand`. **Interpretação funcional** — Conjura a magia inscrita na varinha e solicita desgaste ao registrar a recarga.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

[Apprentice Desk](../blocks/apprentice-desk.md) produz a inscrição. `getImbuedSpell` requer contêiner com magia real no índice 0. Ausência retorna PASS. O cliente consome a interação, o servidor solicita `attemptInitiateCast` com `getLevelFor`, SWORD, recarga habilitada e a mão usada. Em Iron's Spells 3.16.4, `AbstractSpell.attemptInitiateCast` (BCI 39–164) submete a solicitação no servidor a `canBeCastedBy`, condições da magia e `SpellPreCastEvent`. O êxito inicia a conjuração. Em `castSpell` (55–225), `SpellOnCastEvent` fornece custo e nível. Com fonte que consome mana, fora de recast e respeitada a opção de criativo, o saldo vira `max(0, saldo − custo)` antes de `onCast`. A recarga depende da flag de execução, recast e opção de criativo. Alvo, dano, área e duração finais pertencem à magia executada.

## Efeitos, custos e parâmetros

Durabilidade 59, encantabilidade 15. Duração declarada de uso 7200 ticks, com `Utils.releaseUsingHelper` ao soltar. Essa duração não determina castTime. Aceita reparo por Arcane Essence de Iron’s e a política de reparo herdada. Encantamentos aceitos pela sonda de elytra, Wisdom ou Plunder. `WoodenWandDurabilityEvent.onSpellCooldownAdded` exige Post de fonte SWORD com ServerPlayer, item de cast WoodenWand e mesma magia no índice 0. Chama `hurtAndBreak(1)` no slot decidido pela identidade da mão secundária, principal nos demais casos. A alteração líquida é do mecanismo de durabilidade. Dano e projétil próprios da varinha são N/A.

## Autoria, estado e sincronização

A magia vem do componente do item. O jogador é conjurador e dono do saldo. O servidor usa a referência de `getPlayerCastingItem` e o inventário replica desgaste e quebra. Um cast sem adição de recarga não passa por esse consumo. Nenhum contador independente por vítima.

## Interoperabilidade

Uma perk de durabilidade precisa distinguir pedido de perda aceita, recast e reparo. Usar o Post como observação de recarga e deduplicar Mastery por cast. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/magicitem/WoodenWand.java) · `registry.ItemRegistry.<clinit>` BCI 2143–2154 para `WOODEN_WAND`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.magicitem.WoodenWand` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `WoodenWand` · `SpellData getImbuedSpell(ItemStack)` · BCI 0–64
- `WoodenWand` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–109
- `WoodenWand` · `void releaseUsing(ItemStack, Level, LivingEntity, int)` · BCI 0–20
- `WoodenWandDurabilityEvent` · `void onSpellCooldownAdded(SpellCooldownAddedEvent$Post)` · BCI 0–106

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar segunda mão, varinha vazia, última unidade de durabilidade e recarga cancelada.
