# example_staff — item de exemplo Ace's Spell Utils 1.2.7.2

**Item ID real:** `aces_spell_utils:example_staff` · **Categoria:** PresetImbueStaffItem · **Estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Identidade e contrato de execução

- [`ExampleItemRegistry.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ExampleItemRegistry.java): registro `DeferredRegister.Items` da entrada; o mod chama `ExampleItemRegistry.register(modEventBus)` inclusive em produção, independente da aba criativa dev-only.
- [Classe concreta `items/example/items/misc/ExamplePresetStaffItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/misc/ExamplePresetStaffItem.java) e classes-base do Iron's/Ace referenciadas nela.
- **Comportamento/parametrização demonstrados:** Presets `SpellRegistry.BLACK_HOLE_SPELL` nível **6** e `SpellRegistry.STARFALL_SPELL` nível **10** no construtor; rarity `cosmic` e equipamento com tier `ASStaffTier.EXAMPLE_STAFF`. O container é propriedade do Iron's via classe-base `PresetImbueStaffItem`.
- **Targeting, range, duração, projétil, cooldown, mana:** Staff com spells predefinidos do Iron's; alcance, mana, duração e cooldown dependem de Black Hole/Starfall e da versão host, não do registro Ace.
- **Riscos de integração e causalidade:** Não confundir níveis preset com unlock global nem registrar novos spells com esses nomes.

## Proveniência, autoridade e verificações

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; source version `1.2.7.2-1.21.1`. JAR registrado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, **não confrontado com bytecode**. Build upstream usa dependência literal Iron's 3.16.2, modpack físico registra 3.16.4. **QA:** confirmar ItemRegistry no JAR, presença no server/client, tags e equip slot reais, eventos, dano final, custos/cooldowns e artefatos VFX onde aplicável. Black Arcana mantém autoridade sobre runtime próprio; RPG Skill Tree gates/perks via contrato real; eventos e recursos do Iron's permanecem host-owned.

**`physical_qa=NOT_TESTED`; `mutating_hook=NOT_VERIFIED`.** Não é um spell standalone registrado na Ace.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ExamplePresetStaffItem extends PresetImbueStaffItem, registro aces_spell_utils:example_staff em production.
- **Causalidade:** Construtor fornece equipment(1).fireResistant().rarity(COSMIC).attributes(ExtendedSwordItem.createAttributes(ASStaffTier.EXAMPLE_STAFF)) e dois SpellDataRegistryHolder. Host factory atribui modifiers MAINHAND. Base resolve holders e inicializa recipiente ausente, sem substituir existente.
- **Parâmetros:** ATTACK_DAMAGE 1.5F, ATTACK_SPEED -2.5F ADD_VALUE; ENDER_SPELL_POWER 0.15F, MANA_REGEN 0.1F, COOLDOWN_REDUCTION 0.10F ADD_MULTIPLIED_BASE; MANA_STEAL 0.10F ADD_VALUE. BLACK_HOLE_SPELL 6, STARFALL_SPELL 10, capacidade 2, wheel=true, mustEquip=false, slots locked; host StaffItem encantabilidade 20.
- **Targeting:** Mainhand para modifiers; stack para recipiente. Targeting e geometria das spells pertencem a Iron's.
- **Custos:** Nenhum cast ou mana cost executado pelo construtor; não transformar mana steal ou cooldown reduction em resultado automático.
- **Estado, autoria e integração:** Reuso de ../systems/imbue-staves.md e ../attributes/mana_steal.md; presets não são unlock global; não duplicar cast ou bônus. NO_MUTATION.
- **Reprodução:** [ExamplePresetStaffItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/misc/ExamplePresetStaffItem.java), [ASStaffTier.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/staves/ASStaffTier.java). Classe concreta relida no pin Ace e SHA-256 conferido no manifesto; hash da ficha anterior confirmado. Registro production e classes-base certificados reaproveitados. ASStaffTier SHA-256 conferido; host https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/ExtendedSwordItem.java e https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/item/weapons/StaffItem.java . Sem inferir execução física ou equivalência binária.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
