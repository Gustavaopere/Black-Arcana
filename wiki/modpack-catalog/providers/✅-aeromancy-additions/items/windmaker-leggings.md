# Windmaker Leggings

- Provider: **SnackPirate's Aeromancy Additions**, `aero_additions` `1.2.8`.
- Identidade: `aero_additions:windmaker_leggings`.
- Superfície: armadura registrada (`WindmakerRobeItem`); contribuição ao contador estrito de spells: **0**.

**Teto de evidência:** fonte imutável `ae282b32d25ad76ef8d01c637ec05566a767ae4c`; presença do contrato no JAR oficial de publicação `8251034` quando indicada. O JAR publisher tem 753884 bytes, SHA-1 `dee32c9fa84a9b3796e39846608f8f77591ea56f` e SHA-256 `b2dad354467a2cf1a92519ba68c8e2c32807a976d7b235132d625b7f0f90eea8`. Isso não comprova igualdade com o JAR instalado: o checksum histórico instalado tem 35 caracteres inválidos e permanece **`NOT_VERIFIED`**. [Contrato comum](../SOURCE-CONTRACTS-1.2.8.md) · [fechamento](../SOURCE-CATALOG-CLOSURE-1.2.8.md).

## Slot, material e atributos

Registro ativo com `ArmorItem.Type.LEGGINGS`, slot **LEGS**, helper `equipment(1)` e durabilidade explícita **`ArmorItem.Type.LEGGINGS.getDurability(37)`**. Aero seleciona material host **`ArmorMaterialRegistry.SCHOOL`** e `schoolAttributes(WIND_SPELL_POWER)`, sem declarar material de armadura próprio. O campo Java chama-se `WINDMAKER_SKIRT`, mas o item é **`aero_additions:windmaker_leggings`** e a receita é **`minecraft:windmaker_skirt`**. Não existe registro de item `aero_additions:windmaker_skirt`.

**Contrato host separado, Iron's 3.16.3** no pin `e4056af90302d37eb1739f5ff05020b020e6e252`: esta peça dá **+6 Armor**, **+0 Armor Toughness**, nenhum bônus positivo de Knockback Resistance, **+125 Max Mana** (`ADD_VALUE`), **+0.10 Wind Spell Power** e **+0.05 Spell Power** (ambos `ADD_MULTIPLIED_BASE`), somente no slot **LEGS**. O material SCHOOL tem enchantment value **20**, som de equipar couro e ingrediente de reparo **`irons_spellbooks:magic_cloth`**. O build Aero declara host 3.16.1; estes números do host 3.16.3 não são prova de compatibilidade executada.

IDs dos modificadores host: Armor/Toughness usam `minecraft:armor.{nome do tipo}`; o helper de atributos produz `irons_spellbooks:{nome do slot}_max_mana_modifier`, `irons_spellbooks:{nome do slot}_wind_spell_power_modifier` e `irons_spellbooks:{nome do slot}_spell_power_modifier`. Quatro peças distintas somam **+500 Max Mana**, **+0.40 Wind** e **+0.20 potência geral**; bases 1 sem outras contribuições resultam em produto de potência **1.4×1.2=1.68**, antes do multiplicador de config do spell. Isso não é +68% para toda mecânica: cada spell precisa efetivamente consumir `getSpellPower`.

Não há spell preset nem componente de spell_container no resultado JSON desta peça. Embora todas as peças estendam `ImbuableChestplateArmorItem`, o host inspecionado inicializa container somente em **CHESTPLATE**; não inferir slot de imbuing nesta peça.

## Aquisição e Flight

Receita publicada **`minecraft:windmaker_skirt`**, `minecraft:smithing_transform`: template **1 `aero_additions:wind_rune`**, base **1 `irons_spellbooks:wizard_leggings`**, **addition `[]`** (sem ingrediente adicional), resultado **1 `aero_additions:windmaker_leggings`**. O recipe ID usa namespace **minecraft** porque o source chama `save` com string sem namespace; isso não muda ownership do item. Advancement de receita usa Wind Rune. As antigas receitas shaped de Magic Cloth estão **comentadas** e não são rotas adicionais ativas.

Tags publicadas: `minecraft:{categoria de armadura do slot}`, `minecraft:enchantable/{categoria do slot}` e **`aero_additions:flight_light`**. FlightEffect atribui peso **0** ao slot desta peça; vestir a peça não aplica Flight. Renderer comum `GenericCustomArmorRenderer<WindmakerArmorModel>` usa a geometria Windmaker Robes, textura de armadura e animação wizard do provider. Não há bonus de conjunto extra declarado no Aero.

**Localizadores provider:** [AAItems.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/item/AAItems.java#L55-L55) · [WindmakerRobeItem.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/item/WindmakerRobeItem.java#L17-L28) · [WindmakerArmorModel.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/entity/armor/WindmakerArmorModel.java#L9-L23) · [AARecipes.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/data/AARecipes.java#L21-L57) · [windmaker_skirt.json](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/generated/resources/data/minecraft/recipe/windmaker_skirt.json#L1-L14) · [windmaker_skirt.json](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/generated/resources/data/minecraft/advancement/recipes/combat/windmaker_skirt.json#L1-L32) · [AAItemTags.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/data/AAItemTags.java#L38-L58).

**Localizadores host distintos:** [ExtendedArmorItem.java — Iron's 3.16.3](https://github.com/iron431/irons-spells-n-spellbooks/blob/e4056af90302d37eb1739f5ff05020b020e6e252/src/main/java/io/redspace/ironsspellbooks/item/armor/ExtendedArmorItem.java#L35-L70) · [ImbuableChestplateArmorItem.java — Iron's 3.16.3](https://github.com/iron431/irons-spells-n-spellbooks/blob/e4056af90302d37eb1739f5ff05020b020e6e252/src/main/java/io/redspace/ironsspellbooks/item/armor/ImbuableChestplateArmorItem.java#L17-L28) · [ArmorMaterialRegistry.java — Iron's 3.16.3](https://github.com/iron431/irons-spells-n-spellbooks/blob/e4056af90302d37eb1739f5ff05020b020e6e252/src/main/java/io/redspace/ironsspellbooks/registries/ArmorMaterialRegistry.java#L54-L60) · [ArmorMaterialRegistry.java — Iron's 3.16.3](https://github.com/iron431/irons-spells-n-spellbooks/blob/e4056af90302d37eb1739f5ff05020b020e6e252/src/main/java/io/redspace/ironsspellbooks/registries/ArmorMaterialRegistry.java#L115-L126) · [AttributeContainer.java — Iron's 3.16.3](https://github.com/iron431/irons-spells-n-spellbooks/blob/e4056af90302d37eb1739f5ff05020b020e6e252/src/main/java/io/redspace/ironsspellbooks/item/weapons/AttributeContainer.java#L10-L14).

**Consumo e QA:** Black Arcana/RPG pode catalogar esta superfície; mudanças de perks precisam de consumidor real e validação causal. Hook/adaptação **`NOT_VERIFIED`**; execução cliente/servidor, configuração efetiva e composição no modpack **`NOT_TESTED`**; **contrato estático de fonte certificado**. Valores descritos são contratos de fonte/dados publicados, sem homologação de gameplay.

## Certificação estática individual — fonte fixada 1.2.8

- Identidade: AAItems windmaker_leggings, WindmakerRobeItem e material SCHOOL host.
- Comportamento: Passivos da peça equipada e peso zero em Flight; sem container de imbuing inicializado no slot.
- Parâmetros: Durability getDurability(37); host +6 Armor, +125 Mana, +0.10 Wind e +0.05 Spell Power, sem toughness positivo.
- Targeting: Atributos exclusivamente no slot LEGS; não concede Flight por vestir.
- Custos: Smithing minecraft:windmaker_skirt: 1 Wind Rune, 1 wizard_leggings, addition vazia; sem cast gratuito.
- Integração: SchoolAttributes, ImbuableChestplateArmorItem e renderer host; sem bônus de set extra Aero.

`PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` — revisão `ae282b32d25ad76ef8d01c637ec05566a767ae4c`, publisher 8251034, ficha confrontada com a fonte e vinculada ao manifesto. Contratos de host separados; não afirma equivalência dos corpos compilados. `NO_MUTATION`, `fail-closed`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `installed_artifact_identity=NOT_VERIFIED`.
