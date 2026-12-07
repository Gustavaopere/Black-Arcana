# example_gun — objeto demonstrativo de Ace's Spell Utils 1.2.7.2

**Registry ID:** `aces_spell_utils:example_gun` · **Status:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Implementação e parâmetros específicos

- [Registro em `ExampleItemRegistry`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ExampleItemRegistry.java) invocado em produção pelo construtor do mod; creative tab separadamente dev-only.
- [Classe concreta `items/example/items/weapons/ExampleGunItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ExampleGunItem.java); consumidor relevante nas bases de Ace/Iron's.
- **Comportamento demonstrado:** MagicGunItem com preset `BALL_LIGHTNING_SPELL` nível **10**, tier `ASWeaponTiers.EXAMPLE_GUN`, rarity Aquatic; `isHeavyGun()=true`; active/passive cooldowns getters **200 ticks** cada.
- **Targeting / range / duração / custos / tipo de dano / projétil:** `onUseItem` de Ace em `PlayerInteractEvent.RightClickItem` trata arma pesada apenas na mão principal e delega `attemptInitiateCast` à magia Iron's escolhida; não define nova bala mágica ou spell Ace.
- **Risco de integração:** Executar cast outra vez pela perk criaria double mana/cooldown; getters de cooldown do item não comprovam toda execução de runtime do host.

## Evidência e QA

Revisão `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; instalado anotado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, source/JAR parity ainda não demonstrada. Iron's na dependência source **3.16.2** e no modpack **3.16.4**, compatibilidade host não comprovada. O Black Arcana não substitui código/contratos do addon; RPG Skill Tree só progressão/gates por contrato verificado. Testar registro e fluxo real em servidor, cliente, item context, recursos, sync e efeitos aplicáveis.

`mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · **+0 magias registradas**.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ExampleGunItem extends MagicGunItem; registro production aces_spell_utils:example_gun.
- **Causalidade:** Construtor entrega EXAMPLE_GUN, equipment(1).fireResistant().rarity(AQUATIC).attributes(ExtendedSwordItem.createAttributes(tier)) e holder BALL_LIGHTNING_SPELL 10. Override isHeavyGun=true, getPassiveCooldownTicks/getActiveCooldownTicks=200; base usa getters para tooltip. Host MagicSwordItem inicializa recipiente ausente, sem sobrescrever existente.
- **Parâmetros:** Tier uses=1680, damage 7.5F, speed -3.0F, enchantmentValue 10, INCORRECT_FOR_NETHERITE_TOOL, reparo MITHRIL_INGOT. Modifiers MAINHAND: ATTACK_DAMAGE 7.5F e ATTACK_SPEED -3.0F ADD_VALUE; LIGHTNING_SPELL_POWER 0.25F, SPELL_POWER 0.1F, COOLDOWN_REDUCTION 0.10F ADD_MULTIPLIED_BASE; MAGIC_PROJECTILE_DAMAGE 0.50F e LIFE_RECOVERY 0.10F ADD_VALUE. Container create(1,true,false), preset locked; 200 ticks são getters de tooltip, não liquidação.
- **Targeting:** Mainhand para modifiers e RightClickItem heavy; selection global do host, não necessariamente Ball Lightning do item. Alcance, área, dano e projétil da spell selecionada pertencem ao host.
- **Custos:** Sem munição, cast ou custo próprio da subclasse. Handler Ace chama attemptInitiateCast, servidor host admite/cancela cast, não confirma hit. Não converter modifiers em dano final ou cooldown garantido.
- **Estado, autoria e integração:** Reuso de ../systems/magic-gun-casting.md e contratos de atributos certificados. Preset não unlock global; não duplicar cast, mana, cura ou dano. NO_MUTATION.
- **Reprodução:** [ExampleGunItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ExampleGunItem.java), [ASWeaponTiers.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ASWeaponTiers.java). Fontes Ace SHA-256 e hash anterior da ficha confrontados com manifesto. Host Iron's 3.16.4 consultado: https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/ExtendedSwordItem.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/MagicSwordItem.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/spells/AbstractSpell.java. Sem inferir equivalência binária ou execução física.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
