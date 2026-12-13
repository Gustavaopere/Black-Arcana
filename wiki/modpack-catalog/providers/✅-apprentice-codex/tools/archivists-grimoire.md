# Archivist's Grimoire

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:archivists_grimoire` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.archivists_grimoire`. **Interpretação funcional** — Grimório que apresenta à seleção de magias uma página do próprio arquivo de pergaminhos.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

O uso abre `ArchivistsGrimoireMenu` no servidor para a mão informada e não equipa via uso. Requer jogador vivo com um livro desse tipo na mão. Só permite inserir `irons_spellbooks:scroll` em casas desbloqueadas e permite retirar de casas legadas. Equipado no slot Curios de livro, `ArchivistsGrimoireSpellSelectionEvents.onSpellSelection` (HIGHEST) adiciona até nove opções com índice visível 0–8. Uma casa sem magia não gera opção. Escolher página não lança magia.

## Efeitos, custos e parâmetros

No slot de livro, +200 MAX_MANA por ADD_VALUE. A grade física tem 6 linhas de 9. `ArchivistsGrimoireServerConfig` limita `initialRows` (1) e `maxRows` (6) a 1–6. Linhas habilitadas = `max(1, min(max(inicial, máximo), inicial + melhorias))` com melhorias não negativas. `SpellcasterWorkbenchMenu.consumeGrimoireUpgradeInputs` gasta um livro, um catalisador e um material para gerar cópia com +1 melhoria abaixo do teto. Tags `archivists_grimoire_row_upgrade_catalysts` e `archivists_grimoire_row_upgrade_materials` incluem respectivamente lesser_spell_slot_upgrade e mithril_weave de Iron's.

Serial = `9 × linha + coluna`. Lê o slot 0 do pergaminho. `TranscendenceHelper.resolveScrollSpellLevel` acrescenta 1 ao nível para Transcendence positivo sem alterar o original. Exibir ou ler não consome o pergaminho. Dano, custo, alvo e recarga da seleção são N/A até o cast de Iron's.

## Autoria, estado e sincronização

`ScrollInventory` fixa 54 posições, remove itens alheios ao carregar e salva por alteração em `CUSTOM_DATA` com chaves `apprenticecodex:archivists_grimoire_{inventory,selected_row,upgrade_count}`. Linha padrão 0 em módulo positivo. Se vazia, procura a primeira ocupada habilitada. Com a roda aberta, rolagem para cima busca a anterior e para baixo a próxima com pergaminho, ciclicamente. Cliente antecipa a seleção. `ClientChangeArchivistsGrimoireRowPacket.handle` reduz o delta a sinal, ignora zero e recalcula no livro equipado do remetente, atualizando os bônus Element Maiden. Mudança de Curio dispara `EquipmentChangedPacket`.

## Interoperabilidade

Uma perk de nível em `getResolvedVisibleSpell` teria de preservar o nível original e evitar somar Transcendence duas vezes. Mastery deve contar uma execução aceita pelo portador, sem crédito por mudança de linha. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/archivistsgrimoire/ArchivistsGrimoire.java) · `registry.ItemRegistry.<clinit>` BCI 1752–1763 para `ARCHIVISTS_GRIMOIRE`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.curios.archivistsgrimoire.ArchivistsGrimoire` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `ArchivistsGrimoire` · `SpellData getResolvedVisibleSpell(ItemStack, int, HolderLookup$Provider)` · BCI 0–10
- `ArchivistsGrimoire` · `SpellData getVisibleSpell(ItemStack, int, HolderLookup$Provider)` · BCI 0–112
- `ArchivistsGrimoire` · `int getUnlockedRowCount(ItemStack)` · BCI 0–22
- `ArchivistsGrimoire` · `boolean changeSelectedRowToPopulatedRow(ItemStack, int, HolderLookup$Provider)` · BCI 0–73

Confrontar `gametest/equipment/spellbook/ArchivistsGrimoireScenarios`. Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar limite abaixo do inicial, linhas vazias e legadas, troca de livro durante a rolagem e reconexão.
