# life recovery — Ace's Spell Utils 1.2.7.2

**ID de atributo:** `aces_spell_utils:life_recovery` · **Tipo:** `PercentageAttribute` · **Status:** ✅ contrato estático source-pinned certificado; integração física e hook mutador não homologados.

## Registro e parâmetros

- Default: `0`; mínimo do registro: `0`; máximo: `1`; `setSyncable(true)`.
- Registrado em `ASAttributeRegistry` por `DeferredRegister<Attribute>`; adicionado a todos os entity types enumerados em `EntityAttributeModificationEvent`.
- [Fonte do registro e atributos, release pinada](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttributeRegistry.java#L22-L106).
- Versão do provider: `1.2.7.2-1.21.1`. Artefato da modlist anotado: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` (não confrontado com o source/JAR nesta tranche).

## Consumidor, causalidade, targeting e fórmula

**Consumidor do source:** `lifeRecovery · LivingDamageEvent.Post · L669–703`.

Cura `attackerLivingEntity.heal(attacker.getMaxHealth()*attr)` quando atributo >0. Para `ServerPlayer` exige `getAttackStrengthScale(0)>=1`. Não limita por tipo de `DamageSource` nesse handler.

A carga, o atributo e a vida máxima são lidos no callback Post; o gate de carga também se aplica a um `ServerPlayer` causador de dano por projétil. O TODO de escolher melee/spell/both não implementa esse filtro. A solicitação é float: máximo 20 e attr=.1 pedem 2 HP, independentemente do dano do hit ou do déficit. Não há clamp local ao déficit, cooldown, tick lock ou deduplicação; `heal` não devolve confirmação de HP restaurado neste fluxo ([gates e cálculo](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L669-L696)).

**Targeting / geometria:** O causador lógico `source.getEntity()` como `LivingEntity`; cura o atacante, não a vítima. Sem range/AOE/cooldown próprio.

**Custo, cooldown, duração e projétil próprios:** não se trata de spell cast ou de registro de `AbstractSpell`. O atributo não define mana/cooldown/range/duração/projectile size autônomos; essas propriedades, quando aplicáveis, pertencem ao dano/cast/entidade de Iron's e/ou ao consumidor. Não interpretar como valor global de Black Arcana.

**Evidência localizada:** [`AcesSpellUtilsServerEvents.java` L664–703](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L664-L703) · [auditoria causal complementar](../SOURCE-1.2.7.2-COMBAT-CAUSALITY-AND-DOUBLE-SETTLEMENT-20261027.md).

## Limitações, interoperabilidade e QA

Não há guarda de `event.getNewDamage()>0` neste método. `LivingDamageEvent.Post` sozinho não prova HP efetivamente perdido; não conceder Mastery por cura sem causalidade.

- Ace's Spell Utils controla o consumidor e o registro de atributo. Iron's é autoridade sobre spells e recursos nativos; Black Arcana preserva casting, segurança de mundo, Strain, Corruption e Arcane Danger; RPG Skill Tree fornece apenas progressão por integração comprovada.
- Build pinado do source usa Iron's `1.21.1-3.16.2`; o host físico informado no catálogo está em `3.16.4`. **Paridade binária e assinatura do hook atual: NOT_VERIFIED**.
- **Validação pendente:** confronto com JAR exato instalado, matriz de eventos com dano original/corrente/final, configuração real, side cliente/servidor, competição com atributos/perks de outros mods; `physical_qa=NOT_TESTED` e `mutating_hook=NOT_VERIFIED`.
- Nenhuma alteração de runtime, registro extra, segunda rolagem de proc ou recompensa Mastery foi autorizada por esta ficha.

## Contrato técnico certificado — revisão causal delimitada

- **Produtor:** `ASAttributeRegistry.LIFE_RECOVERY` → DeferredRegister<Attribute>, `aces_spell_utils:life_recovery`; PercentageAttribute, default e faixa 0; 0..1, `setSyncable(true)`. `modifyEntityAttributes(EntityAttributeModificationEvent)` insere a chave nos tipos enumerados pelo evento, não garante presença em toda entidade runtime.
- **Consumidor:** `AcesSpellUtilsServerEvents.lifeRecovery(LivingDamageEvent.Post)`. Causador lógico LivingEntity, atributo presente e positivo; ServerPlayer precisa de getAttackStrengthScale(0)>=1.
- **Cálculo exato da solicitação:** heal((float)(getMaxHealth()*attr)); não depende de dano final ou déficit.
- **Alvo, geometria e custos:** Cura solicitada ao causador lógico, inclusive dano indireto elegível; sem filtro de tipo de fonte. Sem custo de mana para ativar este proc, cooldown ou duração autônomos declarados; efeitos sobre recursos são os explicitados acima.
- **Estado, autoria e limites:** Não pressupor cura efetiva, deduplicação ou evento de Mastery; heal pode ser limitado pelo host. Valores pertencem ao atributo da entidade e aos estados nativos indicados; sem persistência própria de perk ou operação de progressão demonstrada.
- **Interoperabilidade:** observar o registry e a cadeia de evento; conservar autoridade de Ace/host sobre cálculo, não repetir proc nem liquidação. `NO_MUTATION`, fail-closed; não confundir contrato estático com hook homologado.
- **Reprodução:** conferir `src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttributeRegistry.java` e `src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java` na revisão `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; SHA-256 das duas fontes confrontados com o manifesto nesta tranche. SHA-256 do JAR publicado (proveniência anterior): `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. Modlist Iron's 3.16.4 versus build Ace 3.16.2; grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, sem inferir linkage, equivalência de classfile ou execução de eventos em jogo.
