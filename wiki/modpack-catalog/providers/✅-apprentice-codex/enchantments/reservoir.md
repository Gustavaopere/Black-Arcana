# Reservoir

**Encantamento** · `apprenticecodex:reservoir` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.reservoir` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Amplia o limite de mana do portador e, por consequência, a parcela de regeneração baseada nesse limite.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/reservoir.json` usa `#apprenticecodex:reservoir_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/reservoir_enchantable.json` abrange 35 ID(s) de `apprenticecodex` após resolver referências locais.

- `stealth_rune_armor_head`, `stealth_rune_armor_body`, `stealth_rune_armor_leg`, `stealth_rune_armor_foot`, `enchanted_circlet`, `iron_spellcaster_gun`, `copper_spellcaster_gun`
- `gold_spellcaster_gun`, `diamond_spellcaster_gun`, `malignant_spellcaster_gun`, `iron_spell_amplifier`, `copper_spell_amplifier`, `gold_spell_amplifier`, `diamond_spell_amplifier`
- `silver_spell_amplifier`, `netherite_spell_amplifier`, `soulstained_steel_spell_amplifier`, `photon_siphon`, `explorers_cane`, `multipurpose_staffrifle`, `fullauto_rapidcast_spellrifle`
- `scrollcaster_gauntlet`, `chargecast_catalystbook`, `spell_side_edge`, `spell_side_edge_mirror`, `copper_swingcast_staff`, `iron_swingcast_staff`, `silver_swingcast_staff`
- `gold_swingcast_staff`, `diamond_swingcast_staff`, `netherite_swingcast_staff`, `soulstained_steel_swingcast_staff`, `mithril_freecast_staff`, `revolvercast_staff`, `bulwark_greatshield`

Nível normal `L = 1…5`, peso 10, custo de bigorna declarado 1. A janela de seleção vai de `1 + 10 × (L − 1)` a `51 + 10 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Exclusão por `#apprenticecodex:exclusive_set/reflux_reservoir` com `apprenticecodex:reflux`.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`, `non_treasure`, `on_random_loot`, `tradeable`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.RESERVOIR` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

A política `AttributeEnchantmentPolicy.supportsDirectApplication` descreve aplicação normal. Ao recompor modificadores, `enchantment.AttributeEnchantmentResolver.addModifiers` exige pilha participante não vazia e avalia os seis tipos, inclusive pares incompatíveis forçados no mesmo item. Valem níveis positivos brutos, sem corte em V. Sem atributo resolvido o tipo é ignorado. O equipamento e seu slot determinam a incidência real.

Exemplos de chamadas em `item` incluem `spellgun.AbstractSpellGunItem.buildHandModifiers` para a mão escolhida e `curios.circlets.EnchantedCirclet.addAdditionalModifiers` para Curios (#211). `armor.StealthRuneArmorItem.getDefaultAttributeModifiers` passa o grupo da peça. Essas rotas explicam por que o grupo do JSON isolado não determina o efeito de uma inscrição forçada.

## Cálculo, consumidores e resultado

A opção SERVER `Enchantments.reservoirAmountPerLevel` de `AttributeEnchantmentsServerConfig.define` aceita double em `[0, Double.MAX_VALUE]`, padrão 20. `AttributeEnchantmentType.RESERVOIR` propõe `L × 20` de mana aditiva com `ADD_VALUE` sobre `irons_spellbooks:max_mana` (base 100, intervalo 0…1.000.000). O valor configurado substitui 20. `addModifiers(ImmutableMultimap.Builder, ItemStack, String)` lê nível, atributo e coeficiente em 55, 71 e 92. Na sobrecarga com `ItemAttributeModifiers.Builder` e `EquipmentSlotGroup`, as leituras ficam em 56, 64 e 108.

`resolveMergedModifiers` combina base, extras e encantamentos via `utility.MagicAttributeModifierHelper.mergeLinearMagicModifiers`. Para `IMagicAttribute` soma entradas de mesma operação linear e atributo, também por grupo na forma com slots. Preserva operações não lineares. Soma zero é omitida na fusão. Um coeficiente zero não altera o total mesmo se o construtor produzir uma entrada.

**Consumidor em Iron's Spells ’n Spellbooks 3.16.4 (#342, SHA-1 `6a3758ab1861176cebe5fb0b3b536a0b3f678213`)**. Em `capabilities.magic.MagicManager.tick(Level)` (4–18), a rotina de regeneração é habilitada a cada 10 ticks do servidor. `lambda$tick$0` chama `regenPlayerMana(ServerPlayer, MagicData)` em 329. O método (1–76) trunca MAX_MANA para o inteiro M. Se a mana já é M, sai sem escrever. Senão grava `clamp(mana + M × MANA_REGEN × 0,01 × manaRegenMultiplier, 0, M)` em float. O multiplicador global é 1 por padrão (`ServerConfigs`, offset 740). O ramo com escrita envia `SyncManaPacket` (336–349). Nível V isolado leva a base de 100 para 200 de mana. Equipar a peça não enche a reserva instantaneamente. Uma queda do limite pode cortar o excedente na atualização.

## Estado e autoria

O dono é quem equipa a pilha. Os modificadores derivados usam IDs criados de prefixos do equipamento e chaves do tipo. As consultas também atendem a interface do cliente. O atributo efetivo do portador no servidor governa o uso. Retirar ou recalcular o equipamento muda o valor disponível nas próximas leituras. N/A para custo, alvo espacial, duração autônoma ou criação de entidade pelo encantamento passivo.

## Interoperabilidade e Mastery

A API de atributos e a política de itens são superfícies existentes. Uma perk poderia ajustar a quantidade fixa de mana máxima, considerando o corte de excedente. `addModifiers` é ponto observável. Mastery deve associar o resultado a uma ação aceita do portador e ignorar reconstruções de modificadores, tooltips e leituras repetidas. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [AttributeEnchantmentType](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentType.java) · [AttributeEnchantmentResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentResolver.java) · [AttributeEnchantmentsServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/AttributeEnchantmentsServerConfig.java) · [MagicAttributeModifierHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/MagicAttributeModifierHelper.java) · [AttributeEnchantmentGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/attribute/AttributeEnchantmentGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.enchantment.AttributeEnchantmentType` · SHA-256 da classe `ea1fd91945e83f9aaa9546836e19e55bea72642b8cb25d433408ae04c7f5642d`. SHA-256 do JSON `2ef92dcc0bbfce26638ca364b096b34fe0853ef17ba066bc12a6e41bac307f4f`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, equipar e remover a peça com a reserva cheia, medir o limite fracionário e conferir o pacote de mana.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
