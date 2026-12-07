# example_ap_magic_sword — objeto demonstrativo de Ace's Spell Utils 1.2.7.2

**Registry ID:** `aces_spell_utils:example_ap_magic_sword` · **Status:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Implementação e parâmetros específicos

- [Registro em `ExampleItemRegistry`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ExampleItemRegistry.java) invocado em produção pelo construtor do mod; creative tab separadamente dev-only.
- [Classe concreta `items/example/items/weapons/ExampleAPMagicSwordItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ExampleAPMagicSwordItem.java); consumidor relevante nas bases de Ace/Iron's.
- **Comportamento demonstrado:** `ActiveAndPassiveAbilityMagicSwordItem`, tier `ASWeaponTiers.EXAMPLE_AP_MAGIC_SWORD`, rarity Sculk, presets `TELEKINESIS_SPELL` nível **10** e `ABYSSAL_SHROUD_SPELL` nível **10**; getters cooldown ativo/passivo **200 ticks**.
- **Targeting / range / duração / custos / tipo de dano / projétil:** SpellData e casting pertencem ao host Iron's; item traz slots com spells já registrados em Iron's, não IDs Ace.
- **Risco de integração:** Não assumir que cooldown da subclasse substitui cooldown das magias ou que a arma é um segundo spell provider.

## Evidência e QA

Revisão `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; instalado anotado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, source/JAR parity ainda não demonstrada. Iron's na dependência source **3.16.2** e no modpack **3.16.4**, compatibilidade host não comprovada. O Black Arcana não substitui código/contratos do addon; RPG Skill Tree só progressão/gates por contrato verificado. Testar registro e fluxo real em servidor, cliente, item context, recursos, sync e efeitos aplicáveis.

`mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · **+0 magias registradas**.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** Item aces_spell_utils:example_ap_magic_sword; ExampleAPMagicSwordItem extends ActiveAndPassiveAbilityMagicSwordItem; registro production em ExampleItemRegistry.
- **Causalidade:** Construtor encaminha ASWeaponTiers.EXAMPLE_AP_MAGIC_SWORD, equipment(1).fireResistant().rarity(SCULK).attributes(ExtendedSwordItem.createAttributes(tier)). Host 3.16.4 gera modifiers MAINHAND via factory; encaminha dois holders ao MagicSwordItem host, que resolve lista lazy por Item e inicializa recipiente ausente, preservando existente. Overrides getPassiveCooldownTicks() e getActiveCooldownTicks() retornam 10*20; a base Ace os consome no tooltip.
- **Parâmetros:** Tier: uses 1680, damage bonus 7.5F, speed -3.0F, enchantmentValue 10, INCORRECT_FOR_NETHERITE_TOOL, reparo MITHRIL_INGOT. Modifiers ATTACK_DAMAGE 7.5F e ATTACK_SPEED -3.0F ADD_VALUE; ELDRITCH_SPELL_POWER 0.25F e SPELL_POWER 0.1F ADD_MULTIPLIED_BASE; MAGIC_PROJECTILE_CRIT_CHANCE 0.70F e MAGIC_PROJECTILE_CRIT_DAMAGE 1.50F ADD_VALUE. Getters 200 ticks cada, não cooldown aplicado. TELEKINESIS_SPELL 10 e ABYSSAL_SHROUD_SPELL 10; create(2,true,false), slots locked; host rejeita duplicatas/índices indisponíveis.
- **Targeting:** Portador MAINHAND para modifiers; nenhum targeting, área, raio ou projétil definido pela subclasse. Targeting das duas spells é do host.
- **Custos:** Sem proc, use ou hurtEnemy implementados pela subclasse; sem cobrança de mana, cooldown real ou spawn por getter. Custo e cast das spells pertencem ao Iron's.
- **Estado, autoria e integração:** Reuso do contrato ../systems/active-passive-swords.md e dos atributos de crítico certificados. O tier fornece termos de modifier, não dano final; não duplicar bônus, cast ou Mastery. Recipiente é host-owned, sem unlock global. NO_MUTATION, fail-closed.
- **Reprodução:** [ExampleAPMagicSwordItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ExampleAPMagicSwordItem.java), [ASWeaponTiers.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ASWeaponTiers.java). Fontes textuais Ace e ficha anterior SHA-256 conferidos com manifesto. Reuso da base active-passive-swords; host https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/ExtendedSwordItem.java e https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/MagicSwordItem.java . Sem inferir execução física ou equivalência binária.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
