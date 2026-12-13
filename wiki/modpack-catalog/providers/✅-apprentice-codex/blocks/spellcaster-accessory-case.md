# Spellcaster's Accessory Case

**`apprenticecodex:spellcaster_accessory_case`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.spellcaster_accessory_case`). Interpretação funcional em português — guarda acessórios e oferece transferência para os slots de Curios a partir da mão, inventário ou bloco colocado.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/spellcaster_accessory_case.json` produz 1 por operação. Padrão ` S /ACA/GMG` com A = `irons_spellbooks:arcane_ingot`, C = `#c:chests`, G = `minecraft:gold_ingot`, M = `irons_spellbooks:mithril_ingot`, S = `irons_spellbooks:mithril_scrap`.

`SpellcasterAccessoryCase` é um BlockItem unitário resistente ao fogo. O uso normal em qualquer mão abre para ServerPlayer com a posição selecionada ou mão secundária. Uso secundário no ar falha e sobre bloco delega colocação. Clique secundário com cursor vazio no inventário agenda tarefa que exige jogador vivo, conectado, mesmo menu, mesma instância no slot e cursor ainda vazio. `ClientOpenSpellcasterAccessoryCasePacket` só aceita pedido de jogador criativo, conferindo posição (0–35 ou 40) e item. Um estojo colocado abre com ou sem item na mão.

### Acesso e transferência

O menu requer jogador vivo e a mesma pilha na origem portátil no servidor. Bloqueia retirar ou preencher esse slot e SWAP com a origem. No mundo requer mesma entidade de bloco e bloco correto a distância quadrática ≤64 do centro. Não há vínculo exclusivo de proprietário.

- São 27 slots (3 × 9). `accepts` rejeita vazio, outro estojo e qualquer pilha sem slot retornado por `CuriosApi.getItemStackSlots(stack, wearer)` (Curios #211, 9.6.1+1.21.1). A validação vale no menu também para o bloco. O handler interno do bloco por si só veta vazio e estojo, sem consultar o portador.
- Para V slots de Curios visíveis, o painel requer V > 0 e `ceil(V/8)` colunas dentro do máximo (padrão 5, zero ilimitado). `ClientConfigureSpellcasterAccessoryCaseMenuPacket` exige valor não negativo e ID do menu ativo. O shift-click do jogador envia ao estojo. Do estojo tenta Curios com painel visível, senão inventário. Dos Curios visíveis tenta estojo e depois inventário em ordem reversa. Se não mover, retorna vazio. Clonagem de CurioSlot com materiais infinitos e cursor vazio consulta a extensão do slot.
- Guardar não ativa por si só o efeito de equipar. O êxito final em slot de equipamento depende das regras de Curios e do item.

### Estado

`CaseInventory` grava alterações no `CUSTOM_DATA` da pilha sob `apprenticecodex:spellcaster_accessory_case_inventory`, com Size forçado a 27 e lista Items por Slot. O menu transmite se a fonte é posição de bloco ou índice de inventário. `setPlacedBy` copia uma unidade para `SpellcasterAccessoryCaseBlockEntity`. A entidade grava `CaseStack`, adia leitura se faltar nível e sincroniza seu conteúdo à pilha. Na quebra pelo jogador, `takeCaseStack` marca `collected` em memória e limpa as posições. Entrega primeiro na mão principal vazia, depois inventário ou drop. `copyCaseStackForDrop` evita segunda entrega enquanto marcado. A marca não persiste no reload.

Dano, alvo vivo, nível de magia, mana, recarga, duração de status e projétil próprios são N/A nesta operação de inventário.

## Interoperabilidade

Curios fornece a API de slots. Uma perk de capacidade afetaria simultaneamente o handler portátil, o bloco e a disposição do menu. Não conceder Mastery por movimentar ou clonar pilhas. Só uma ação aceita do acessório equipado poderia constituir nova raiz. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [SpellcasterAccessoryCase](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellcasteraccessorycase/SpellcasterAccessoryCase.java) · `accepts(ItemStack, LivingEntity)` · 21 → `getItemStackSlots`.
- [SpellcasterAccessoryCaseMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellcasteraccessorycase/SpellcasterAccessoryCaseMenu.java) · `stillValid(Player)` · 89 → `getBlockEntity`, 162 → `distanceToSqr`.
- [SpellcasterAccessoryCaseMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellcasteraccessorycase/SpellcasterAccessoryCaseMenu.java) · `quickMoveStack(Player, int)` · 81 → `moveItemStackTo`, 95 → `moveItemStackTo`, 134 → `moveItemStackTo`, 158 → `moveItemStackTo`, 172 → `moveItemStackTo`.
- [SpellcasterAccessoryCaseBlock](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spellcasteraccessorycase/SpellcasterAccessoryCaseBlock.java) · `playerWillDestroy(Level, BlockPos, BlockState, Player)` · 33 → `takeCaseStack`, 36 → `giveToPlayerOrDrop`.

Cenários em `SpellcasterAccessoryCaseGameTests` e `AccessoryCaseInventoryClickGameTests`. Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Testar dois usuários, quebra durante acesso, origem na segunda mão, cursor ocupado, ocultação do painel e reinício.
