# Ender Grimoire

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:ender_grimoire` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.ender_grimoire`. **Interpretação funcional** — Livro de acesso à coleção pessoal de magias vinculada ao jogador.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

O uso abre `EnderGrimoireInscriptionMenu` no servidor. Equipar via uso é desabilitado. O menu retorna verdadeiro em `stillValid` sem rever a mão. Selecionar um índice válido e acionar o botão −2 com pergaminho de Iron's posta `InscribeSpellEvent`. Só inscreve após passar o evento, com posição vazia e magia não vazia na posição 0 do pergaminho. `editSpellContainer` só efetiva no servidor se o editor aceitar a alteração.

## Efeitos, custos e parâmetros

A coleção padrão possui 15 posições, índices 0–14. Inserção bem-sucedida gasta um pergaminho e conserva o nível, sem travar a magia. Se `canRemove`, o resultado é pergaminho com a mesma magia e nível. A retirada chama `removeSpellAtIndex`. O slot Curios de livro concede +200 MAX_MANA (ADD_VALUE). `EnderGrimoireSpellSelectionEvents.onSpellSelection` em HIGHEST enumera as magias ativas contiguamente a partir de 0 quando o livro está equipado. Edição e seleção têm custo de mana, alvo ofensivo e recarga N/A. Cada magia escolhida segue o contrato de Iron's.

## Autoria, estado e sincronização

`initializeSpellContainer` é vazio. O anexo `apprenticecodex:ender_grimoire_spellbook` do jogador usa `EnderGrimoireSpellbookData.save/load` e `SpellContainer.CODEC` na chave spell_container, restaurando o padrão se ausente ou sem resultado decodificável. `CapabilityEvents.onPlayerClone` copia o anexo. `SyncEnderGrimoireSpellbookPacket` atualiza o dono após edição, login, respawn e troca dimensional. A edição também recalcula o bônus da veste Element Maiden.

## Interoperabilidade

Uma perk de capacidade em `createDefaultContainer` exigiria compatibilidade com coleções já salvas e índices do menu. Mastery por cast confirmado do jogador, sem crédito por listar, retirar ou sincronizar. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/endergrimoire/EnderGrimoire.java) · `registry.ItemRegistry.<clinit>` BCI 1735–1746 para `ENDER_GRIMOIRE`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.curios.endergrimoire.EnderGrimoire` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `EnderGrimoire` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–45
- `EnderGrimoire` · `Multimap<Holder<Attribute>, AttributeModifier> getAttributeModifiers(SlotContext, ResourceLocation, ItemStack)` · BCI 0–109
- `EnderGrimoireInscriptionMenu` · `void doInscription()` · BCI 0–113
- `EnderGrimoireInscriptionMenu` · `boolean editSpellContainer(Predicate<ISpellContainerMutable>)` · BCI 0–48
- `EnderGrimoireSpellbookData` · `void load(CompoundTag)` · BCI 0–59

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar duas cópias para o mesmo jogador, troca entre jogadores, cancelamento de inscrição, clone e troca dimensional.
