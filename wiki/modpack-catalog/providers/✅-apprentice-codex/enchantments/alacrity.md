# Alacrity

**Encantamento** · `apprenticecodex:alacrity` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.alacrity` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Aumenta a redução de recarga do portador.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/alacrity.json` usa `#apprenticecodex:alacrity_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `offhand`. A tag `data/apprenticecodex/tags/item/alacrity_enchantable.json` abrange 35 ID(s) de `apprenticecodex` após resolver referências locais.

- `stealth_rune_armor_head`, `stealth_rune_armor_body`, `stealth_rune_armor_leg`, `stealth_rune_armor_foot`, `enchanted_circlet`, `iron_spellcaster_gun`, `copper_spellcaster_gun`
- `gold_spellcaster_gun`, `diamond_spellcaster_gun`, `malignant_spellcaster_gun`, `iron_spell_amplifier`, `copper_spell_amplifier`, `gold_spell_amplifier`, `diamond_spell_amplifier`
- `silver_spell_amplifier`, `netherite_spell_amplifier`, `soulstained_steel_spell_amplifier`, `photon_siphon`, `explorers_cane`, `multipurpose_staffrifle`, `fullauto_rapidcast_spellrifle`
- `scrollcaster_gauntlet`, `chargecast_catalystbook`, `spell_side_edge`, `spell_side_edge_mirror`, `copper_swingcast_staff`, `iron_swingcast_staff`, `silver_swingcast_staff`
- `gold_swingcast_staff`, `diamond_swingcast_staff`, `netherite_swingcast_staff`, `soulstained_steel_swingcast_staff`, `mithril_freecast_staff`, `revolvercast_staff`, `parrycast_buckler`

Nível normal `L = 1…5`, peso 5, custo de bigorna declarado 1. A janela de seleção vai de `5 + 8 × (L − 1)` a `25 + 8 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Exclusão por `#apprenticecodex:exclusive_set/alacrity_tense` com `apprenticecodex:tense`.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`, `non_treasure`, `on_random_loot`, `tradeable`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.ALACRITY` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

A política `AttributeEnchantmentPolicy.supportsDirectApplication` descreve aplicação normal. Ao recompor modificadores, `enchantment.AttributeEnchantmentResolver.addModifiers` exige pilha participante não vazia e avalia os seis tipos, inclusive pares incompatíveis forçados no mesmo item. Valem níveis positivos brutos, sem corte em V. Sem atributo resolvido o tipo é ignorado. O equipamento e seu slot determinam a incidência real.

Exemplos de chamadas em `item` incluem `spellgun.AbstractSpellGunItem.buildHandModifiers` para a mão escolhida e `curios.circlets.EnchantedCirclet.addAdditionalModifiers` para Curios (#211). `armor.StealthRuneArmorItem.getDefaultAttributeModifiers` passa o grupo da peça. Essas rotas explicam por que o grupo do JSON isolado não determina o efeito de uma inscrição forçada.

## Cálculo, consumidores e resultado

A opção SERVER `Enchantments.alacrityAmountPerLevel` de `AttributeEnchantmentsServerConfig.define` aceita double em `[0, Double.MAX_VALUE]`, padrão 0,02. `AttributeEnchantmentType.ALACRITY` propõe `L × 0,02` da base do atributo, em fração com `ADD_MULTIPLIED_BASE` sobre `irons_spellbooks:cooldown_reduction` (base 1, intervalo −100…100). O valor configurado substitui 0,02. `addModifiers(ImmutableMultimap.Builder, ItemStack, String)` lê nível, atributo e coeficiente em 55, 71 e 92. Na sobrecarga com `ItemAttributeModifiers.Builder` e `EquipmentSlotGroup`, as leituras ficam em 56, 64 e 108.

`resolveMergedModifiers` combina base, extras e encantamentos via `utility.MagicAttributeModifierHelper.mergeLinearMagicModifiers`. Para `IMagicAttribute` soma entradas de mesma operação linear e atributo, também por grupo na forma com slots. Preserva operações não lineares. Soma zero é omitida na fusão. Um coeficiente zero não altera o total mesmo se o construtor produzir uma entrada.

**Consumidor em Iron's Spells ’n Spellbooks 3.16.4 (#342, SHA-1 `6a3758ab1861176cebe5fb0b3b536a0b3f678213`)**. Para o atributo efetivo x, `api.util.Utils.softCapFormula(double)` (0–25) devolve `f(x) = x` até 1,5 inclusive e `2 − 0,25 / (x − 1)` acima disso.

`capabilities.magic.MagicManager.getEffectiveSpellCooldown(AbstractSpell, Player, CastSource)` (1–51) trunca para inteiro `recarga em ticks × (2 − f(x)) × fator`. O fator é 1, exceto para SWORD, que usa `swordsCooldownMultiplier` (0,5 por padrão, `ServerConfigs` 425). `item.WeaponImbueCooldownHelper.getEffectiveSpellCooldown` também aplica a curva, após escolher a redução limitada mais forte entre a base, Craftsmans Delight e as botas Magi Agent. A variante `getEffectiveSpellCooldownWithoutSwordMultiplier` usa fator 1. Eventos de recarga podem alterar a proposta. Com base 1, nível V isolado e 100 ticks de livro, o valor nominal cai para 90 ticks.

## Estado e autoria

O dono é quem equipa a pilha. Os modificadores derivados usam IDs criados de prefixos do equipamento e chaves do tipo. As consultas também atendem a interface do cliente. O atributo efetivo do portador no servidor governa o uso. Retirar ou recalcular o equipamento muda o valor disponível nas próximas leituras. N/A para custo, alvo espacial, duração autônoma ou criação de entidade pelo encantamento passivo.

## Interoperabilidade e Mastery

A API de atributos e a política de itens são superfícies existentes. Uma perk poderia ajustar o coeficiente de redução antes da curva. `addModifiers` é ponto observável. Mastery deve associar o resultado a uma ação aceita do portador e ignorar reconstruções de modificadores, tooltips e leituras repetidas. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [AttributeEnchantmentType](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentType.java) · [AttributeEnchantmentResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentResolver.java) · [AttributeEnchantmentsServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/AttributeEnchantmentsServerConfig.java) · [MagicAttributeModifierHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/MagicAttributeModifierHelper.java) · [WeaponImbueCooldownHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/WeaponImbueCooldownHelper.java) · [AttributeEnchantmentGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/attribute/AttributeEnchantmentGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.enchantment.AttributeEnchantmentType` · SHA-256 da classe `ea1fd91945e83f9aaa9546836e19e55bea72642b8cb25d433408ae04c7f5642d`. SHA-256 do JSON `bc7f3e60887f9a0c49f1404dd6e77336eb7806766b0dca5d29da5fba60d3237e`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, comparar livro e item imbuído em x = 1,5 e 1,6, incluindo o evento final de recarga.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
