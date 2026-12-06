# ImbueableCurioItem e PresetImbueCurio

**Provider:** Ace's Spell Utils `1.2.7.2-1.21.1` · **tipo:** família de API/runtime compartilhado · **estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Identidade técnica e fonte

- [`ImbueableCurioItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/ImbueableCurioItem.java) — `items/curios/ImbueableCurioItem.java`
- [`PresetImbueCurio.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/PresetImbueCurio.java) — `items/curios/PresetImbueCurio.java`

Pin oficial: `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`. Artefato registrado na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`; **paridade de bytecode não comprovada nesta tranche**.

## Fluxo causal, estado e parâmetros

Ambas herdam `SimpleDescriptiveCurio` e recebem `slotIdentifier` do consumidor; não fixam slot universal. `ImbueableCurioItem` implementa `IPresetSpellContainer`: stack nulo retorna; exige `CurioBaseItem` e ausência de container antes de gravar `ISpellContainer.create(1, true, false)` por `ISpellContainer.set`.

`PresetImbueCurio` recebe `SpellDataRegistryHolder[]`; `getSpells()` resolve a lista uma vez no singleton Item e zera a referência aos holders. Com stack não nulo e sem container, cria **`ISpellContainer.create(1, true, true).mutableCopy()`**, adiciona cada preset com `addSpell(spell, level, true)` e grava `ComponentRegistry.SPELL_CONTAINER` imutável. Portanto esta base declara capacidade **1**, wheel **true**, mustEquip **true** e slots adicionados locked **true**, diferentemente dos presets de staff, cuja capacidade deriva da lista e mustEquip é false. Vários holders não autorizam presumir expansão da capacidade: o resultado de cada `addSpell` e a política de overflow pertencem ao host.

Nenhuma das bases sobrescreve container já presente, faz migração de presets, executa cast ou cobra recurso na inicialização. O cache é do Item, não estado individual do jogador; não usá-lo como armazenamento mutável de perks. QA específica pendente: stack novo/preexistente/null, equip/unequip no slot real, múltiplos presets com capacidade 1, cópia e save/load do component.

## Targeting, geometria, custos e duração

O item curio e a lista de SpellData entregues pelo addon; a seleção/nível dos spells é identificada pelo próprio consumidor, não por Ace como um novo registro.

Não há **um registro de `AbstractSpell` próprio** para esta família de helpers. Mana, cooldown, duração, spell level, raio de efeito, damage type, projectile size e consumo dependem da classe consumidora ou de Iron's; somente os parâmetros concretamente declarados acima pertencem ao helper.

## Limites de integração e segurança

O slot, possíveis spells e recursos não são universais; não criar automaticamente um cast, bônus ou mana por equipar e não duplicar os containers de Iron's.

**Black Arcana** permanece autoridade sobre seus próprios casts, domains, rituais, Strain, Corruption e WorldEffectPolicy; **Iron's** permanece autoridade de recursos/casting host; **RPG Skill Tree** apenas de progressão/gates por contrato comprovado. Não duplicar execução de provider. O `build.gradle` do source fixa a dependência Iron's `3.16.2`; a modlist atual declara `3.16.4`. Não há comprovação de compilação/teste desse conjunto de versões.

**Evidência/QA:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Paridade binária, ordenação física dos eventos, datapack/config e QA cliente/servidor não verificados; limites estáticos abaixo. **+0 magias semânticas.**

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ImbueableCurioItem e PresetImbueCurio extends SimpleDescriptiveCurio implements IPresetSpellContainer; slotIdentifier vem do consumidor.
- **Causalidade:** initializeSpellContainer(ItemStack) retorna em null; base exige CurioBaseItem e ausência de container, usa ISpellContainer.set. Preset não exige tipo de item no callback, apenas ausência de container; resolve holders lazy no Item, adiciona entradas e grava componente imutável.
- **Parâmetros:** Base create(1,true,false), preset create(1,true,true). No host 3.16.4 addSpell usa getNextAvailableIndex e addSpellAtIndex aceita índice válido, slot vazio e spell ainda ausente; retorno boolean ignorado por Ace. Capacidade 1: primeira entrada admitida ocupa o slot e demais não expandem capacidade. Flags wheel/mustEquip e locked=true são declarativas; nível vem do holder, sem clamp local.
- **Targeting:** ItemStack passado ao inicializador e slot do consumidor; nenhum targeting ofensivo, raio ou projétil.
- **Custos:** Nenhum cast, mana, cooldown, consumo ou dano próprios. Host liquida eventual cast.
- **Estado, autoria e integração:** Host ItemStackMixin injeta na cauda de <init>(ItemLike,int,PatchedDataComponentMap); ISpellContainer.isSpellContainer exige stack não vazio e componente presente. Cache de presets no Item, não jogador. SpellContainer.CODEC persiste maxSpells, spellWheel, mustEquip, improved e slots id/index/level/locked; STREAM_CODEC serializa flags e slots. Não assumir linkage ou execução física. Preservar container existente; NO_MUTATION, fail-closed.
- **Reprodução:** [ImbueableCurioItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/ImbueableCurioItem.java), [PresetImbueCurio.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/PresetImbueCurio.java). Fontes Ace textuais relidas e SHA-256 comparados com manifesto; hash da ficha anterior conferido. Para recipientes, host oficial 3.16.4: api/spells/ISpellContainer.java, capabilities/magic/SpellContainer.java, api/registry/SpellDataRegistryHolder.java, mixin/ItemStackMixin.java, no pin https://github.com/iron431/Irons-Spells-n-Spellbooks/tree/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks. Sem afirmar igualdade binária ou QA.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
