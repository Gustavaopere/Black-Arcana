# ImbueableStaffItem e PresetImbueStaffItem

**Provider:** Ace's Spell Utils `1.2.7.2-1.21.1` · **tipo:** família de API/runtime compartilhado · **estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Identidade técnica e fonte

- [`ImbueableStaffItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/staves/ImbueableStaffItem.java) — `items/staves/ImbueableStaffItem.java`
- [`PresetImbueStaffItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/staves/PresetImbueStaffItem.java) — `items/staves/PresetImbueStaffItem.java`

Pin oficial: `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`. Artefato registrado na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`; **paridade de bytecode não comprovada nesta tranche**.

## Fluxo causal, estado e parâmetros

`ImbueableStaffItem extends StaffItem implements IPresetSpellContainer`: stack nulo retorna; exige `stack.getItem() instanceof StaffItem` e ausência de container para gravar `ISpellContainer.create(1, true, false)` por `ISpellContainer.set`. É um slot vazio com wheel true e mustEquip false; o container não executa a spell.

`PresetImbueStaffItem` recebe `SpellDataRegistryHolder[]`. `getSpells()` resolve uma lista lazy compartilhada pelo singleton Item, depois zera os holders. Com stack não nulo e sem container, cria `ISpellContainer.create(spells.size(), true, false).mutableCopy()`, adiciona cada spell/nível com **locked=true** e grava o component `ComponentRegistry.SPELL_CONTAINER` imutável. A capacidade é o número de presets; wheel true/mustEquip false são flags do container, sem provar que o host encontra o item em qualquer slot do inventário.

Containers existentes são preservados; não há migração automática, reset nem side-check explícito nestes inicializadores. Não mutar o cache global como perk por jogador. QA pendente: novo/preexistente/null, count/locked, mão e equipamento, cópia/save+load e compatibilidade do casting implement herdado de `StaffItem` com o host efetivo.

## Targeting, geometria, custos e duração

O ItemStack do cajado e spells definidos por quem registra o item, não um cast ou seleção de alvo nativos desta API. A quantidade de slots observada para ImbueableStaffItem é 1; não extrapolar para Preset.

Não há **um registro de `AbstractSpell` próprio** para esta família de helpers. Mana, cooldown, duração, spell level, raio de efeito, damage type, projectile size e consumo dependem da classe consumidora ou de Iron's; somente os parâmetros concretamente declarados acima pertencem ao helper.

## Limites de integração e segurança

Não atribuir staffId, spells, mana, damage, range e cooldown sem classe concreta. Alterar container por UI/perk requer integração com os componentes reais Iron's no host 3.16.4, sem segunda representação de slots.

**Black Arcana** permanece autoridade sobre seus próprios casts, domains, rituais, Strain, Corruption e WorldEffectPolicy; **Iron's** permanece autoridade de recursos/casting host; **RPG Skill Tree** apenas de progressão/gates por contrato comprovado. Não duplicar execução de provider. O `build.gradle` do source fixa a dependência Iron's `3.16.2`; a modlist atual declara `3.16.4`. Não há comprovação de compilação/teste desse conjunto de versões.

**Evidência/QA:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Paridade binária, ordenação física dos eventos, datapack/config e QA cliente/servidor não verificados; limites estáticos abaixo. **+0 magias semânticas.**

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ImbueableStaffItem e PresetImbueStaffItem extends StaffItem implements IPresetSpellContainer.
- **Causalidade:** Base initializeSpellContainer(ItemStack) exige não null, StaffItem e ausência de container; preset exige não null e ausência de container, resolve holders lazy, adiciona cada spell e grava componente imutável.
- **Parâmetros:** Base create(1,true,false), preset create(spells.size(),true,false). addSpellAtIndex host exige índice válido, slot vazio e ausência da mesma spell; entradas repetidas são rejeitadas, retorno ignorado, portanto capacidade da lista não garante igual número de slots ativos. locked=true; nível do holder, sem clamp Ace. Lista vazia cria capacidade zero.
- **Targeting:** ItemStack do staff; nenhum inimigo, alcance, LOS, área ou projétil próprios.
- **Custos:** Nenhum cast ou custo neste inicializador. StaffItem e host governam uso posterior.
- **Estado, autoria e integração:** Host ItemStackMixin injeta na cauda de <init>(ItemLike,int,PatchedDataComponentMap); ISpellContainer.isSpellContainer exige stack não vazio e componente presente. SpellContainer.CODEC e STREAM_CODEC definem slots/flags; cache de holders resolvidos é por Item. Não alterar cache ou duplicar container/cast; NO_MUTATION, fail-closed.
- **Reprodução:** [ImbueableStaffItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/staves/ImbueableStaffItem.java), [PresetImbueStaffItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/staves/PresetImbueStaffItem.java). Fontes Ace textuais relidas e SHA-256 comparados com manifesto; hash da ficha anterior conferido. Para recipientes, host oficial 3.16.4: api/spells/ISpellContainer.java, capabilities/magic/SpellContainer.java, api/registry/SpellDataRegistryHolder.java, mixin/ItemStackMixin.java, no pin https://github.com/iron431/Irons-Spells-n-Spellbooks/tree/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks. Sem afirmar igualdade binária ou QA.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
