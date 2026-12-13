# Storage Stabilizer

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:storage_stabilizer` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.storage_stabilizer`. **Interpretação funcional** — Permite escolher uma magia de armazenamento e abrir o Ender Chest pessoal por um atalho separado.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`use` sincroniza a posição de magia. Seleções 0 = Summon Ender Chest de Iron's, 1 = [Personal Shelf](../ender/personal-shelf.md), 2 = [Companion Trunk](../evocation/companion-trunk.md), todas de nível inicial 1. Se não houver magia válida retorna PASS. Caso contrário usa `getLevelFor`, SWORD, mão da interação e recarga habilitada. Em Iron's Spells 3.16.4, `AbstractSpell.attemptInitiateCast` (BCI 39–164) submete a solicitação no servidor a `canBeCastedBy`, condições da magia e `SpellPreCastEvent`. O êxito inicia a conjuração. Em `castSpell` (55–225), `SpellOnCastEvent` fornece custo e nível. Com fonte que consome mana, fora de recast e respeitada a opção de criativo, o saldo vira `max(0, saldo − custo)` antes de `onCast`. A recarga depende da flag de execução, recast e opção de criativo. Alvo, dano, área e duração finais pertencem à magia executada.

`overrideOtherStackedOnMe` trata o clique secundário com cursor vazio em slot do inventário próprio. A tarefa no servidor exige jogador vivo e conectado, mesmo menu e referência do stack no slot e cursor ainda vazio. Outra via, `ClientOpenStorageStabilizerEnderChestPacket.handle`, exige remetente criativo e revalida o tipo no índice 0–35 ou mão secundária.

## Efeitos, custos e parâmetros

`tryOpenEnderChest` lê `getManaCost(1)` de SummonEnderChestSpell. Em Iron's 3.16.4 a base é 25, por nível adicional 1, castTime 0 e cooldown padrão 5 s no cast normal. No atalho o custo é `int(25 × MANA_MULTIPLIER)`, sem recarga própria. Bloqueia saldo insuficiente e desconta até o piso zero antes de solicitar ChestMenu de três linhas. Criativo com cobrança desativada dispensa ambos. Abertura sem retorno verificado e sem restituição nesta rotina. Dano, área e alvo externo são N/A. Não há entidade de baú projetada pelo atalho.

## Autoria, estado e sincronização

`SelectedStorageSpellIndex` em CUSTOM_DATA no stack, leitura inválida assume 0. O tick repara ISpellContainer para uma posição travada, fora da roda, sem exigir equipar. O atalho atua sobre `player.getEnderChestInventory` independentemente da seleção. O servidor envia SyncManaPacket após o débito. Som local ao mundo não comprova abertura.

## Interoperabilidade

Uma perk de custo precisa distinguir `tryOpenEnderChest` dos eventos de Iron’s. Mastery pelo cast elegível uma vez, sem contar abertura ou som. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/magicitem/StorageStabilizer.java) · `registry.ItemRegistry.<clinit>` BCI 2313–2324 para `STORAGE_STABILIZER`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.magicitem.StorageStabilizer` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `StorageStabilizer` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–127
- `StorageStabilizer` · `boolean overrideOtherStackedOnMe(ItemStack, ItemStack, Slot, ClickAction, Player, SlotAccess)` · BCI 0–95
- `StorageStabilizer` · `SpellData getSpellDataAt(int)` · BCI 0–87
- `StorageStabilizer` · `void tryOpenEnderChest(ServerPlayer)` · BCI 0–200
- `StorageStabilizer` · `void openEnderChestFromInventorySlot(ServerPlayer, int)` · BCI 0–31

Iron’s em `io.redspace.ironsspellbooks.spells.ender.SummonEnderChestSpell`, construtor BCI 39–74 e `AbstractSpell.getManaCost` BCI 0–29. Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar slots alterados durante o clique, custo de criativo, menu recusado e três seleções.
