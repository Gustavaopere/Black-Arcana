# Max Enchantment Table Level

**Atributo** · `apprenticecodex:max_enchantment_table_level` · `Registries.ATTRIBUTE` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `attribute.name.apprenticecodex.max_enchantment_table_level` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Aumenta o nível oferecido na terceira linha da mesa quando a integração está habilitada.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Registro e domínio

O campo `registry.ApprenticeAttributeRegistry.MAX_ENCHANTMENT_TABLE_LEVEL` é um `DeferredHolder<Attribute, Attribute>` registrado por `ATTRIBUTES` no barramento do mod.

## Ativação e autoridade

`ApprenticeAttributeRegistry.lambda$static$1` (0–18) cria um `RangedAttribute` sincronizável, base 0 e limites 0…2.048. `ModEntityAttributeEvent.onEntityAttributeModification` não o instala no jogador. `item.armor.EnchantressRobeStats` acrescenta 5 por peça Enchantress, em `ADD_VALUE`, até 20 com as quatro peças.

**Condição do pacote.** `EnchantressEnchantingTableBonusHelper.isFeatureDisabled()` consulta `ModList.isLoaded("apotheosis")`. A modlist inclui Apotheosis 8.8.0 (#030). Com esse ID carregado, o assinante da mesa, a extensão de Easy Magic e a concessão do avanço abaixo são interrompidos. O modificador pode continuar visível no item. O ID consultado difere de `apothic_enchanting` (#035).

## Cálculo, consumidores e resultado

Sem esse bloqueio, `EnchantressEnchantingTableBonusHelper.getBonusForPlayer(Player)` ignora jogador ausente, holder não associado ou pilhas vazias. Soma apenas entradas de `getAttributeModifiers().modifiers()` com ID coincidente, operação `ADD_VALUE` e grupo que inclua o slot examinado em HEAD, CHEST, LEGS ou FEET. Calcula `B = max(0, (int) Math.round(soma))` (224). Como soma entradas diretamente, o máximo declarado do atributo não limita B.

- `EnchantressEnchantmentLevelSetEvent.onEnchantmentLevelSet(EnchantmentLevelSetEvent)` em LOWEST exige linha de índice 2 e nível positivo. `getBonusForNearbyEnchantingPlayer(Level, BlockPos)` pesquisa a caixa do bloco expandida em 8, filtrando jogadores em `EnchantmentMenu` a distância quadrática ≤ 64 do centro. Seleciona o maior B (66), inclusive de outro menu próximo. Sem bônus mantém a oferta. Com B positivo chama `setEnchantLevel(nível atual + B)` (46). Com nível 30 e quatro peças, propõe 50.
- Na compatibilidade opcional `mixin.EasyMagicModEnchantmentMenuMixin` sobre `ModEnchantmentMenu.updateLevelsAndClues`, no retorno, soma o B do jogador do menu à entrada positiva `costs[2]`. Tenta renovar `clues[2]` por reflexão com `getEnchantmentList` e `createClue`. Se ocorrer `ReflectiveOperationException`, mantém a pista anterior após mudar o custo. Easy Magic não consta na modlist. Não somar os dois caminhos por inferência.
- `mixin.EnchantmentMenuMixin` em `clickMenuButton(Player, int)` guarda o custo anterior ao clique e no retorno verdadeiro para ServerPlayer, botão 2 e custo capturado ≥ 50, solicita `AdvancementTools.award` para `apprenticecodex:apprentice_codex/enchant_max_level`, critério `enchant_max_level`. Não verifica se o jogador usava o conjunto.

## Estado e autoria

Os bônus são recalculados a partir dos itens equipados. O menu guarda o custo tentado, sem gravar uma reserva no jogador. O evento não identifica diretamente quem iniciou a oferta. O avanço usa quem completou o clique no servidor. A operação de encantar continua responsável pelo pagamento, sorteio e gravação no item. N/A para mana, dano, projétil ou duração de cast, pois o alvo é uma oferta.

## Interoperabilidade e Mastery

O evento NeoForge é uma superfície existente. Uma perk de nível adicional teria de respeitar o bloqueio de Apotheosis e a ambiguidade de autoria na seleção por proximidade. Para Mastery usar a operação aceita no servidor uma vez por jogador e item, ignorando a recomposição de ofertas. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [ApprenticeAttributeRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ApprenticeAttributeRegistry.java) · [ModEntityAttributeEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/ModEntityAttributeEvent.java) · [EnchantressRobeStats](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EnchantressRobeStats.java) · [EnchantressEnchantingTableBonusHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EnchantressEnchantingTableBonusHelper.java) · [EnchantressEnchantmentLevelSetEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EnchantressEnchantmentLevelSetEvent.java) · [EnchantmentMenuMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EnchantmentMenuMixin.java) · [EasyMagicModEnchantmentMenuMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EasyMagicModEnchantmentMenuMixin.java) · [AdvancementTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/AdvancementTools.java) · [EnchantressTableGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/acquisition/EnchantressTableGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.armor.EnchantressEnchantingTableBonusHelper` · SHA-256 da classe `86283643ce781285e714f52b419c09a38a9b4607edaad9c21003daeba450279d`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, comparar o bloqueio com e sem Apotheosis, colocar dois usuários no limite de 8 blocos e verificar custo, pista, cobrança e avanço em cliques aceitos e recusados.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
