# Synthesis

**Encantamento** · `apprenticecodex:synthesis` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.synthesis` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Dispensa o catalisador de flecha na conjuração dos dois arcos compatíveis.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/synthesis.json` usa `#apprenticecodex:synthesis_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/synthesis_enchantable.json` abrange 2 ID(s) de `apprenticecodex` após resolver referências locais.

- `focus_staffbow`, `elemental_bow`

Nível normal `L = 1…1`, peso 1, custo de bigorna declarado 1. A janela de seleção vai de `20 + 10 × (L − 1)` a `50 + 10 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Exclusão por `#apprenticecodex:exclusive_set/synthesis` com `minecraft:infinity` e `minecraft:mending`.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`, remoção de `on_random_loot`, remoção de `tradeable`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.SYNTHESIS` identifica a entrada. Os consumidores consultam o componente pelo ID via `EnchantmentHelper.getEnchantmentsForCrafting` e comparam a chave do holder. Uma chave ausente vale zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

Em `item.ammo.BowCastAmmoResolver.resolveFocusStaffbowAmmoRoute` e `item.elementalbow.ElementalBow.useMagicMode`, L > 0 basta. Os leitores locais comparam o ID em `getEnchantmentLevel(ItemStack, ResourceLocation)` (1 e 80). Nível adicional não amplia a dispensa. `Items.FocusStaffbow.enableArrowCatalystRequirement` vem ativo. `arrowCatalystItems` de Focus e `magicArrowCatalystItems` de Elemental são listas de IDs com padrão `minecraft:arrow`. Lista vazia impede a rota que exige munição.

## Cálculo, consumidores e resultado

- Focus Staffbow consulta a exigência, depois instabuild ou Synthesis (19). Qualquer dispensa retorna BYPASS. `consumeFocusStaffbowAmmoWithResult` trata essa rota como sucesso com pilha vazia. Em ARROW_CATALYST procura novamente uma flecha permitida em Spellcaster Quiver acessível, depois mão secundária e inventário, e exige consumir uma unidade. NONE ou fonte perdida falham. `FocusStaffbowCastManager` verifica o resultado nos dois caminhos de lançamento. Não há notificação de consumo para pilha vazia.
- Elemental Bow verifica dispensa no uso mágico (51) e de novo em `releaseElementalShot` (8). Synthesis ou instabuild permitem prosseguir sem flecha. Permanecem `EventHooks.onArrowLoose`, tempo mínimo, prontidão de LONG e, fora de instabuild, mana do perfil com runas e sobreaquecimento. Na execução aceita no servidor, aplica o custo extra e o sobreaquecimento. Fora de instabuild, solicita 1 de desgaste e só consome a flecha disponível sem Synthesis. O modo de flecha física segue `canFireTrackedArrowWithoutAmmo`, com instabuild ou Infinity para ARROW.

N/A para potência, alcance, entidade ou custo independente. A economia é de uma flecha por cobrança evitada. O perfil de magia mantém os demais parâmetros.

## Estado e autoria

O ator é o jogador que dispara. A decisão decorre do arco e da rota, sem saldo persistente de flechas virtuais. A interface de `FocusStaffbow` usa `FocusStaffbowClientConfigState`. A confirmação de consumo cabe ao servidor. Troca de pilha, fonte de munição e configuração podem separar a previsão da execução.

## Interoperabilidade e Mastery

A API de soltura e os métodos de resolução são pontos observáveis. Uma perk que ampliasse a dispensa precisaria preservar as verificações de prontidão e a cobrança final. Mastery deve acompanhar a conjuração aceita uma vez, sem depender de notificação de consumo. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [BowCastAmmoResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/ammo/BowCastAmmoResolver.java) · [ElementalBow](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/elementalbow/ElementalBow.java) · [FocusStaffbowCastManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/focusstaffbow/FocusStaffbowCastManager.java) · [ElementalBowServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ElementalBowServerConfig.java) · [FocusStaffbowServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/FocusStaffbowServerConfig.java) · [ElementalBowAmmoGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/bow/elemental/ElementalBowAmmoGameTests.java) · [EnchantmentAnvilGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/application/EnchantmentAnvilGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.ammo.BowCastAmmoResolver` · SHA-256 da classe `af9d9fbe44b0c2d125143f70e0b39c390ea19662aea141ba0d09190d4c727060`. SHA-256 do JSON `f9ae5f972199b63e89eb72c5bc6ea64657eb4ed6d5a76458198138de09cabe05`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, comparar aljava cheia, inventário vazio e troca de arco durante preparo. Testar modo físico e lista vazia.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
