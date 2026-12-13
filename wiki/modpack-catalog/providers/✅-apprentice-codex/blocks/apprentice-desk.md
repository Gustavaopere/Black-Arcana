# Apprentice Desk

**`apprenticecodex:apprentice_desk`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.apprentice_desk`). Interpretação funcional em português — produz varinhas com uma magia selecionada pela escola e pela raridade da tinta. Também serve como posto de trabalho.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/apprentice_desk.json` produz 1 por operação. Padrão `CAC/SSS/F F` com A = `irons_spellbooks:arcane_essence`, C = `minecraft:copper_ingot`, F = `#minecraft:wooden_fences`, S = `#minecraft:wooden_slabs`.

`PoiTypeRegistry` associa os estados da mesa ao POI `apprenticecodex:apprentice_desk` (um posto, alcance válido 1) da profissão Errand Mage. `ApprenticeDesk.useWithoutItem` sinaliza sucesso local. O servidor abre `ApprenticeDeskMenu` salvo se `ApprenticeDeskServerConfig.disableNonJobSiteFeatures` estiver ativo (padrão falso). Nesse caso informa o bloqueio e preserva a função de posto.

- Slot 0 aceita uma tinta válida. `apprenticecodex:crude_ink` (Crude Ink) é comum, de uso único, empilhável até 16 fora do slot. `recipe/crude_ink.json` combina sem ordem poção de água verificada por componente, lápis-lazúli, redstone, duas bagas luminosas e bolsa de tinta para uma unidade.
- Slot 1 exige `#apprenticecodex:wand_base` (stick em `data/apprenticecodex/tags/item/wand_base.json`). Slot 2 aceita um foco de escola de Iron's ou um pergaminho de Iron's com magia no índice 0. O primeiro fornece o conjunto de escolas de `SchoolRegistry.getSchoolsFromFocus`, o segundo fornece a escola da magia.
- `refreshAvailableSpells` filtra as magias habilitadas de Iron's por `allowCrafting`, escola e ID ausente de `spellCraftBlacklist` (vazia, `enableSpellCraftBlacklist` falso). Ordena por raridade mínima, ID da escola e nome exibido. O botão pede um índice válido com todos os insumos. `clickMenuButton` exige `MIN_RARITY ≤ raridade da tinta` e `canBeCraftedBy(player)`. Ao mudar entradas o menu tenta preservar a magia por identidade. A remontagem da prévia verifica de novo entradas, índice e raridade, sem repetir a permissão do botão.
- O slot 3 prevê uma `apprenticecodex:wooden_wand` com `ISpellContainer` de uma posição, magia em 0 com nível `getMinLevelForRarity(raridade da tinta)`. O nível do pergaminho não entra no cálculo. `onTake` chama `onCraftedBy`, gasta uma carga de tinta, remove uma base, preserva o foco e recalcula. O som é limitado a um por tempo de jogo do menu.

### Saldo e autoria

As tintas oficiais de Iron's de comum até lendária têm respectivamente 5, 4, 3, 3 e 2 usos por padrão, configuráveis individualmente entre 1 e 1000000. Ao primeiro débito com capacidade maior que 1 surge `apprenticecodex:partially_used_ink` (Partially Used Ink) com saldo igual à capacidade menos um. `PartiallyUsedInkState` grava `CUSTOM_DATA.ApprenticeDeskInk` com `SourceInk` entre os cinco IDs oficiais e inteiros `0 < RemainingUses ≤ Capacity`. Dados inválidos impedem uso. Cada débito posterior preserva a capacidade gravada e diminui o saldo em um. Ao esgotar qualquer tinta volta garrafa vazia se `returnGlassBottleWhenInkDepleted` (padrão verdadeiro), senão o slot fica vazio.

A seleção sincroniza em DataSlot, com −1 para nenhuma. A lista depende de configuração, escola e ordem local dos nomes. O jogador da retirada é o artesão. Ao fechar, o menu descarta a prévia e devolve os insumos por `clearContainer`. A mesa não guarda um conjurador. Magia e saldo viajam nas pilhas.

Dano, alvo vivo, nível de magia, mana, recarga, duração de status e projétil próprios são N/A nesta operação de inventário.

## Interoperabilidade

`ISpellContainer` é a API de armazenamento. A raridade e o saldo convergem em `setupResultSlot` e `consumeInk`. Uma perk de economia teria de preservar saldos existentes e a devolução do frasco. Para Mastery, deduplicar por retirada válida do jogador e separar a fabricação do cast posterior. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [ApprenticeDesk](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/apprenticedesk/ApprenticeDesk.java) · `useWithoutItem(BlockState, Level, BlockPos, Player, BlockHitResult)` · 11 → `apprenticeDeskDisableNonJobSiteFeatures`, 46 → `openMenu`.
- [ApprenticeDeskMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/apprenticedesk/ApprenticeDeskMenu.java) · `clickMenuButton(Player, int)` · 33 → `canInkCraft`, 41 → `canBeCraftedBy`, 58 → `setupResultSlot`.
- [ApprenticeDeskMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/apprenticedesk/ApprenticeDeskMenu.java) · `setupResultSlot()` · 60 → `getMinLevelForRarity`, 102 → `addSpellAtIndex`.
- [ApprenticeDeskMenu$5](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/apprenticedesk/ApprenticeDeskMenu.java) · `onTake(Player, ItemStack)` · 10 → `onCraftedBy`, 17 → `consumeInk`, 28 → `remove`.

Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Testar foco multiescola, idioma cliente/servidor, alteração de permissão, capacidade 1, saldo adulterado, shift-click e reconexão.
