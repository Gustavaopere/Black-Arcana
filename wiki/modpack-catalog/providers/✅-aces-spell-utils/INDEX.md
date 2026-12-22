# Índice do catálogo — Aces Spell Utils

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ documentado no escopo indicado abaixo.

**Fichas catalogadas (somente fichas detectadas): 122/122.**

**Barra das fichas catalogadas:** `████████████████████ 100.0%`

**Catalogação da versão-fonte (independente da homologação de perks):** ✅ 122/122 fichas do escopo documentado; versão 1.2.7.5-1.21.1. [Fechamento e limites](SOURCE-CATALOG-CLOSURE-1.2.7.5.md). Hooks mutadores e QA físico continuam pendentes.

**Barra do catálogo da versão-fonte:** `████████████████████ 100.0%`

**Limite da prova do catálogo:** A prova cobre a versão-fonte fixada; identidade do binário instalado não é inferida.

**Homologadas para perks (somente fichas detectadas): 122/122.**

**Barra dos contratos técnicos estáticos:** `████████████████████ 100.0%`

**Limite da homologação:** os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ 100% certificado com escopo fechado.

**Delta de versão 1.2.7.2 → 1.2.7.5:** Artefato instalado `aces_spell_utils-1.2.7.5-1.21.1.jar`, SHA-1 `1890b948a0e4456b8d4df6c501170be03130759a`. A varredura de classes passou de 132 classes externas (v1.2.7.2) para 164 (v1.2.7.5): +32 classes, das quais 12 internas/anonimas/sintéticas ($1, $2, $Dispatcher, $Phase, $Attached, $Provider, Easing$1-6), 1 removida (ExampleSummonSpell movido para examples/), 131 comuns. Quatro objetos semanticamente independentes foram adicionados ao catálogo: config `Impact Frame Toggle` (AcesSpellUtilsClientConfig.impactFrameToggle), sistemas `AdvancedTeleportSpell` (nova base abstrata de teleport), `ExtendedAbstractSpell` (nova base abstrata com overrides de animação) e `MerchantTradeUtils` (utilitário de trocas do wandering trader). As demais classes novas são detalhes de implementação de sistemas já catalogados (Mace Casting Family, Emissive Geo Armor Rendering, Active Passive Swords), conteúdo example/devMode-only depreciado, ou renderização/cliente-only.

| Catálogo | Objeto / habilidade identificada | Ficha | Contrato estático | Hooks mutadores | QA físico |
|---|---|---|---|---|---|
| ✅ | Keep Inv On Death | [attachments/keep_inv_on_death.md](attachments/keep_inv_on_death.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Evasive | [attributes/evasive.md](attributes/evasive.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Goliath Slayer | [attributes/goliath_slayer.md](attributes/goliath_slayer.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Hunger Steal | [attributes/hunger_steal.md](attributes/hunger_steal.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Hydro Magic Resist | [attributes/hydro_magic_resist.md](attributes/hydro_magic_resist.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Hydro Spell Power | [attributes/hydro_spell_power.md](attributes/hydro_spell_power.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Life Recovery | [attributes/life_recovery.md](attributes/life_recovery.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Magic Damage Crit Chance | [attributes/magic_damage_crit_chance.md](attributes/magic_damage_crit_chance.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Magic Damage Crit Damage | [attributes/magic_damage_crit_damage.md](attributes/magic_damage_crit_damage.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Magic Projectile Crit Chance | [attributes/magic_projectile_crit_chance.md](attributes/magic_projectile_crit_chance.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Magic Projectile Crit Damage | [attributes/magic_projectile_crit_damage.md](attributes/magic_projectile_crit_damage.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Magic Projectile Damage | [attributes/magic_projectile_damage.md](attributes/magic_projectile_damage.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Mana Rend | [attributes/mana_rend.md](attributes/mana_rend.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Mana Steal | [attributes/mana_steal.md](attributes/mana_steal.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Ritual Magic Resist | [attributes/ritual_magic_resist.md](attributes/ritual_magic_resist.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Ritual Spell Power | [attributes/ritual_spell_power.md](attributes/ritual_spell_power.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Spell Res Penetration | [attributes/spell_res_penetration.md](attributes/spell_res_penetration.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Technomancy Magic Resist | [attributes/technomancy_magic_resist.md](attributes/technomancy_magic_resist.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Technomancy Spell Power | [attributes/technomancy_spell_power.md](attributes/technomancy_spell_power.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Vigor Reap | [attributes/vigor_reap.md](attributes/vigor_reap.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Enable Dev Mode | [config/enable-dev-mode.md](config/enable-dev-mode.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Mana Rend Entity Blacklist | [config/mana-rend-entity-blacklist.md](config/mana-rend-entity-blacklist.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Mana Steal Drains Mana | [config/mana-steal-drains-mana.md](config/mana-steal-drains-mana.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Mana Steal Entity Blacklist | [config/mana-steal-entity-blacklist.md](config/mana-steal-entity-blacklist.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Refinement Victory Factor | [config/refinement-victory-factor.md](config/refinement-victory-factor.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Hydro Magic | [damage-types/hydro_magic.md](damage-types/hydro_magic.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Ritual Magic | [damage-types/ritual_magic.md](damage-types/ritual_magic.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Technomancy Magic | [damage-types/technomancy_magic.md](damage-types/technomancy_magic.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Ap Magic Sword | [examples/example_ap_magic_sword.md](examples/example_ap_magic_sword.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Ap Sword | [examples/example_ap_sword.md](examples/example_ap_sword.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Armor Boots | [examples/example_armor_boots.md](examples/example_armor_boots.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Armor Chestplate | [examples/example_armor_chestplate.md](examples/example_armor_chestplate.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Armor Helmet | [examples/example_armor_helmet.md](examples/example_armor_helmet.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Armor Leggings | [examples/example_armor_leggings.md](examples/example_armor_leggings.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Armor Material | [examples/example_armor_material.md](examples/example_armor_material.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Chromatic Aberration | [examples/example_chromatic_aberration.md](examples/example_chromatic_aberration.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Curio | [examples/example_curio.md](examples/example_curio.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Dome | [examples/example_dome.md](examples/example_dome.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Gun | [examples/example_gun.md](examples/example_gun.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Imbue Curio | [examples/example_imbue_curio.md](examples/example_imbue_curio.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Imbue Staff | [examples/example_imbue_staff.md](examples/example_imbue_staff.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Impact Frame Blue | [examples/example_impact_frame_blue.md](examples/example_impact_frame_blue.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Impact Frame Green | [examples/example_impact_frame_green.md](examples/example_impact_frame_green.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Impact Frame Purple | [examples/example_impact_frame_purple.md](examples/example_impact_frame_purple.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Impact Frame Red | [examples/example_impact_frame_red.md](examples/example_impact_frame_red.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Impact Frame White | [examples/example_impact_frame_white.md](examples/example_impact_frame_white.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Impact Frame White Aberration | [examples/example_impact_frame_white_aberration.md](examples/example_impact_frame_white_aberration.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Loot Bag | [examples/example_loot_bag.md](examples/example_loot_bag.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Passive Ability Spellbook | [examples/example_passive_ability_spellbook.md](examples/example_passive_ability_spellbook.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Ribbon | [examples/example_ribbon.md](examples/example_ribbon.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Roar | [examples/example_roar.md](examples/example_roar.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Roar Ring | [examples/example_roar_ring.md](examples/example_roar_ring.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Sheath | [examples/example_sheath.md](examples/example_sheath.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Staff | [examples/example_staff.md](examples/example_staff.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Trail | [examples/example_trail.md](examples/example_trail.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Example Unqiue Ability Spellbook | [examples/example_unqiue_ability_spellbook.md](examples/example_unqiue_ability_spellbook.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Living Entity Evasive Iframe | [mixins/living-entity-evasive-iframe.md](mixins/living-entity-evasive-iframe.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Player Keep Inventory Drop | [mixins/player-keep-inventory-drop.md](mixins/player-keep-inventory-drop.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Trail | [particles/trail.md](particles/trail.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Add Shader Effect | [payloads/add_shader_effect.md](payloads/add_shader_effect.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Remove Shader Effect | [payloads/remove_shader_effect.md](payloads/remove_shader_effect.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Trigger Chromatic Aberration | [payloads/trigger_chromatic_aberration.md](payloads/trigger_chromatic_aberration.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Trigger Dome | [payloads/trigger_dome.md](payloads/trigger_dome.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Trigger Impact Frame | [payloads/trigger_impact_frame.md](payloads/trigger_impact_frame.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Trigger Ribbon | [payloads/trigger_ribbon.md](payloads/trigger_ribbon.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Trigger Roar | [payloads/trigger_roar.md](payloads/trigger_roar.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Trigger Shake | [payloads/trigger_shake.md](payloads/trigger_shake.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Accursed | [rarities/accursed.md](rarities/accursed.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Aquatic | [rarities/aquatic.md](rarities/aquatic.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Arid | [rarities/arid.md](rarities/arid.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Cosmic | [rarities/cosmic.md](rarities/cosmic.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Forbidden | [rarities/forbidden.md](rarities/forbidden.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Glacial | [rarities/glacial.md](rarities/glacial.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Sculk | [rarities/sculk.md](rarities/sculk.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Verdant | [rarities/verdant.md](rarities/verdant.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Hydro | [schools/hydro.md](schools/hydro.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Ritual | [schools/ritual.md](schools/ritual.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Technomancy | [schools/technomancy.md](schools/technomancy.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Active Passive Swords | [systems/active-passive-swords.md](systems/active-passive-swords.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Animated Spellcasting Mobs | [systems/animated-spellcasting-mobs.md](systems/animated-spellcasting-mobs.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Asutils Casting Unlock Helpers | [systems/asutils-casting-unlock-helpers.md](systems/asutils-casting-unlock-helpers.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Boss Phases Music | [systems/boss-phases-music.md](systems/boss-phases-music.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Domain Entity Runtime | [systems/domain-entity-runtime.md](systems/domain-entity-runtime.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Emissive Geo Armor Rendering | [systems/emissive-geo-armor-rendering.md](systems/emissive-geo-armor-rendering.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Geo Armor Attribute Helper | [systems/geo-armor-attribute-helper.md](systems/geo-armor-attribute-helper.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Imbue Curios | [systems/imbue-curios.md](systems/imbue-curios.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Imbue Staves | [systems/imbue-staves.md](systems/imbue-staves.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Keep Inventory Companion | [systems/keep-inventory-companion.md](systems/keep-inventory-companion.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Loot Bag Helper | [systems/loot-bag-helper.md](systems/loot-bag-helper.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Mace Casting Family | [systems/mace-casting-family.md](systems/mace-casting-family.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Magic Gun Casting | [systems/magic-gun-casting.md](systems/magic-gun-casting.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Passive Ability Spellbooks | [systems/passive-ability-spellbooks.md](systems/passive-ability-spellbooks.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Passive Cooldown Curios | [systems/passive-cooldown-curios.md](systems/passive-cooldown-curios.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Roar Command Visual Triggers | [systems/roar-command-visual-triggers.md](systems/roar-command-visual-triggers.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Spell Animation Holders | [systems/spell-animation-holders.md](systems/spell-animation-holders.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Summon Spell Helper | [systems/summon-spell-helper.md](systems/summon-spell-helper.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Unused Summon Template | [systems/unused-summon-template.md](systems/unused-summon-template.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Vfx Client Payloads | [systems/vfx-client-payloads.md](systems/vfx-client-payloads.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Wizard Spell Combo Ai | [systems/wizard-spell-combo-ai.md](systems/wizard-spell-combo-ai.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Entity Type Boss Like Entities | [tags/entity_type-boss_like_entities.md](tags/entity_type-boss_like_entities.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Entity Type Mana Rend Whitelist | [tags/entity_type-mana_rend_whitelist.md](tags/entity_type-mana_rend_whitelist.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Entity Type Mana Steal Whitelist | [tags/entity_type-mana_steal_whitelist.md](tags/entity_type-mana_steal_whitelist.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Hydro Focus | [tags/item-hydro_focus.md](tags/item-hydro_focus.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Hydro Runes | [tags/item-hydro_runes.md](tags/item-hydro_runes.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Hydro Upgrade Orbs | [tags/item-hydro_upgrade_orbs.md](tags/item-hydro_upgrade_orbs.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Ritual Focus | [tags/item-ritual_focus.md](tags/item-ritual_focus.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Ritual Runes | [tags/item-ritual_runes.md](tags/item-ritual_runes.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Ritual Upgrade Orbs | [tags/item-ritual_upgrade_orbs.md](tags/item-ritual_upgrade_orbs.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Technomancy Focus | [tags/item-technomancy_focus.md](tags/item-technomancy_focus.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Technomancy Runes | [tags/item-technomancy_runes.md](tags/item-technomancy_runes.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Item Technomancy Upgrade Orbs | [tags/item-technomancy_upgrade_orbs.md](tags/item-technomancy_upgrade_orbs.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Spell Slash Like Spell | [tags/spell-slash_like_spell.md](tags/spell-slash_like_spell.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Spell Stomp Like Spell | [tags/spell-stomp_like_spell.md](tags/spell-stomp_like_spell.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Dome Shake Coordination | [vfx-runtime/dome-shake-coordination.md](vfx-runtime/dome-shake-coordination.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Impact Aberration Visual Dispatch | [vfx-runtime/impact-aberration-visual-dispatch.md](vfx-runtime/impact-aberration-visual-dispatch.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Ribbon Attachment Tracking | [vfx-runtime/ribbon-attachment-tracking.md](vfx-runtime/ribbon-attachment-tracking.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Roar Notification Routing | [vfx-runtime/roar-notification-routing.md](vfx-runtime/roar-notification-routing.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Trail Manager Tick Lifecycle | [vfx-runtime/trail-manager-tick-lifecycle.md](vfx-runtime/trail-manager-tick-lifecycle.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |

## Subpastas

| Catálogo | Subpasta | Fichas catalogadas / observadas | Contratos estáticos | Índice |
|---|---|---:|---:|---|
| ✅ | Attachments | 1/1 (100.0%) | 1 | [Abrir índice](attachments/INDEX.md) |
| ✅ | Attributes | 19/19 (100.0%) | 19 | [Abrir índice](attributes/INDEX.md) |
| ✅ | Config | 6/6 (100.0%) | 6 | [Abrir índice](config/INDEX.md) |
| ✅ | Damage Types | 3/3 (100.0%) | 3 | [Abrir índice](damage-types/INDEX.md) |
| ✅ | Examples | 28/28 (100.0%) | 28 | [Abrir índice](examples/INDEX.md) |
| ✅ | Mixins | 2/2 (100.0%) | 2 | [Abrir índice](mixins/INDEX.md) |
| ✅ | Particles | 1/1 (100.0%) | 1 | [Abrir índice](particles/INDEX.md) |
| ✅ | Payloads | 8/8 (100.0%) | 8 | [Abrir índice](payloads/INDEX.md) |
| ✅ | Rarities | 8/8 (100.0%) | 8 | [Abrir índice](rarities/INDEX.md) |
| ✅ | Schools | 3/3 (100.0%) | 3 | [Abrir índice](schools/INDEX.md) |
| ✅ | Systems | 24/24 (100.0%) | 24 | [Abrir índice](systems/INDEX.md) |
| ✅ | Tags | 14/14 (100.0%) | 14 | [Abrir índice](tags/INDEX.md) |
| ✅ | Vfx Runtime | 5/5 (100.0%) | 5 | [Abrir índice](vfx-runtime/INDEX.md) |

## Critério do ✅

**Catálogo:** fichas cobertas por fechamento validado de fonte/artefato no manifesto alfabético, ou por certificado técnico individual. O ✅ de uma subpasta cobre apenas seu recorte; o provider exige prova de escopo fechado.

**Contrato estático:** somente fichas individualmente auditadas no manifesto [PERK-READY-CERTIFICATIONS.json](../../meta/PERK-READY-CERTIFICATIONS.json) recebem ✅ nessa coluna, exigindo identidade, comportamento, parâmetros, targeting, custos, boundary de integração e validação documentados. Hook inseguro ou desconhecido nunca é presumido. Hooks e QA exigem seus próprios estados verificados no certificado, sem promoção a partir do catálogo.

Arquivos técnicos de apoio e inventários agregados continuam relevantes, mas não são contabilizados como objetos concluídos. O algoritmo deve ser revisado por provider antes de declarar universo fechado.
