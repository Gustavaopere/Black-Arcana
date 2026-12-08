# ExampleSummonSpell — template de summon NÃO registrado

**Classe:** `ExampleSummonSpell extends AbstractSummonSpell`. **Identificador declarado:** `aces_spell_utils:example_summon_spells` (plural). **Estado:** ✅ contrato técnico estático source-pinned; sem homologar hook ou QA. A presença do ResourceLocation não estabelece magia disponível no jogo.

## Parâmetros declarados no source

| Campo | Valor declarado | Interpretação autorizada |
|---|---|---|
| Escola default | Iron's NATURE | Configuração de exemplo; sem registro ativo |
| Raridade mínima | LEGENDARY | DefaultConfig do exemplo |
| Nível máximo | 1 | Configuração do exemplo |
| Cooldown default | 200 segundos | Do `DefaultConfig`, não cooldown observado em jogo |
| Tipo de cast | `CastType.LONG` | Tipo declarado pelo exemplo |
| `castTime` | 80 | Campo Java; efetividade dependente do host |
| `baseManaCost` / `manaCostPerLevel` | 200 / 20 | Campos declarados; cobrança efetiva não testada |
| `baseSpellPower` / `spellPowerPerLevel` | 10 / 5 | Campos declarados; não são dano confirmado |
| `summonTimer` | 12.000 ticks | Constante em `onSummoningCast`; 10 min nominais a 20 TPS |
| Quantidade solicitada | `spellLevel` | Um `SummonedSkeleton` construído por iteração, se executado |
| Posição proposta | X/Z = eyePosition + gaussian × 3; Y = eyePosition.Y | Dispersão aleatória, não raio máximo garantido |

## Targeting, efeitos e integração

Na execução hipotética de `onSummoningCast`, tenta gerar `SummonedSkeleton(level, caster, true)` por `spawnHelper`, retorna `summonTimer` e associa o cast data do Iron's. A distribuição gaussiana de X/Z **não** fixa um alcance máximo ou AOE de impacto; quantidade gerada, lifetime efetivo, custos transacionais e regras de spawn dependem do helper/host. Não há projétil, dano ou hitbox diretamente definidos nesta classe.

**Não colocar em árvore de perks como spell desbloqueável:** o source comenta explicitamente que não é utilizado. O exemplo pode orientar perguntas sobre `spawnHelper`, mas nenhuma integração deve reproduzir o corpo de um mod nem disparar spawn adicional.

**Fonte exata:** [`spells/ExampleSummonSpell.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/ExampleSummonSpell.java).

**Proveniência:** AceTheEldritchKing/Aces_Spell_Utils @ `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`, source `1.2.7.2-1.21.1`. O catálogo físico referencia `aces_spell_utils-1.2.7.2-1.21.1.jar`, sem prova independente de paridade classfile. Build desta revisão usa Iron's `3.16.2`, versus pack `3.16.4`.

**Gate:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Não gera spell registrado, proc, atributo, perk ou adapter novo. Black Arcana preserva seu runtime mágico; Iron's controla casting/mana/cooldown dos seus spells; RPG Skill Tree controla progressão somente via contrato real.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ExampleSummonSpell extends AbstractSummonSpell; ID declarado aces_spell_utils:example_summon_spells; comentário explícito unused, inventário source sem registro. Não spell desbloqueável.
- **Causalidade:** getDefaultConfig() NATURE, LEGENDARY, maxLevel=1, cooldownSeconds=200; getCastType LONG; onSummoningCast(Level,int,LivingEntity,CastSource,MagicData,SummonedEntitiesCastData) itera i<spellLevel, lê eyePosition em cada iteração, duas amostras gaussianas do RNG do caster, chama spawnHelper com supplier new SummonedSkeleton(level,caster,true). Retorna timer; spawn/recast/owner conforme base certificada.
- **Parâmetros:** castTime=80 ticks nominal; baseMana=200, perLevel=20; power=10, perLevel=5. Host 3.16.4 getManaCost=(int)((200+20*(L-1))*configManaMultiplier); getSpellPower=(float)((10+5*(L-1))*entitySpellPower*schoolPower*configPowerMultiplier), fatores de entidade 1 quando não LivingEntity. getSpellCooldown=(int)(configSeconds*20), default nominal 4000 ticks, não configuração efetiva; summonTimer=12000 ticks; count solicitado L (zero para L<=0), sem clamp local. Power não consumido pelo corpo de summon; não é dano.
- **Targeting:** X/Z eyePosition + 3*nextGaussian, Y eyePosition.y; distribuição sem raio máximo; caster owner, sem seleção inimigo. Substituição do evento e admissibilidade de spawn conforme base.
- **Custos:** Nenhuma cobrança própria no template; valores e fórmula de host são condicionais a registro/config e execução. Recaste total 2, não duas invocações; sem dano, projétil, status ou hitbox próprios.
- **Estado, autoria e integração:** Fronteira hipotética de demonstração, não registro ativo; usar ../systems/summon-spell-helper.md para comportamento do helper e lifecycle. Não criar spell, perk, hook ou spawn; NO_MUTATION.
- **Reprodução:** [ExampleSummonSpell.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/ExampleSummonSpell.java), [AbstractSummonSpell.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/AbstractSummonSpell.java). Fonte Ace imutável SHA-256 e hash anterior da ficha confrontados com manifesto. Host Iron's 3.16.4 consultado: https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/capabilities/magic/SummonManager.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/capabilities/magic/SummonedEntitiesCastData.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/capabilities/magic/PlayerRecasts.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/capabilities/magic/RecastInstance.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/events/SpellSummonEvent.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/spells/AbstractSpell.java. Sem inferir equivalência binária, configuração instalada ou execução física.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
