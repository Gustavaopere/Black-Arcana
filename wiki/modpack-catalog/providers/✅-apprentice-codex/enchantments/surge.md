# Surge

**Encantamento** · `apprenticecodex:surge` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.surge` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Aumenta o poder mágico global do portador.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/surge.json` usa `#apprenticecodex:surge_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/surge_enchantable.json` abrange 17 ID(s) de `apprenticecodex` após resolver referências locais.

- `element_maiden_robe_robe`, `enchanted_circlet`, `iron_spellcaster_gun`, `copper_spellcaster_gun`, `gold_spellcaster_gun`, `diamond_spellcaster_gun`, `malignant_spellcaster_gun`
- `iron_spell_amplifier`, `copper_spell_amplifier`, `gold_spell_amplifier`, `diamond_spell_amplifier`, `silver_spell_amplifier`, `netherite_spell_amplifier`, `soulstained_steel_spell_amplifier`
- `photon_siphon`, `explorers_cane`, `mana_force_blade`

Nível normal `L = 1…5`, peso 10, custo de bigorna declarado 2. A janela de seleção vai de `5 + 8 × (L − 1)` a `25 + 8 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Exclusão por `#apprenticecodex:exclusive_set/surge_attunement` com `apprenticecodex:attunement`.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`, `non_treasure`, `on_random_loot`, `tradeable`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.SURGE` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

A política `AttributeEnchantmentPolicy.supportsDirectApplication` descreve aplicação normal. Ao recompor modificadores, `enchantment.AttributeEnchantmentResolver.addModifiers` exige pilha participante não vazia e avalia os seis tipos, inclusive pares incompatíveis forçados no mesmo item. Valem níveis positivos brutos, sem corte em V. Sem atributo resolvido o tipo é ignorado. O equipamento e seu slot determinam a incidência real.

Exemplos de chamadas em `item` incluem `spellgun.AbstractSpellGunItem.buildHandModifiers` para a mão escolhida e `curios.circlets.EnchantedCirclet.addAdditionalModifiers` para Curios (#211). `armor.StealthRuneArmorItem.getDefaultAttributeModifiers` passa o grupo da peça. Essas rotas explicam por que o grupo do JSON isolado não determina o efeito de uma inscrição forçada.

## Cálculo, consumidores e resultado

A opção SERVER `Enchantments.surgeAmountPerLevel` de `AttributeEnchantmentsServerConfig.define` aceita double em `[0, Double.MAX_VALUE]`, padrão 0,02. `AttributeEnchantmentType.SURGE` propõe `L × 0,02` da base do atributo, em fração com `ADD_MULTIPLIED_BASE` sobre `irons_spellbooks:spell_power` (base 1, intervalo −100…100). O valor configurado substitui 0,02. `addModifiers(ImmutableMultimap.Builder, ItemStack, String)` lê nível, atributo e coeficiente em 55, 71 e 92. Na sobrecarga com `ItemAttributeModifiers.Builder` e `EquipmentSlotGroup`, as leituras ficam em 56, 64 e 108.

`resolveMergedModifiers` combina base, extras e encantamentos via `utility.MagicAttributeModifierHelper.mergeLinearMagicModifiers`. Para `IMagicAttribute` soma entradas de mesma operação linear e atributo, também por grupo na forma com slots. Preserva operações não lineares. Soma zero é omitida na fusão. Um coeficiente zero não altera o total mesmo se o construtor produzir uma entrada.

**Consumidor em Iron's Spells ’n Spellbooks 3.16.4 (#342, SHA-1 `6a3758ab1861176cebe5fb0b3b536a0b3f678213`)**. No cálculo padrão de `api.spells.AbstractSpell.getSpellPower(int, Entity)` (35–79), a potência em float é `(baseSpellPower + spellPowerPerLevel × (nível da magia − 1)) × poder global × poder da escola × POWER_MULTIPLIER`. Sem entidade viva, ambos os atributos valem 1. `SchoolType.getPowerFor(LivingEntity)` (8–26) também retorna 1 se faltar o atributo da escola. A magia define o uso da potência. Uma variação do atributo pode não alterar um efeito constante ou arredondado.

Em `mixin.AbstractSpellMixin`, os redirecionamentos de `getSpellPower` e `getEntityPowerMultiplier` aceitam a escola de `ElementalBowSpellPowerContext` ou a de `MagiAgentSuitEffects` (peitoral calibrado para magias `IMagiAgentSuitAffectedSpell`). `DivinePossessionPowerHelper` usa o maior poder escolar durante Divine Possession. Fora desse efeito, `ZenithStaffPowerHelper` pode elevar ao máximo com bônus ativo. Por último, um contexto correspondente em `SpellgunCastContext` com `powerOverride` substitui os dois fatores pelos valores forçados.

## Estado e autoria

O dono é quem equipa a pilha. Os modificadores derivados usam IDs criados de prefixos do equipamento e chaves do tipo. As consultas também atendem a interface do cliente. O atributo efetivo do portador no servidor governa o uso. Retirar ou recalcular o equipamento muda o valor disponível nas próximas leituras. N/A para custo, alvo espacial, duração autônoma ou criação de entidade pelo encantamento passivo.

## Interoperabilidade e Mastery

A API de atributos e a política de itens são superfícies existentes. Uma perk poderia ajustar o fator global antes de resolver o poder da magia. `addModifiers` é ponto observável. Mastery deve associar o resultado a uma ação aceita do portador e ignorar reconstruções de modificadores, tooltips e leituras repetidas. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [AttributeEnchantmentType](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentType.java) · [AttributeEnchantmentResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentResolver.java) · [AttributeEnchantmentsServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/AttributeEnchantmentsServerConfig.java) · [MagicAttributeModifierHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/MagicAttributeModifierHelper.java) · [AbstractSpellMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/AbstractSpellMixin.java) · [AttributeEnchantmentGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/attribute/AttributeEnchantmentGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.enchantment.AttributeEnchantmentType` · SHA-256 da classe `ea1fd91945e83f9aaa9546836e19e55bea72642b8cb25d433408ae04c7f5642d`. SHA-256 do JSON `0df01eebb87c3045740881411338e9455be914b75c84029d1900a6f807bd7e18`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, comparar magias de duas escolas com e sem poder forçado e observar arredondamentos de dano.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
