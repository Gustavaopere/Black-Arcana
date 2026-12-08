# AbstractSummonSpell — recast e invocação

**Provider:** Ace's Spell Utils `1.2.7.2-1.21.1` · **tipo:** família de API/runtime compartilhado · **estado:** ✅ contrato técnico estático source-pinned; sem homologar hook ou QA.

## Identidade técnica e fonte

- [`AbstractSummonSpell.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/AbstractSummonSpell.java) — `spells/AbstractSummonSpell.java`
- [`ExampleSummonSpell.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/ExampleSummonSpell.java) — `spells/ExampleSummonSpell.java`

Pin oficial: `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`. Artefato registrado na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`; **paridade de bytecode não comprovada nesta tranche**.

## Fluxo causal, estado e parâmetros

`AbstractSummonSpell extends AbstractSpell` de Iron's e é base abstrata, não registro próprio. `getEmptyCastData()` fornece `SummonedEntitiesCastData`; `getRecastCount` retorna **2**. `onCast` consulta `MagicData.getPlayerRecasts()`; só sem recast existente cria cast data novo, chama `onSummoningCast` definido pelo addon e usa o retorno como timer de `RecastInstance(spellId, spellLevel, recastCount, timer, castSource, castData)`. Adiciona o recast e sempre chama `super.onCast` ao final; presença de recast não repete localmente `onSummoningCast`.

`onRecastFinished` delega a `SummonManager.recastFinishedHelper` e só chama o método super se o helper retornar true. O contrato host detalhado abaixo confirma total de 2 casts incluindo inicial, sem duas novas invocações.

`spawnHelper(x,y,z,caster,level,summonTimer,castData,Supplier<K extends Mob>,spellId,spellLevel)` cria a entidade, posiciona-a, publica `SpellSummonEvent` e usa **`event.getCreature()`** tanto em `level.addFreshEntity` quanto em `SummonManager.initSummon`. Um listener pode substituir a criatura; não assumir que a instância do supplier é a adicionada. O helper não valida colisão/solo/LOS, não limita quantidade, não faz side-check próprio e não verifica o boolean retornado por `addFreshEntity`; admissão, lado e falhas de spawn exigem validação do consumidor/host. O evento de summon não comprova cast liquidado nem autoriza repetir spawn por um adapter.

## Targeting, geometria, custos e duração

Posições e entidade criada vêm do subclass/consumidor; `spellId`, `spellLevel` e `summonTimer` são parâmetros de helper. O exemplo não aparece como spell registrado neste provider.

Não há **um registro de `AbstractSpell` próprio** para esta família de helpers. Mana, cooldown, duração, spell level, raio de efeito, damage type, projectile size e consumo dependem da classe consumidora ou de Iron's; somente os parâmetros concretamente declarados acima pertencem ao helper.

## Limites de integração e segurança

Não atribuir TTL, custo, distância, cap de número de summons ou callback do exemplo a todas as subclasses. Iron's é autoridade de cast, recast, custos e duração da entidade convocada.

**Black Arcana** permanece autoridade sobre seus próprios casts, domains, rituais, Strain, Corruption e WorldEffectPolicy; **Iron's** permanece autoridade de recursos/casting host; **RPG Skill Tree** apenas de progressão/gates por contrato comprovado. Não duplicar execução de provider. O `build.gradle` do source fixa a dependência Iron's `3.16.2`; o pack informa `3.16.4`. Não há comprovação de compilação/teste desse conjunto de versões.

**Evidência/QA:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Faltam confronto com JAR instalado, contrato host 3.16.4, ordenação dos eventos, datapack/config e QA cliente/servidor. **+0 magias semânticas, certificação estática delimitada no ledger.**

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** AbstractSummonSpell extends AbstractSpell; base abstrata, nenhum registro autônomo.
- **Causalidade:** onCast(Level,int,LivingEntity,CastSource,MagicData): se PlayerRecasts.hasRecastForSpell(this) falso, cria SummonedEntitiesCastData, chama onSummoningCast, constrói RecastInstance com ID, nível, total de casts, timer, fonte e dados; addRecast e super.onCast (som) sempre após ramo. spawnHelper(double,double,double,LivingEntity,Level,int,SummonedEntitiesCastData,Supplier<K extends Mob>,ResourceLocation,int) chama supplier, moveTo, publica SpellSummonEvent e usa getCreature retornada para addFreshEntity e initSummon; retorno de spawn ignorado, sem reposicionar substituto. Evento host expõe setCreature, caster, spellId, nível.
- **Parâmetros:** getRecastCount=2, total inclui inicial; RecastInstance.remainingRecasts=total-1=1, remainingTicks=ticksToLive=timer retornado. PlayerRecasts.addRecast remove cooldown prévio e sincroniza se não ativo; decrement reduz restante, reseta timer se >0 ou remove USED_ALL_RECASTS. SummonManager.setDuration registra expiração serverTick+duration; Post a cada 20 ticks, condição estrita expiration<tick, procura UUID em níveis e chama onUnSummon ou discard. Duração e número concretos do subclass; sem cap ou clamp Ace.
- **Targeting:** Posição x,y,z e Mob do consumidor; caster usado como owner. Sem validação de solo, LOS, colisão, alcance ou quantidade. Evento pode substituir criatura; não presumir spawn aceito.
- **Custos:** Mana e cast time dependem da spell; cooldown host: onRecastFinished só chama super (addCooldown) se recastFinishedHelper retorna true. COUNTERSPELL força re-add e false; non-TIMEOUT procura UUIDs na dimensão atual, onUnSummon/discard; TIMEOUT com Greater Conjurer's Talisman retorna false, caso contrário true. Não duplicar liquidação.
- **Estado, autoria e integração:** SummonManager.initSummon vincula UUID owner↔summon, agenda expiração no server e adiciona UUID ao castData; setOwner remove associação anterior e publica SetSummonOwnerEvent no server. CastData serializa summons e maxHealthPool (soma maxHealth a cada add, não decrementa no handleRemove; vazio remove recast). Host salva summons carregados no logout/stop com summon_duration_remaining e restaura ao entrar no nível do summoner; não garante recuperação de entidades não carregadas. Host recast e entidade são autoridades; sem hook seguro ou mutação; QA spawn negado, substituição, recast, logout, dimensão, timeout, counterspell. NO_MUTATION.
- **Reprodução:** [AbstractSummonSpell.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/AbstractSummonSpell.java). Fonte Ace imutável SHA-256 e hash anterior da ficha confrontados com manifesto. Host Iron's 3.16.4 consultado: https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/capabilities/magic/SummonManager.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/capabilities/magic/SummonedEntitiesCastData.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/capabilities/magic/PlayerRecasts.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/capabilities/magic/RecastInstance.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/events/SpellSummonEvent.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/spells/AbstractSpell.java. Sem inferir equivalência binária, configuração instalada ou execução física.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
