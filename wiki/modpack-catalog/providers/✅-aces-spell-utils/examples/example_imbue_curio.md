# example_imbue_curio — item de exemplo Ace's Spell Utils 1.2.7.2

**Item ID real:** `aces_spell_utils:example_imbue_curio` · **Categoria:** ImbueableCurioItem necklace · **Estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Identidade e contrato de execução

- [`ExampleItemRegistry.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ExampleItemRegistry.java): registro `DeferredRegister.Items` da entrada; o mod chama `ExampleItemRegistry.register(modEventBus)` inclusive em produção, independente da aba criativa dev-only.
- [Classe concreta `items/example/items/curios/ExampleImbueCurioItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/curios/ExampleImbueCurioItem.java) e classes-base do Iron's/Ace referenciadas nela.
- **Comportamento/parametrização demonstrados:** `Curios.NECKLACE_SLOT`, rarity `arid`; classe-base inicializa um slot. `getAttributeModifiers`: `FIRE_SPELL_POWER +0.10 ADD_MULTIPLIED_BASE`, `SPELL_RES_PENETRATION +0.25 ADD_VALUE`, `ATTACK_SPEED +0.05 ADD_MULTIPLIED_BASE`.
- **Targeting, range, duração, projétil, cooldown, mana:** ItemCurio, player equipado; não cria spell nem aplica ataque direto sem consumidor.
- **Riscos de integração e causalidade:** A penetração da Ace tem fórmula própria dependente do evento de SpellDamage; não converter `+0.25` em 25% de dano sem pipeline host.

## Proveniência, autoridade e verificações

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; source version `1.2.7.2-1.21.1`. JAR registrado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, **não confrontado com bytecode**. Build upstream usa dependência literal Iron's 3.16.2, modpack físico registra 3.16.4. **QA:** confirmar ItemRegistry no JAR, presença no server/client, tags e equip slot reais, eventos, dano final, custos/cooldowns e artefatos VFX onde aplicável. Black Arcana mantém autoridade sobre runtime próprio; RPG Skill Tree gates/perks via contrato real; eventos e recursos do Iron's permanecem host-owned.

**`physical_qa=NOT_TESTED`; `mutating_hook=NOT_VERIFIED`.** Não é um spell standalone registrado na Ace.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ExampleImbueCurioItem extends ImbueableCurioItem, registro aces_spell_utils:example_imbue_curio em production.
- **Causalidade:** Construtor usa necklace, stack 1, fireResistant, ARID. Base cria recipiente vazio de um slot quando ausente. Override getAttributeModifiers(SlotContext,ResourceLocation,ItemStack) cria LinkedHashMultimap novo; usa id recebido em cada AttributeModifier, sem chamar super, sem condição local de slot/stack.
- **Parâmetros:** FIRE_SPELL_POWER 0.10 ADD_MULTIPLIED_BASE; SPELL_RES_PENETRATION 0.25 ADD_VALUE; ATTACK_SPEED 0.05 ADD_MULTIPLIED_BASE (double). Recipiente create(1,true,false), sem spell preset. Penetração é input, não 25% garantidos de dano.
- **Targeting:** Portador selecionado pelo sistema de equipamento Curios; nenhum alvo ofensivo ou geometria local.
- **Custos:** Sem cast/dano/cooldown/custo no getter ou initializer. Eventual spell inserida usa custos do host.
- **Estado, autoria e integração:** Reuso de ../systems/imbue-curios.md e ../attributes/spell_res_penetration.md; não duplicar modifiers, não inferir stacking ou aplicação física. NO_MUTATION.
- **Reprodução:** [ExampleImbueCurioItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/curios/ExampleImbueCurioItem.java). Classe concreta relida no pin Ace e SHA-256 conferido no manifesto; hash da ficha anterior confirmado. Registro production e classes-base certificados reaproveitados. Host Curios slot constant: https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/compat/Curios.java . Sem inferir execução física ou equivalência binária.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
