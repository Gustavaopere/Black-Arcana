# FlatCooldownPassiveAbilityCurio — passivos e bainhas

**Provider:** Ace's Spell Utils `1.2.7.2-1.21.1` · **tipo:** família de API/runtime compartilhado · **estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Identidade técnica e fonte

- [`FlatCooldownPassiveAbilityCurio.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/FlatCooldownPassiveAbilityCurio.java) — `items/curios/FlatCooldownPassiveAbilityCurio.java`
- [`SheathCurioItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/SheathCurioItem.java) — `items/curios/SheathCurioItem.java`

Pin oficial: `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`. Artefato registrado na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`; **paridade de bytecode não comprovada nesta tranche**.

## Fluxo causal, estado e parâmetros

`FlatCooldownPassiveAbilityCurio extends SimpleDescriptiveCurio` declara `getCooldownTicks()` abstrato; `tryProcCooldown(Player)` consulta `player.getCooldowns().isOnCooldown(this)` e adiciona `addCooldown(this, getCooldownTicks())` se livre. `SheathCurioItem` é somente subclass abstrata da classe de cooldown, sem poder próprio declarado no corpo de source.

A chave de cooldown é o **Item**, compartilhada entre stacks do mesmo tipo no jogador; o helper retorna true imediatamente após adicionar a duração literal. Não aplica cooldown reduction nem testa equipado, lado servidor, recurso, dano, chance ou sucesso de spawn/efeito. Uma chamada prematura pode consumir o gate antes de o consumidor tentar o efeito; a classe não oferece refund. Tooltip apenas formata a mesma duração ([gate e descrição][curio-flat]).

## Targeting, geometria, custos e duração

`Player` passado pelo consumidor ao chamar `tryProcCooldown`; equipamento/slot precisam ser verificados pelo consumidor. Sem trigger automático de dano, alvo inimigo, range ou proc chance nesta classe-base.

Não há **um registro de `AbstractSpell` próprio** para esta família de helpers. Mana, cooldown, duração, spell level, raio de efeito, damage type, projectile size e consumo dependem da classe consumidora ou de Iron's; somente os parâmetros concretamente declarados acima pertencem ao helper.

## Limites de integração e segurança

O método de cooldown não assegura, por si só, que um proc aconteceu; decisão do addon chama o helper. Não premiar Mastery pela chamada, nem duplicar cooldown em Black Arcana. Slot/efeito da bainha requer subclass e tags do consumidor.

**Black Arcana** permanece autoridade sobre seus próprios casts, domains, rituais, Strain, Corruption e WorldEffectPolicy; **Iron's** permanece autoridade de recursos/casting host; **RPG Skill Tree** apenas de progressão/gates por contrato comprovado. Não duplicar execução de provider. O `build.gradle` do source fixa a dependência Iron's `3.16.2`; a modlist atual declara `3.16.4`. Não há comprovação de compilação/teste desse conjunto de versões.

**Evidência/QA:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Paridade binária, ordenação física dos eventos, datapack/config e QA cliente/servidor não verificados; limites estáticos abaixo. **+0 magias semânticas.**

[curio-flat]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/FlatCooldownPassiveAbilityCurio.java#L12-L41

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** FlatCooldownPassiveAbilityCurio extends SimpleDescriptiveCurio; SheathCurioItem é subclass abstrata sem implementação de efeito; slotIdentifier é argumento de construtor.
- **Causalidade:** tryProcCooldown(Player): se player.getCooldowns().isOnCooldown(this) retorna false; caso contrário addCooldown(this,getCooldownTicks()) e true. getCooldownTicks() protected abstract int; consumidor decide quando chamar.
- **Parâmetros:** Cooldown literal em ticks do subclass, chave Item por jogador, sem redução ou clamp local. Tooltip chama Utils.timeFromTicks(getCooldownTicks(),1) e usa tradução tooltip.irons_spellbooks.passive_ability.
- **Targeting:** Player recebido, sem validação de slot/equip, alvo, range, LOS ou chance.
- **Custos:** Gate pode iniciar antes de efeito; não confirma proc, não cobra mana nem dá refund ou testa dano. Nenhum trigger automático.
- **Estado, autoria e integração:** API nativa de gate; subclasses são responsáveis por condições e efeito. Sem guarda local de lado, não usar retorno true como confirmação de liquidação/Mastery. Curios/host controlam equipamento e cooldown; NO_MUTATION, fail-closed.
- **Reprodução:** [FlatCooldownPassiveAbilityCurio.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/FlatCooldownPassiveAbilityCurio.java), [SheathCurioItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/curios/SheathCurioItem.java). Fontes Ace textuais relidas e SHA-256 comparados com manifesto; hash da ficha anterior conferido. Para recipientes, host oficial 3.16.4: api/spells/ISpellContainer.java, capabilities/magic/SpellContainer.java, api/registry/SpellDataRegistryHolder.java, mixin/ItemStackMixin.java, no pin https://github.com/iron431/Irons-Spells-n-Spellbooks/tree/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks. Sem afirmar igualdade binária ou QA.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
