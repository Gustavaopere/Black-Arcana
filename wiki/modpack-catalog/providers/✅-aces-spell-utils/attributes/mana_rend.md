# mana rend — Ace's Spell Utils 1.2.7.2

**ID de atributo:** `aces_spell_utils:mana_rend` · **Tipo:** `MagicPercentAttribute` · **Status:** ✅ contrato estático source-pinned certificado; integração física e hook mutador não homologados.

## Registro e parâmetros

- Default: `0`; mínimo do registro: `-100`; máximo: `100`; `setSyncable(true)`.
- Registrado em `ASAttributeRegistry` por `DeferredRegister<Attribute>`; adicionado a todos os entity types enumerados em `EntityAttributeModificationEvent`.
- [Fonte do registro e atributos, release pinada](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttributeRegistry.java#L22-L106).
- Versão do provider: `1.2.7.2-1.21.1`. Artefato da modlist anotado: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` (não confrontado com o source/JAR nesta tranche).

## Consumidor, causalidade, targeting e fórmula

**Consumidor do source:** `manaRendEvent · LivingIncomingDamageEvent · L228–273`.

Requer `source.getEntity()` como `LivingEntity`, directEntity presente e whitelist opcional. Exige atributo >0, mana máxima da vítima >0 e multiplica `event.getAmount()` por `1 + attr*(victimMaxMana-victimBaseMana)/1000`.

`manaRendWhitelist` tem default **true**, apesar da chave textual `Mana Rend entity blacklist`; quando ativa, admite entidade direta igual ao atacante ou tipo na tag ([config](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/AcesSpellUtilsConfig.java#L28-L31), [gate](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L234-L248)). O [JSON default](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/resources/data/aces_spell_utils/tags/entity_type/mana_rend_whitelist.json#L1-L8) é `replace=false`, com `irons_spellbooks:magic_missile`, `firebolt`, `icicle`; não é uma whitelist de vítimas ou IDs de spell.

A base vem de `victim.getAttributeBaseValue(MAX_MANA)`, sem constante 100; os valores são lidos no evento de impacto, não congelados no cast. Não consulta mana atual nem a retira: alvo cheio/vazio com a mesma máxima/base produz o mesmo fator. Não há clamp do excedente ou do fator; `M<B` pode reduzir o amount, inclusive abaixo de zero em casos extremos. Mana Rend usa amount corrente, enquanto Goliath Slayer, também de prioridade padrão, usa original: não presumir produto comutativo garantido ([fórmula](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L250-L265), [Goliath](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L279-L305)).

**Targeting / geometria:** Entidade vivente atacante, vítima atual de `LivingIncomingDamageEvent`; afeta valor de um ataque existente, sem novo dano/projétil/AOE.

**Custo, cooldown, duração e projétil próprios:** não se trata de spell cast ou de registro de `AbstractSpell`. O atributo não define mana/cooldown/range/duração/projectile size autônomos; essas propriedades, quando aplicáveis, pertencem ao dano/cast/entidade de Iron's e/ou ao consumidor. Não interpretar como valor global de Black Arcana.

**Evidência localizada:** [`AcesSpellUtilsServerEvents.java` L222–273](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L222-L273) · [auditoria causal complementar](../SOURCE-1.2.7.2-COMBAT-CAUSALITY-AND-DOUBLE-SETTLEMENT-20261027.md).

## Limitações, interoperabilidade e QA

`victimMaxMana-victimBaseMana` não é garantidamente positivo; mutação do amount não prova HP perdido. Config se chama `Mana Rend entity blacklist` mas implementa `manaRendWhitelist`.

- Ace's Spell Utils controla o consumidor e o registro de atributo. Iron's é autoridade sobre spells e recursos nativos; Black Arcana preserva casting, segurança de mundo, Strain, Corruption e Arcane Danger; RPG Skill Tree fornece apenas progressão por integração comprovada.
- Build pinado do source usa Iron's `1.21.1-3.16.2`; o host físico informado no catálogo está em `3.16.4`. **Paridade binária e assinatura do hook atual: NOT_VERIFIED**.
- **Validação pendente:** confronto com JAR exato instalado, matriz de eventos com dano original/corrente/final, configuração real, side cliente/servidor, competição com atributos/perks de outros mods; `physical_qa=NOT_TESTED` e `mutating_hook=NOT_VERIFIED`.
- Nenhuma alteração de runtime, registro extra, segunda rolagem de proc ou recompensa Mastery foi autorizada por esta ficha.

## Contrato técnico certificado — revisão causal delimitada

- **Produtor:** `ASAttributeRegistry.MANA_REND` → DeferredRegister<Attribute>, `aces_spell_utils:mana_rend`; MagicPercentAttribute, default e faixa 0; -100..100, `setSyncable(true)`. `modifyEntityAttributes(EntityAttributeModificationEvent)` insere a chave nos tipos enumerados pelo evento, não garante presença em toda entidade runtime.
- **Consumidor:** `AcesSpellUtilsServerEvents.manaRendEvent(LivingIncomingDamageEvent)`. Causador lógico LivingEntity, entidade direta não nula, whitelist opcional, atributo próprio e MAX_MANA da vítima presentes, attr>0 e vítima max>0.
- **Cálculo exato da solicitação:** event.setAmount((float)(event.getAmount()*(1+attr*(maxMana-baseMana)/1000))); sem clamp próprio; base lida do atributo da vítima.
- **Alvo, geometria e custos:** Vítima do evento; whitelist filtra entidade direta, não alvo ou spell ID. Sem custo de mana para ativar este proc, cooldown ou duração autônomos declarados; efeitos sobre recursos são os explicitados acima.
- **Estado, autoria e limites:** Não lê/debita mana atual; fator pode ser negativo; disputa com Goliath que usa original. Host fornece MAX_MANA; não inferir resultado liquidado. Valores pertencem ao atributo da entidade e aos estados nativos indicados; sem persistência própria de perk ou operação de progressão demonstrada.
- **Interoperabilidade:** observar o registry e a cadeia de evento; conservar autoridade de Ace/host sobre cálculo, não repetir proc nem liquidação. `NO_MUTATION`, fail-closed; não confundir contrato estático com hook homologado.
- **Reprodução:** conferir `src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttributeRegistry.java` e `src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java` na revisão `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; SHA-256 das duas fontes confrontados com o manifesto nesta tranche. SHA-256 do JAR publicado (proveniência anterior): `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. Modlist Iron's 3.16.4 versus build Ace 3.16.2; grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, sem inferir linkage, equivalência de classfile ou execução de eventos em jogo.
