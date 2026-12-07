# Tempest Blade / Wind Sword

- Provider: **SnackPirate's Aeromancy Additions**, `aero_additions` `1.2.8`.
- Identidade: `aero_additions:wind_sword`.
- Superfície: item registrado (`MagicSwordItem`, Iron's); contribuição ao contador estrito de spells: **0**.

**Teto de evidência:** fonte imutável `ae282b32d25ad76ef8d01c637ec05566a767ae4c`; presença do contrato no JAR oficial de publicação `8251034` quando indicada. O JAR publisher tem 753884 bytes, SHA-1 `dee32c9fa84a9b3796e39846608f8f77591ea56f` e SHA-256 `b2dad354467a2cf1a92519ba68c8e2c32807a976d7b235132d625b7f0f90eea8`. Isso não comprova igualdade com o JAR instalado: o checksum histórico instalado tem 35 caracteres inválidos e permanece **`NOT_VERIFIED`**. [Contrato comum](../SOURCE-CONTRACTS-1.2.8.md) · [fechamento](../SOURCE-CATALOG-CLOSURE-1.2.8.md).

## Arma e preset

`AAItems` fornece **Tiers.DIAMOND**, helper `equipment(1)`, raridade **EPIC**, durabilidade `Tiers.DIAMOND.getUses()` e atributos explícitos em **MAINHAND**: **+4 Attack Damage**, **−2 Attack Speed**, **+1.5 Attack Knockback** (`ADD_VALUE`), mais **+0.10 Wind Spell Power** (`ADD_MULTIPLIED_BASE`). IDs de dano/velocidade são os `Item.BASE_ATTACK_*_ID`; potência usa `aero_additions:wind_sword_power`; knockback usa `aero_additions:wind_sword_kb`. São valores de modificadores, não dano final da entidade; o tier Diamond não autoriza somar outro bônus de dano à tabela explícita.

Preset **`aero_additions:wind_blade` nível 10**. O resultado de receita publicado confirma container de **1 slot**, índice **0**, **`locked=true`**, `mustEquip=false`, `spellWheel=true`. O host 3.16.3 `MagicSwordItem.initializeSpellContainer` constrói a mesma forma quando não existe container; essa evidência de host é separada do build Aero 3.16.1. `mustEquip=false` é flag do container, não prova de todos os caminhos de seleção/uso em inventário.

[Wind Blade](../spells/wind-blade.md) permanece um cast host com cooldown default **1s**, instantâneo, coeficientes provider mana **10 + 2 por nível adicional**, power **12 + 1 por nível adicional**, dano **0.5×getSpellPower(L,caster)**. Pela fórmula host 3.16.3, no preset X o custo é **28×manaMultiplier**, truncado a inteiro, e o dano bruto **10.5×SpellPower×WindPower×configPowerMultiplier**, antes de resistência/hit. O item não cria cast grátis nem ignora cooldown.

## Receita e tags

Receita publicada **`aero_additions:wind_sword`**, shaped, produz **1**: ` BR` / ` WB` / `B  `; **3 Breeze Rods + 1 `irons_spellbooks:weapon_parts` + 1 Wind Rune**. Criterion de unlock usa Weapon Parts. Nome traduzido **Tempest Blade** e variável Java `WIND_SWORD` apontam ao mesmo registro. Tags publicadas **`minecraft:swords`**, **`c:tools/melee_weapon`**, **`aero_additions:flight_light`**; FlightEffect computa peso **0** para seu slot, sem conceder Flight. Textura animada/modelo são apresentação, sem spell adicional.

**Localizadores provider:** [AAItems.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/item/AAItems.java#L58-L67) · [AALang.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/data/AALang.java#L56-L59) · [AARecipes.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/data/AARecipes.java#L69-L77) · [wind_sword.json](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/generated/resources/data/aero_additions/recipe/wind_sword.json#L1-L39) · [wind_sword.json](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/generated/resources/data/aero_additions/advancement/recipes/combat/wind_sword.json#L1-L32) · [WindBladeSpell.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/spells/wind_blade/WindBladeSpell.java#L25-L41) · [WindBladeSpell.java](https://github.com/snackerpirater/aero-additions/blob/ae282b32d25ad76ef8d01c637ec05566a767ae4c/src/main/java/com/snackpirate/aeromancy/spells/wind_blade/WindBladeSpell.java#L69-L71).

**Localizadores host distintos:** [MagicSwordItem.java — Iron's 3.16.3](https://github.com/iron431/irons-spells-n-spellbooks/blob/e4056af90302d37eb1739f5ff05020b020e6e252/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/MagicSwordItem.java#L18-L41) · [AbstractSpell.java — Iron's 3.16.3](https://github.com/iron431/irons-spells-n-spellbooks/blob/e4056af90302d37eb1739f5ff05020b020e6e252/src/main/java/io/redspace/ironsspellbooks/api/spells/AbstractSpell.java#L160-L166) · [AbstractSpell.java — Iron's 3.16.3](https://github.com/iron431/irons-spells-n-spellbooks/blob/e4056af90302d37eb1739f5ff05020b020e6e252/src/main/java/io/redspace/ironsspellbooks/api/spells/AbstractSpell.java#L211-L225).

**Consumo e QA:** Black Arcana/RPG pode catalogar esta superfície; mudanças de perks precisam de consumidor real e validação causal. Hook/adaptação **`NOT_VERIFIED`**; execução cliente/servidor, configuração efetiva e composição no modpack **`NOT_TESTED`**; **contrato estático de fonte certificado**. Valores descritos são contratos de fonte/dados publicados, sem homologação de gameplay.

## Certificação estática individual — fonte fixada 1.2.8

- Identidade: AAItems WIND_SWORD, MagicSwordItem e recipe publicado.
- Comportamento: Preset Wind Blade X locked e atributos MAINHAND.
- Parâmetros: Tier Diamond, EPIC, +4 dano, -2 velocidade, +1.5 knockback, +0.1 Wind; 1 slot no host.
- Targeting: MAINHAND para atributos; container mustEquip=false não comprova todos os caminhos de cast.
- Custos: 3 Breeze Rods + Weapon Parts + Wind Rune; Wind Blade X 28 vezes manaMultiplier no host.
- Integração: Host MagicSwordItem inicializa container; não presume cast gratuito ou hook de dano.

`PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` — revisão `ae282b32d25ad76ef8d01c637ec05566a767ae4c`, publisher 8251034, ficha confrontada com a fonte e vinculada ao manifesto. Contratos de host separados; não afirma equivalência dos corpos compilados. `NO_MUTATION`, `fail-closed`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `installed_artifact_identity=NOT_VERIFIED`.
