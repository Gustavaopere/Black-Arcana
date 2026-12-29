# Armaduras de Sauce e atributos de Iron’s — Ars Hex Unity 5.0.4b

✅ **Sistema `ISSCompat.damageTweaksEISS(ItemAttributeModifierEvent)`** · `ars_hex` · `ars_hex-1.21.1-5.0.4b.jar` · SHA-1 `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4` · Minecraft 1.21.1, NeoForge 21.1.250, Java 21.

Descrição técnica própria. [Manifesto de classes e dados](../EXACT-5.0.4b-N2-EVIDENCE.json) · [Reprodução e dependências](../README.md) · [Registros](../REGISTRIES.md). Classe de referência `com/alexthw/ars_hex/iss/ISSCompat.class`, SHA-256 `b40d5e0432067a267c47bc5f94550d5d6884f83241d2812a794693a505579a31`. Offsets decimais de `javap -p -c` antes das transformações do modpack.

## Gatilho e condições

`ArsHex.<init>` @113–149 exige `irons_spellbooks` e inscreve o método pelo bootstrap #6. `ISSCompat.postInit` @115–225 forma pares de poder e resistência para Nature, Fire, Ice e Lightning. `damageTweaksEISS` @1–44 exige que a pilha seja simultaneamente `IElementalArmor` de Sauce e `ArmorItem`. O alvo é o equipamento no grupo do slot nativo. O método não requer um ataque nem contém guarda própria de servidor.

`IElementalArmor` herda `ISchoolProvider.getSchools`. O padrão de Sauce @0–38 junta escola principal e subescolas diretas em `HashSet`. `damageTweaksEISS` @45–97 **retorna do método** quando a escola não está mapeada ou não tem par de atributos. Não há rollback dos modificadores já adicionados. Conjuration tem mapeamento para Evocation no [evento de dano](irons-spell-damage.md), mas não tem par nesta tabela. Uma escola híbrida sem chave principal pode interromper o laço antes ou depois das bases. Não assumir ordem de iteração.

## Modificadores e persistência

- @98–169 usa somente `Pair.getFirst`. Para Earth → Nature, Fire → Fire, Water → Ice e Air → Lightning pede `+0,05 ADD_MULTIPLIED_BASE` no poder de escola do portador. ID `ars_hex:iss_compat_elemental_<tipo><escola>` construído com `ArmorItem.Type.getName()` e `SpellSchool.getId()`. O segundo atributo da dupla não recebe resistência adicional.
- @172–247, somente se alcançar o fim do laço e `IronsDamageBonusMerge` estiver ligado, pede `+1 × IronsDamageBonusScaling ADD_VALUE` em `SPELL_POWER`, ID `ars_hex:iss_compat_raw_spell_power_<tipo>`, também restrito ao slot. Ver [configuração comum](../SYSTEMS.md).
- O builder NeoForge `ItemAttributeModifierEvent$ItemAttributeModifiersBuilder.addModifier` @0–29 recusa um par atributo/ID já presente. O retorno é ignorado pelo listener. A alteração ocorre na lista consultada, sem gravar NBT próprio. O equipamento e o host aplicam e retiram os modificadores. Não somar de novo ao reequipar. Quando a peça influencia um cast elegível, o [handler de dano](irons-spell-damage.md) usa o valor de atributo resultante.

**Interoperabilidade e teste pendente.** N/A para mana, recarga, efeito temporizado, alvo externo, alcance, AOE ou projétil. Observar no servidor uma peça simples, uma híbrida e peças em slots distintos, antes e após relog, com merge geral ligado e desligado. Separar pedido de modificador, lista aceita e valor efetivo no ataque.


**Escopo** — `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Black Arcana preserva um único processamento no servidor. RPG Skill Tree e Enshrouded não devem atribuir progressão, custo ou perigo a um callback sem confirmar sua origem e resultado. Manter a integração desativada se faltar o contrato.
