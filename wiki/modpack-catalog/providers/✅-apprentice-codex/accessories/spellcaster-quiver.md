# Spellcaster Quiver

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Guarda flechas, muda a escolha da munição do arco e restaura comandos de movimento durante o uso.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `SPELLCASTER_QUIVER` → `apprenticecodex:spellcaster_quiver`. Encaixe declarado em `data/curios/tags/item/back.json` e `data/curios/tags/item/belt.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

`canEquip` rejeita outra aljava nos demais slots reais de Curios quando há inventário consultável. Admite uso de inventário por clique secundário. `ItemEntityPickupEvent.Pre` HIGH desvia a parte que couber nas aljavas equipadas se `Owner` está ausente ou corresponde ao jogador. Exige `ArrowItem` ou a tag `data/apprenticecodex/tags/item/spellcaster_quiver_storable.json`. O pacote inclui `anti_mana_arrow` e flechas normal, espectral e com efeito. O restante segue a coleta comum.

## Efeitos e parâmetros

Limite 512 unidades. Agrupa por item e componentes. Na retirada prioriza a menor entrada válida na aljava, primeira em empate, no máximo uma pilha normal manualmente ou uma unidade no uso. Acesso inclui equipadas e depois inventário e mão secundária. No cliente, equipada durante uso de `BowItem` ou postura de arco do `FocusStaffbow`, captura e restaura os impulsos lateral e frontal de `LocalPlayer.aiStep`. Não concede atributo permanente.

`BowItemSpellcasterQuiverMixin` intervém no uso e na liberação havendo munição compatível na aljava acessível. Prioriza projétil compatível na mão, flecha comum real, comum virtual com Infinity se suportada e, por fim, tipo especial mais abundante somando inventário e aljavas por item e patch de componentes, primeiro agregado em empate. Para um tipo escolhido busca a aljava antes das soltas.

Respeita `onArrowNock` e `onArrowLoose`, interrompe com duração negativa, ausência sem isenção ou potência `getPowerForTime` < 0,1. No servidor pede uma flecha de `createArrow` e `customArrow` na direção do jogador, velocidade inicial `3 × potência`, imprecisão 1, crítica a 1. Solicita um ponto de desgaste e inserção no mundo. Sem confirmação de inserção, o fluxo posterior consome uma unidade salvo modo de construção livre ou munição infinita e contabiliza uso. Sem mana ou cooldown próprio da aljava. Dano, colisão, alcance e efeitos seguem a flecha criada.

## Autoria, estado e rede

A pilha armazena `SpellcasterQuiver.Contents` em `CUSTOM_DATA` com `Stack` e `Count`. O jogador é o autor do lançamento. Gasto e estatística ficam fora do ramo exclusivo de servidor da criação, exigindo reconciliação do inventário. Restaurar entrada local não confirma deslocamento aceito pelo servidor.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [SpellcasterQuiver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellcasterquiver/SpellcasterQuiver.java) — `canEquip(SlotContext, ItemStack)` @0–38, `shouldIgnoreBowSlowdown(LivingEntity)` @0–45, `addToQuiver(ItemStack, ItemStack)` @0–132, `findRemovalCandidateEntry(List)` @0–88, `consumeAccessibleArrow(Player, Predicate)` @0–85, `readContents(ItemStack)` @0–217, `writeContents(ItemStack, List)` @0–152.
- [SpellcasterQuiverPickupEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellcasterquiver/SpellcasterQuiverPickupEvent.java) — `onEntityItemPickup(ItemEntityPickupEvent$Pre)` @0–107.
- [SpellcasterQuiverBowAmmoResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellcasterquiver/SpellcasterQuiverBowAmmoResolver.java) — `resolveBowAmmo(Player, ItemStack)` @0–144, `resolveBestCountAmmoType(Player, Predicate)` @0–144, `resolveSpecificAmmoSource(Player, Predicate)` @0–92.
- [BowItemSpellcasterQuiverMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/BowItemSpellcasterQuiverMixin.java) — `apprenticecodex$useSpellcasterQuiverAmmo(Level, Player, InteractionHand, CallbackInfoReturnable)` @0–103, `apprenticecodex$releaseSpellcasterQuiverAmmo(ItemStack, Level, LivingEntity, int, CallbackInfo)` @0–474.
- [LocalPlayerSpellcasterQuiverMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/LocalPlayerSpellcasterQuiverMixin.java) — `apprenticecodex$restoreBowDrawInput(CallbackInfo)` @0–35.

## Interoperabilidade e validação

Os eventos de arco existem e a seleção é um callsite específico. Uma perk de prioridade afetaria tanto a prévia quanto a liberação. Mastery deve usar só o lançamento aceito, separado da retirada e de previsões do cliente. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, comparar empate com flechas especiais, Infinity, aljava só no inventário, rejeição de spawn e movimento em servidor dedicado.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
