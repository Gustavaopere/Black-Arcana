# example_imbue_staff — item de exemplo Ace's Spell Utils 1.2.7.2

**Item ID real:** `aces_spell_utils:example_imbue_staff` · **Categoria:** ImbueableStaffItem · **Estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Identidade e contrato de execução

- [`ExampleItemRegistry.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ExampleItemRegistry.java): registro `DeferredRegister.Items` da entrada; o mod chama `ExampleItemRegistry.register(modEventBus)` inclusive em produção, independente da aba criativa dev-only.
- [Classe concreta `items/example/items/staves/ExampleImbueStaffItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/staves/ExampleImbueStaffItem.java) e classes-base do Iron's/Ace referenciadas nela.
- **Comportamento/parametrização demonstrados:** Construtor usa `ASStaffTier.EXAMPLE_STAFF_TWO` e rarity `forbidden`; classe-base inicializa `ISpellContainer.create(1,true,false)` no ItemStack quando ainda não existe container.
- **Targeting, range, duração, projétil, cooldown, mana:** Um slot de spell imbuível; conteúdo concreto inserido pelo consumidor, não existe spell preset demonstrado nesta subclasse.
- **Riscos de integração e causalidade:** Não inferir spells, damage, range, custo ou cooldown a partir do nome da staff; armazenamento host é autoridade.

## Proveniência, autoridade e verificações

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; source version `1.2.7.2-1.21.1`. JAR registrado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, **não confrontado com bytecode**. Build upstream usa dependência literal Iron's 3.16.2, modpack físico registra 3.16.4. **QA:** confirmar ItemRegistry no JAR, presença no server/client, tags e equip slot reais, eventos, dano final, custos/cooldowns e artefatos VFX onde aplicável. Black Arcana mantém autoridade sobre runtime próprio; RPG Skill Tree gates/perks via contrato real; eventos e recursos do Iron's permanecem host-owned.

**`physical_qa=NOT_TESTED`; `mutating_hook=NOT_VERIFIED`.** Não é um spell standalone registrado na Ace.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ExampleImbueStaffItem extends ImbueableStaffItem, registro aces_spell_utils:example_imbue_staff em production.
- **Causalidade:** Construtor fornece ItemPropertiesHelper.equipment(1).fireResistant().rarity(FORBIDDEN).attributes(ExtendedSwordItem.createAttributes(ASStaffTier.EXAMPLE_STAFF_TWO)); base inicializa recipiente ausente. Host ExtendedSwordItem.createAttributes cria ADD_VALUE damage/speed e additional attributes para EquipmentSlotGroup.MAINHAND.
- **Parâmetros:** ATTACK_DAMAGE 1.5F e ATTACK_SPEED -2.5F ADD_VALUE; SPELL_RESIST 0.15F, SPELL_POWER 0.1F, COOLDOWN_REDUCTION 0.10F ADD_MULTIPLIED_BASE; MANA_REND 0.10F ADD_VALUE. Host StaffItem isEnchantable=true, enchantmentValue=20, hasCustomRendering=false. Recipiente vazio create(1,true,false).
- **Targeting:** Mainhand para modifiers; stack para recipiente. Não define alvo, raio ou projétil de spell.
- **Custos:** Sem cast próprio, mana/cooldown reais do host; COOLDOWN_REDUCTION é coeficiente de atributo não desconto garantido.
- **Estado, autoria e integração:** Reuso de ../systems/imbue-staves.md, ../attributes/mana_rend.md. Não duplicar modifiers/slots; condições do cast e settlement ficam no host. NO_MUTATION.
- **Reprodução:** [ExampleImbueStaffItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/staves/ExampleImbueStaffItem.java), [ASStaffTier.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/staves/ASStaffTier.java). Classe concreta relida no pin Ace e SHA-256 conferido no manifesto; hash da ficha anterior confirmado. Registro production e classes-base certificados reaproveitados. ASStaffTier SHA-256 conferido; host https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/ExtendedSwordItem.java e https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/item/weapons/StaffItem.java . Sem inferir execução física ou equivalência binária.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
