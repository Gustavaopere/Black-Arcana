# example_armor — ArmorMaterial de Ace's Spell Utils 1.2.7.2

**Registry ID:** `aces_spell_utils:example_armor` · **Registry:** `minecraft:armor_material` · **Status:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Registro, atributos e consumidores

[`ExampleArmorMaterialRegistry.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/armor/ExampleArmorMaterialRegistry.java) registra um `ArmorMaterial` com `DeferredRegister<ArmorMaterial>`; construtor `AcesSpellUtils` chama `ExampleArmorMaterialRegistry.register(modEventBus)` inclusive em production.

- Defense por slot: `HELMET=4`, `CHESTPLATE=9`, `LEGGINGS=7`, `BOOTS=4`.
- Enchantment value: `25`; equip sound `SoundEvents.ARMOR_EQUIP_NETHERITE`.
- Repair ingredient: `ItemRegistry.MITHRIL_INGOT` do Iron's.
- Toughness `3`; knockback resistance `0.1`.
- Texture `ArmorMaterial.Layer(AcesSpellUtils.id("example_armor"))`.
- Consumidor: [`ExampleWarlockArmorItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/armor/ExampleWarlockArmorItem.java), registrado para os quatro slots em `ExampleItemRegistry`.

**Targeting:** jogador que equipa as peças consumidoras; material não executa cast, dano, projétil ou buff autônomo nem fixa mana/cooldown/duração. Não equivale ao conjunto de quatro items e não deve ser contado como um quinto item de armadura.

## QA e ownership

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; JAR físico documentado `aces_spell_utils-1.2.7.2-1.21.1.jar` SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, paridade de bytecode não comprovada. Build source usa Iron's 3.16.2 e modlist atual 3.16.4. Validar registro do material, armor values, reparo e consistência em servidor. Black Arcana não toma posse desse ArmorMaterial; RPG Skill Tree progressão só por hook real. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** aces_spell_utils:example_armor, registry minecraft:armor_material; DeferredHolder EXAMPLE_ARMOR, ExampleArmorMaterialRegistry.register(IEventBus) chamado por AcesSpellUtils em production.
- **Causalidade:** register(String,EnumMap,int,Holder<SoundEvent>,Supplier<Ingredient>,float,float) cria ArmorMaterial com Layer de resource ID do material. warlockArmorMap() chama makeArmorMap(4,9,7,4); mapa inclui HELMET,CHESTPLATE,LEGGINGS,BOOTS, não BODY. ExampleWarlockArmorItem usa holder em quatro factories concretas.
- **Parâmetros:** Defesa por tipo: 4/9/7/4 na ordem helmet/chestplate/leggings/boots; enchantmentValue 25, toughness 3, knockbackResistance 0.1F; reparo supplier Ingredient.of(ItemRegistry.MITHRIL_INGOT.get()), som ARMOR_EQUIP_NETHERITE, layer aces_spell_utils:example_armor. Não atribuir valor BODY nem declarar que supplier já executou.
- **Targeting:** Material não se equipa sozinho; consumidores aplicam no slot correspondente. Não define alvo ofensivo, AOE ou hitbox.
- **Custos:** Material não define cast, mana cost, cooldown, dano ou duração; durabilidade das peças deriva de factories de Item, não do ArmorMaterial.
- **Estado, autoria e integração:** Material registrado compartilhado por peças, não item equipável ou cast. Fronteira registry/holder e getter de defesa; sem mutador homologado. Verificar material, reparo e stacking reais; NO_MUTATION.
- **Reprodução:** [AcesSpellUtils.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java), [ExampleItemRegistry.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ExampleItemRegistry.java), [ExampleArmorMaterialRegistry.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/armor/ExampleArmorMaterialRegistry.java), [ExampleWarlockArmorItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/armor/ExampleWarlockArmorItem.java). Quatro fontes Ace textuais relidas, SHA-256 conferidos com manifesto, hash da ficha anterior confirmado. Reuso dos contratos de GeoArmor e layer já certificados. Documentação NeoForge 1.21.1: https://github.com/neoforged/Documentation/blob/main/versioned_docs/version-1.21.1/items/tools.md . Host ItemPropertiesHelper: https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/util/ItemPropertiesHelper.java . Sem inferir equivalência binária ou execução física.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
