# ActiveAndPassiveAbilitySwordItem — espadas

**Provider:** Ace's Spell Utils `1.2.7.2-1.21.1` · **tipo:** família de API/runtime compartilhado · **estado:** ✅ contrato estático source-pinned delimitado; binário/QA/host não homologados.

## Identidade técnica e fonte

- [`ActiveAndPassiveAbilitySwordItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/weapons/ActiveAndPassiveAbilitySwordItem.java) — `items/weapons/ActiveAndPassiveAbilitySwordItem.java`
- [`ActiveAndPassiveAbilityMagicSwordItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/weapons/ActiveAndPassiveAbilityMagicSwordItem.java) — `items/weapons/ActiveAndPassiveAbilityMagicSwordItem.java`

Pin oficial: `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`. Artefato registrado na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`; **paridade de bytecode não comprovada nesta tranche**.

## Fluxo causal, estado e parâmetros

`ActiveAndPassiveAbilitySwordItem extends ExtendedSwordItem`; `ActiveAndPassiveAbilityMagicSwordItem extends MagicSwordItem`. Ambas expõem `getPassiveCooldownTicks()` e `getActiveCooldownTicks()` com retorno default **0**; método de tooltip mostra descrição. A variante MagicSword recebe `SpellDataRegistryHolder[]` no construtor host.

O tooltip chama `super.appendHoverText` e usa prioridade **Shift → passivo** (`getDescriptionId()+".desc"`), **senão Alt → ativo** (`.desc2`), senão duas instruções de detalhes. Os getters entram apenas em `Utils.timeFromTicks(...,1)` para texto. Estas classes não implementam `use`, `hurtEnemy`, `tryProcCooldown`, débito de recurso ou agendamento de habilidade; os nomes ativo/passivo e os valores exibidos não provam um proc executado. O casting/container da variante mágica é herdado do Iron's e deve ser conferido no host, sem inventar um segundo caminho de cast.

## Targeting, geometria, custos e duração

Espada concreta, usuário, alvo e SpellData passados por subclass/consumidor; funções base não criam habilidade ativa ou projétil automaticamente.

Não há **um registro de `AbstractSpell` próprio** para esta família de helpers. Mana, cooldown, duração, spell level, raio de efeito, damage type, projectile size e consumo dependem da classe consumidora ou de Iron's; somente os parâmetros concretamente declarados acima pertencem ao helper.

## Limites de integração e segurança

Não converter `0` default em cooldown garantido de qualquer arma real; classes concretas podem sobrescrever. Diferenciar uso da arma, passivo e cast do Iron's para impedir múltiplos gatilhos e recompensas Mastery.

**Black Arcana** permanece autoridade sobre seus próprios casts, domains, rituais, Strain, Corruption e WorldEffectPolicy; **Iron's** permanece autoridade de recursos/casting host; **RPG Skill Tree** apenas de progressão/gates por contrato comprovado. Não duplicar execução de provider. O `build.gradle` do source fixa a dependência Iron's `3.16.2`; o pack informa `3.16.4`. Não há comprovação de compilação/teste desse conjunto de versões.

**Evidência/QA:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Faltam confronto com JAR instalado, contrato host 3.16.4, ordenação dos eventos, datapack/config e QA cliente/servidor. **+0 magias semânticas, certificação estática delimitada no ledger.**

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** Ace's Spell Utils / `aces_spell_utils`, Minecraft 1.21.1, NeoForge, Java 21; versão instalada `1.2.7.2-1.21.1` segundo [modlist ordinal #003](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, release [8789930](https://www.curseforge.com/minecraft/mc-mods/aces-spell-utils/files/8789930), SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` e SHA-256 `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` de proveniência publisher conforme [evidência anterior](../EVIDENCE-AND-PROVENANCE.md). A modlist também atualizou o host Iron's (#342) para 3.16.4; fonte Ace compila contra 3.16.2, sem paridade de host inferida.
- **Ativação e consumidor:** As duas classes concretizam somente construtores, getters e appendHoverText(ItemStack, TooltipContext, List<Component>, TooltipFlag). Chamam super.appendHoverText primeiro; Shift vence Alt, senão exibem instruções. A variante mágica encaminha SpellDataRegistryHolder[] ao construtor de MagicSwordItem. Exemplos consumidores: [espada](../examples/example_ap_sword.md) e [espada mágica](../examples/example_ap_magic_sword.md).
- **Parâmetros:** getPassiveCooldownTicks():int e getActiveCooldownTicks():int retornam 0; Utils.timeFromTicks(valor, 1) apenas formata tooltip. Chaves .desc/.desc2. Cores de texto não são multiplicadores de combate.
- **Targeting:** Stack e contexto de tooltip são receptores diretos. Sem seleção de alvo, ataque, alcance, dano, projétil, área ou cast implementados nestas subclasses.
- **Custos e efeitos:** 0 é default de exibição, não cooldown efetivo. Mana, cast e execução de habilidades N/A para método próprio da base; valores dependem do consumidor/host.
- **Autoria, estado e persistência:** Não há novo campo de estado, NBT, sync ou mutação de gameplay nestes corpos. Screen.hasShiftDown/hasAltDown são consultas de UI; carregamento no host atual não verificado.
- **Interoperabilidade:** Pontos observáveis: getters sobrescrevíveis, construtor e tooltip; Iron's controla casting herdado e subclass controla procs. Não aplicar perk de cooldown pelo tooltip, nem duplicar casting. `NO_MUTATION`, fail-closed.
- **Validação reproduzível:** fontes oficiais relidas no commit `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [ActiveAndPassiveAbilitySwordItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/weapons/ActiveAndPassiveAbilitySwordItem.java), [ActiveAndPassiveAbilityMagicSwordItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/weapons/ActiveAndPassiveAbilityMagicSwordItem.java). Localizar os símbolos, condições e valores acima; confrontar os caminhos e hashes de origem no [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). O contrato certifica somente a cadeia causal declarada da fonte pinada para este objeto, grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; SHA do JAR é proveniência da release, sem nova inspeção de bytecode nem comprovação de equivalência dos métodos. Config/datapack instalado, linkage host 3.16.4 e QA física não verificados. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
