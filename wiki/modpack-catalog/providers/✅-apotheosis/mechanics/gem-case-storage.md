# Gem Case Storage

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** Certificado estático de fonte pinada, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, sem nova equivalência binária. 8.8.0: materiais de upgrade em SimpleContainer temporário de seis slots por menu, devolvidos/limpos em removed; não persistem em upgrade_materials NBT nem acompanham o bloco. Aplicar a reconciliação ao final; a descrição 8.9.0 é histórica. [Reconciliação e consumidores](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

**✅ Contrato técnico estático — depósito, retirada e persistência de gemas.**

## Identidade e variantes

Apotheosis 8.9.0, Minecraft 1.21.1/NeoForge/Java 21; release `7dd7cec26830074f1745529eb8f1f533092733d0`, JAR físico previamente documentado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada indica 8.8.0; não presume equivalência de versão ou instalação atual. IDs `apotheosis:gem_case`, `apotheosis:ender_gem_case`; mesma classe GemCaseBlock, menu GEM_CASE e subclasses Basic/EnderGemCaseTile. Um contrato de armazenamento parametrizado por capacidade; não dois casts. Basic: 32767 por par (holder, pureza); Ender: 2147483647. Receita basic: 3 vidro tag c:glass_blocks, 4 basalt, 1 gem_cutting_table, 1 ender_chest; 1 bloco. Infusão ender declarada condicional apothic_enchanting: input gem_case, eterna 100/100, quanta 100/100, arcana 45–50, 1 ender_gem_case, serializer keep_nbt_infusion; não certificar execução desse serializer externo aqui.

## Ativação, condições, fórmulas e custos

GemCaseBlock.useWithoutItem abre menu; stillValid exige distância quadrática à posição inteira do bloco <256, tile não nulo e não removido. Slot input 0 aceita GEM, limite 64; filtro 1 aceita categoria diferente de NONE, limite 1 (não aplica gema ao equipamento); slots 2–7 virtuais por pureza, slots 8–13 materiais de upgrade. GemCaseTile.depositGem(ItemStack):void usa UnsocketedGem.of, holder bound e max(pureza registrada,minPurity), atualiza contador min(maxCount, count+stackCount), sem copiar componentes particulares. Excesso é descartado; soma int pode sofrer overflow no Ender antes de Math.min, não prometer saturação segura para contagem arbitrária. Menu limpa slot input inclusive se depositGem não aceitar holder inválido. Automação GemCaseItemHandler.insertItem retorna stack original se inválido; válido retorna EMPTY inclusive simulate e mesmo no limite, e só chama depositGem se !simulate. Não interpretar retorno EMPTY como armazenamento sem perda. getSlots=1+gems.size×6, mapeamento dinâmico dos pares; não prometer ID fixo de slot. isItemValid usa holder bound, não exige o mesmo filtro de item do menu. Materiais de upgrade não expostos no handler.

extractGem(holder,purity,count):ItemStack limita ao armazenado e rejeita count <=0 ou holder não bound; debita contador e cria novo stack GemItem.createStack (gem.toStack, pureza max mínima), sem preservar componentes do original. GemCaseSlot.getItem expõe até 64; remove calcula stack virtual e onTake valida identidade/pureza e efetua débito, enquanto onQuickMove usa diferença original−remaining, quickMove de slot virtual aborta após uma operação. Não duplicar remove e onTake. Sem XP/mana, cooldown, efeito ofensivo ou alvo externo; custo é a gema transferida/perda de excesso. Upgrade é operação separada [Gem Case Upgrade](gem-case-upgrade.md).

## Persistência

Tile grava NBT gems por resource ID e pureza (contagens positivas) e upgrade_materials via handler. load ignora holder não bound e não clampa contagens lidas; não presumir sanitização de NBT. Update tag inclui gemas, não o inventário completo de materiais. Deposit/extract despacham update server e setChanged. GemCaseBlock.getDrops e clone salvam tile ao stack; setPlacedBy lê BLOCK_ENTITY_DATA se presente. Não confundir drop construído com garantido em toda quebra. Seleção de holder por GemCaseSelectPayload afeta menu ativo, não autoriza alteração de inventário; cliente é visualização.

## Authority e validação

Não executar a ação por fora do produtor nativo. `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Prova estática pinada e limites no [dossiê](../EVIDENCE-8.9.0-GEM-CASE-CROSSBOW.md); não nova paridade binária, execução de menu ou QA física.

## Contraste de versão — 8.8.0 declarada na modlist

[GemCaseMenu.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/storage/GemCaseMenu.java) (blob `72147dd18d78df2ee285386b54d92be82fb91500`) cria dois SimpleContainer próprios do menu: ioInv de 2 slots e upgradeMatInv de 6 slots. O segundo chama onChanged ao mudar, e removed(Player) chama clearContainer para ambos (além de retirar o listener no servidor). [GemCaseTile.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/storage/GemCaseTile.java) (blob `65cdd60b455ccfc1b6aea06f2642ffb7cd3e9353`) grava e lê saveGemData/loadGemData em saveAdditional/loadAdditional, sem persistir upgrade_materials. Assim, a persistência de materiais no bloco descrita na ficha 8.9.0 não existe nesta implementação 8.8.0. Não interpretar a limpeza do container como destruição garantida; o destino concreto é definido pelo clearContainer do host. A fronteira de autoridade do material de upgrade muda de menu temporário para tile persistente. Ver [Gem Case Upgrade](gem-case-upgrade.md).

Evidência diferencial de fonte pinada; não promove a certificação para outro JAR/stack. NO_MUTATION.

## Versão declarada 8.8.0 — contrato estático ativo

Comparação direta GemCaseMenu 72147dd1→6c7407e8, GemCaseTile 65cdd60b→b0a10d4e e GemUpgradeMatch 084921b3→56cecf76: alterações de armazenamento restritas aos materiais de upgrade; contadores, slots de gemas, deposit/extract, filtro e capacidade iguais. 8.8.0 tem SimpleContainer de 6 materiais por menu, devolvido/limpo em removed; não persistido, não compartilhado entre menus, não segue o bloco ao quebrar. Não importar upgrade_materials NBT 8.9.0. Apoth.java confirma Short.MAX_VALUE/Integer.MAX_VALUE e blocos/menu. Receita condicional ender_gem_case e2490f61 igual. Serializer externo de infusão não certificado como efeito adicional.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
