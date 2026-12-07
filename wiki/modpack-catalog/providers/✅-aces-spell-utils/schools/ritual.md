# Escola Ritual (apresentação Occult) — Ace's Spell Utils 1.2.7.2

**SchoolType ResourceLocation:** `aces_spell_utils:ritual` · **Status:** ✅ contrato estático source-pinned delimitado; binário/QA/host não homologados.

## Identidade e registro

O [`ASSchoolRegistry`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASSchoolRegistry.java) registra via `DeferredRegister<SchoolType>` a escola `aces_spell_utils:ritual` com os seguintes argumentos, observados no registro real:

- **Constante Java:** `RITUAL`.
- **Item tag de foco:** `aces_spell_utils:ritual_focus` — [`ASTags.RITUAL_FOCUS`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASTags.java).
- **Localization key:** `school.aces_spell_utils.ritual`; display style `#870b32`. A apresentação pública pode chamar Ritual de Occult; o ID registrado permanece `ritual`.
- **Atributo spell power:** `aces_spell_utils:ritual_spell_power` — [ficha](../attributes/ritual_spell_power.md).
- **Atributo magic resistance:** `aces_spell_utils:ritual_magic_resist` — [ficha](../attributes/ritual_magic_resist.md).
- **Som de cast:** `SoundRegistry.EVOCATION_CAST` do Iron's.
- **DamageType key:** `aces_spell_utils:ritual_magic` — [`ASDamageTypes.RITUAL_MAGIC`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASDamageTypes.java).
- **Registro inicial:** construtor de `AcesSpellUtils` chama `ASSchoolRegistry.register(modEventBus)`; nenhuma identidade de spell registrada nesta classe.

## Contrato de uso e limites para perks

**O que a escola faz:** oferece identidade de escola, foco, atributos, som e tipo de dano para feitiços que *outros providers* optem por registrar usando este `SchoolType`. Esse registro **não cria** um cast, projétil, ritual, custo, dano ou poder individual.

**Target/range/tamanho/área/duração/cooldown/mana:** não determinados pela escola; pertencem aos feitiços concretos no Iron's e ao seu provider. Não associar defaults de custos ou scaling sem identificar o consumidor real.

**Interoperabilidade:** Black Arcana conserva seu próprio runtime, hazards e políticas; Iron's controla cast e seleção de SpellType; RPG Skill Tree fornece atributos, progressão ou gates apenas por interfaces verificadas. A criação de escola não concede Mastery e não autoriza adapter mutador.

## Evidência e validação

- Source pin da release: [`AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/commit/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac), `mod_version=1.2.7.2-1.21.1`.
- JAR físico **anotado** na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`; não aberto para confirmar bytecode.
- Source declara Iron's build dependency `3.16.2`; pack tem `3.16.4`, portanto assinatura/compilação/registro de `SchoolType` no conjunto instalado: **NOT_VERIFIED**.
- **QA pendente:** Registry sync/load, efetividade do focus tag, resolução de damage type, spell producer de outro provider e balanceamento de poder/resistência com a versão exata do host. `physical_qa=NOT_TESTED`; `mutating_hook=NOT_VERIFIED`.

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** Ace's Spell Utils / `aces_spell_utils`, Minecraft 1.21.1, NeoForge, Java 21; versão `1.2.7.2-1.21.1`, [modlist ordinal #003](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md), JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, release [8789930](https://www.curseforge.com/minecraft/mc-mods/aces-spell-utils/files/8789930), SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` de proveniência conforme [evidência anterior](../EVIDENCE-AND-PROVENANCE.md). Host Iron's #342 3.16.4, dependência efetiva do source Ace 3.16.2; linkage não comprovado.
- **Ativação e consumidor:** AcesSpellUtils(IEventBus,ModContainer) chama ASSchoolRegistry.register(IEventBus). DeferredRegister<SchoolType> usa SCHOOL_REGISTRY_KEY e namespace Ace; registerSchool(SchoolType):Supplier<SchoolType> registra path de getId e retorna supplier. Campo RITUAL liga a escola à tag de foco e aos holders de atributos, som e damage key.
- **Parâmetros:** ResourceLocation aces_spell_utils:ritual; RITUAL_FOCUS, RITUAL_MAGIC_POWER, RITUAL_MAGIC_RESIST, SoundRegistry.EVOCATION_CAST, RITUAL_MAGIC; tradução school.aces_spell_utils.ritual e RGB #870B32. Ambos atributos MagicPercentAttribute são registrados com default 1, limites declarados -100 a 100 e syncable=true.
- **Targeting:** O receptor da metadata é SchoolType consultada pelo spell consumidor; nenhum alvo de combate, área, alcance ou projétil criado pelo registro.
- **Custos e efeitos:** N/A custo, cooldown, duração ou charges da escola por si: pertencem ao spell concreto do host.
- **Autoria, estado e persistência:** Registro não contém instância caster, NBT, estado de cast ou persistência própria; efetividade da escola/focus em registry e host atual não observada.
- **Interoperabilidade:** Pontos observáveis: school ID, supplier, holders de atributos, focus tag e damage key. Não duplicar school/cast nem alterar fórmula de host; efeitos de poder/resistência são contratos separados dos atributos e do Iron's. `NO_MUTATION`, fail-closed.
- **Validação reproduzível:** fontes oficiais relidas no commit `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [ASSchoolRegistry.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASSchoolRegistry.java), [ASAttributeRegistry.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttributeRegistry.java), [ASTags.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASTags.java), [ASDamageTypes.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASDamageTypes.java), [AcesSpellUtils.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java). Localizar os símbolos e condições acima; confrontar caminhos e hashes de origem no [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, SHA do JAR como proveniência da release; não se afirma equivalência de corpos binários, configuração/datapack instalado ou host. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
