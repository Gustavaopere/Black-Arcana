# Wisdom

**Encantamento** · `apprenticecodex:wisdom` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.wisdom` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Aumenta a experiência liberada por entidades e blocos, combinando o melhor nível nas mãos e os níveis equipados.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/wisdom.json` usa `#apprenticecodex:wisdom_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/wisdom_enchantable.json` abrange 72 ID(s) de `apprenticecodex` após resolver referências locais.

- `novice_mana_force_release_device`, `adept_mana_force_release_device`, `master_mana_force_release_device`, `enchantress_hat`, `enchantress_robe`, `enchantress_leggings`, `enchantress_boots`
- `soulcollector_hat`, `soulcollector_robe`, `soulcollector_leggings`, `soulcollector_boots`, `stealth_rune_armor_head`, `stealth_rune_armor_body`, `stealth_rune_armor_leg`
- `stealth_rune_armor_foot`, `chromatic_magia_dress_hat`, `chromatic_magia_dress_coat`, `chromatic_magia_dress_leggings`, `chromatic_magia_dress_boots`, `element_maiden_robe_ribbon`, `element_maiden_robe_robe`
- `element_maiden_robe_leggings`, `element_maiden_robe_boots`, `magi_agent_suit_hood`, `magi_agent_suit_coat`, `magi_agent_suit_leggings`, `magi_agent_suit_boots`, `enchanted_circlet`
- `magi_engineers_staff`, `iron_spellcaster_gun`, `copper_spellcaster_gun`, `gold_spellcaster_gun`, `diamond_spellcaster_gun`, `malignant_spellcaster_gun`, `alchemists_flask`
- `wooden_wand`, `pastel_staff`, `multicast_echo_staff`, `zenith_staff`, `focus_staffbow`, `smashcast_scepter`, `multipurpose_staffrifle`
- `fullauto_rapidcast_spellrifle`, `scrollcaster_gauntlet`, `chargecast_catalystbook`, `circuit_heat_staff`, `charged_twin_blade_staff`, `mana_force_blade`, `psychic_drive_gauntlets`
- `spell_reaper_scythe`, `spell_side_edge`, `spell_side_edge_mirror`, `spellcharged_greatsword`, `copper_swingcast_staff`, `novice_mana_force_release_device`, `adept_mana_force_release_device`
- `master_mana_force_release_device`, `iron_swingcast_staff`, `silver_swingcast_staff`, `gold_swingcast_staff`, `diamond_swingcast_staff`, `netherite_swingcast_staff`, `soulstained_steel_swingcast_staff`
- `mithril_freecast_staff`, `revolvercast_staff`, `crystal_bladed_staff`, `illuminate_stellar_staff`, `unite_luna_staff`, `elemental_bow`, `reflectcast_shield`
- `parrycast_buckler`, `bulwark_greatshield`

Nível normal `L = 1…3`, peso 2, custo de bigorna declarado 2. A janela de seleção vai de `15 + 9 × (L − 1)` a `65 + 9 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Sem grupo de exclusão próprio.

Em `data/minecraft/tags/enchantment/` o JAR declara `in_enchanting_table`, `non_treasure`, `on_random_loot`, `tradeable`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.WISDOM` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

O assinante `enchantment.WisdomExperienceDropEvent` atua em LOWEST. `onLivingExperienceDrop(LivingExperienceDropEvent)` exige jogador atacante. `onBlockDrops(BlockDropsEvent)` exige Player como responsável pela quebra. Ambos usam a experiência atual do evento. A rota do bloco recupera a mão principal por `utility.BlockTools.getMainHandForBlockBreak`, procurando no contexto encadeado uma entrada do mesmo jogador, nível e posição antes de recorrer à mão atual. Isso permite ignorar a troca temporária de ferramenta.

## Cálculo, consumidores e resultado

`WisdomResolver` rejeita pilhas vazias. Nas mãos aceita `#apprenticecodex:wisdom/held` ou `WisdomPolicy.isWisdomActiveWhileHeld()` verdadeiro. A política é verdadeira por padrão, mas armaduras como Enchantress e Enchanted Circlet a desativam. Na armadura e em Curios (#211) aceita a interface ou a tag correspondente `wisdom/armor` ou `wisdom/curios`. As três tags vêm vazias em `data/apprenticecodex/tags/item/wisdom/`. `supportsDirectWisdomApplication` regula a aplicação direta.

Para H = maior nível válido nas mãos, A = soma nas peças vestidas e C = soma em `CuriosApi.getCuriosInventory(...).findCurios` (zero sem inventário), `U = 4H + A + C`. Para experiência X e U positivos, `applyWisdomBonus(int, int)` (22) calcula `int(ceil(X × (20 + U) / 20))` em double. Caso contrário mantém X. Cada nível de H vale 20% e de A ou C, 5%. Sem corte adicional em III. Com X = 3, H = 1, A = 1 e C = 0, o resultado é 4. As chamadas a `setDroppedExperience` (50 e 54) propõem o total. A liberação e a coleta de orbes são etapas posteriores.

## Estado e autoria

O equipamento consultado é o do jogador atribuído no evento, inclusive no abate tardio. Sem guarda lateral explícita no assinante. Quem produz o saque governa o resultado. Não há histórico de cast, alteração direta do XP do jogador ou mensagem própria. N/A para mana, raio e recarga por ser um ajuste local de XP.

## Interoperabilidade e Mastery

Os dois eventos NeoForge são APIs existentes. Uma perk poderia mudar os pesos antes do arredondamento. Para Mastery distinguir uma quebra ou abate atribuído da coleta fracionada dos orbes, sem premiar ambos. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [WisdomExperienceDropEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/WisdomExperienceDropEvent.java) · [WisdomResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/WisdomResolver.java) · [WisdomPolicy](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/WisdomPolicy.java) · [BlockTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/BlockTools.java) · [WisdomTagGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/enchantment/wisdom/WisdomTagGameTests.java) · [EquipmentGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/spell/wisdomplunder/EquipmentGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.enchantment.WisdomExperienceDropEvent` · SHA-256 da classe `59d2e3cac36621001f72b63c618bd906bccfc644feacac6928a706213fd91790`. SHA-256 do JSON `2e0f82ac92be82bfdccf9d1bebd124e2e2ede871d5f6e63af5d89f34084980e4`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, verificar XP 0 e 1, duas mãos, Curios, ataque retardado e quebra com ferramenta temporária.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
