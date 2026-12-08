# Royalty 8.9.0 — fechamento da fronteira dos 31 atributos

Fonte [Apotheosis 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/7dd7cec26830074f1745529eb8f1f533092733d0), [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/gems/overworld/royalty.json) blob c0d78f19c780e41604ecf1c71887eaaeb6d4ae58 igual ao histórico. [Identidade física prévia](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md): SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71; modlist ainda diverge. AllStatsBonus.java atual 1a394ff19208d9931884c21560bd759c30b8aef5, lê HolderSet explícito, salt decimal incremental por atributo, ADD_MULTIPLIED_TOTAL, slots da categoria. Não modifica todos os atributos registrados. DropTransformBonus, MultiAttrBonus, MatchesBlockCondition e AffixHookLootModifier não alterados no diff fixado; [ficha individual](gems/overworld/royalty.md) conserva condições, custo de socket, valores e cadeia. [GEMS-CORE-8.9.0.md](GEMS-CORE-8.9.0.md) delimita dispatch, composição, sync, toggles e dependências.

## Mapeamento individual de consumidores

O valor por pureza Flawed/Normal/Flawless/Perfect é 0.05/0.075/0.10/0.15, um modificador por atributo do capacete. Fórmula host: subtotal após ADD_VALUE e ADD_MULTIPLIED_BASE, multiplicado sucessivamente por (1+m), clamp da instância; se subtotal zero, permanece zero. Atributo ausente na entidade não cria instância ou efeito. Fichas de afixos abaixo são evidências dos consumidores, não transferência de valores de afixo.

| Atributo | Fronteira causal e evidência reutilizada |
|---|---|
| generic.max_health | teto de HP, LivingEntity getMaxHealth/onAttributeUpdated; não cura automática; [Blessed](affixes/armor/attribute/blessed.md). |
| generic.knockback_resistance | LivingEntity.knockback multiplica força por 1−resistência; [Stalwart](affixes/armor/attribute/stalwart.md). |
| generic.movement_speed | deslocamento/velocidade de LivingEntity, não velocidade universal; supressão por toggles de botas pode limitar bônus positivo de Player; [Windswept](affixes/armor/attribute/windswept.md). |
| generic.attack_damage | Player.attack e Mob.doHurtTarget/tryAttack na referência host; força de ataque, mitigação e efeitos posteriores; [Melee](MELEE-ATTRIBUTE-AFFIXES-8.8.0.md). |
| generic.attack_knockback | knockback no ataque bem-sucedido sujeito à resistência do receptor; [Forceful](affixes/melee/attribute/forceful.md). |
| generic.attack_speed | Player.getAttackStrengthScale, período 20/S e dano carregado; [Melee](MELEE-ATTRIBUTE-AFFIXES-8.8.0.md). |
| generic.armor | AA ALCombatRules.getDamageAfterArmor, A/(A+armor) no default; bypass e fórmula configurável; [Ironforged](affixes/armor/attribute/ironforged.md). |
| generic.armor_toughness | AA getBypassResistance, min(0.02*toughness,0.6) default; não multiplicador universal de defesa; [Steel Touched](affixes/armor/attribute/steel-touched.md). |
| generic.luck | GenContext.forPlayerAtPos, loot context e pesos, não chance universal de drop; [Fortunate](affixes/armor/attribute/fortunate.md). |
| generic.step_height | LivingEntity.maxUpStep, Entity.collide; toggle pode suprimir bônus positivo; [Elastic](affixes/armor/attribute/elastic.md). |
| player.block_interaction_range | Player.canInteractWithBlock, distância olho–AABB, validações de servidor, RadialUtil trace; [Lengthy breaker](affixes/breaker/attribute/lengthy.md). |
| player.entity_interaction_range | Player.canInteractWithEntity, validações de servidor e pick cliente; [Lengthy melee](affixes/melee/attribute/lengthy.md). |
| armor_pierce | ALCombatRules.getDamageAfterArmor subtrai pierce após shred, ambos reduzidos por bypassResistance; [Piercing](affixes/melee/attribute/piercing.md). |
| armor_shred | ALCombatRules aplica armor*(1−shred*(1−resistance)); [Shredding](affixes/weapon/attribute/shredding.md). |
| arrow_damage | AttributeEvents.arrow, baseDamage*atributo no ingresso servidor, owner vivo, marker anti duplicação; [Ranged](RANGED-AFFIXES-8.8.0.md). |
| arrow_velocity | AttributeEvents.arrow, deltaMovement.scale(atributo) no mesmo ingresso; não alcance fixo. |
| cold_damage | meleeDamageAttributes/aux tracker, dano auxiliar e efeito slowness duração min(150,15*dmg) truncada, amplifier max(0,log2(round(dmg/5))); [Glacial](affixes/melee/attribute/glacial.md). |
| crit_chance | apothCriticalStrike, roll iterativo, chance decrementa 1; tag CANNOT_CRITICALLY_STRIKE impede; [Melee](MELEE-ATTRIBUTE-AFFIXES-8.8.0.md). |
| crit_damage | mesmo listener soma dano original*(critDmg−1) a cada sucesso, fator .85 por overcrit; vanillaCritDmg eleva multiplicador ao máximo entre original e atributo. |
| current_hp_damage | meleeDamageAttributes, atributo * HP atual do alvo, AuxDmgTracker e gates físico/directEntity; [Giant Slaying](affixes/melee/attribute/giant_slaying.md). |
| dodge_chance | AttributeEvents.dodge: atacante direto Player dentro do range ou Mob em melee range; ProjectileImpact sem filtro de distância adicional; seed UUID/tick alvo, roll <= chance; não esquiva todo dano. |
| experience_gained | blockBreak/mobXp, XP*atributo truncado int; mobXp exige attackingPlayer; [Experienced](affixes/breaker/attribute/experienced.md). |
| fire_damage | meleeDamageAttributes, AuxDmgTracker e fire ticks acrescidos (int)(10*dmg); [Infernal](affixes/melee/attribute/infernal.md). |
| ghost_health | registro base 0 [0,1000], sync, applyAttribs; sem implementação funcional stock de AA (prova abaixo). Não confundir com OVERHEAL. |
| healing_received | AttributeEvents.heal, amount*atributo, cancela se <=0; não max health; [CORE](GEMS-CORE-8.8.0.md). |
| life_steal | lifeStealOverheal, directEntity LivingEntity e dano físico, min(newDamage,preDamageHealth)*lifesteal quando >0.001, solicita heal sujeito ao consumidor; [Vampiric](affixes/melee/attribute/vampiric.md). |
| mining_speed | AttributeEvents.breakSpd HIGH, newSpeed*atributo; [Destructive](affixes/breaker/attribute/destructive.md). |
| overheal | lifeStealOverheal atual, cap=0.5*maxHealth; gain=min(cap−currentAbsorption,dmg*overheal) se atual<cap, attachment e setter interno, descrito abaixo. |
| prot_pierce | ALCombatRules.getDamageAfterProtection: subtrai pierce após shred se >0.001, proteção residual <=0 retorna amount; [Runebreaking](affixes/weapon/attribute/runebreaking.md). |
| prot_shred | mesmo consumidor, protPoints*(1−shred), teto AA 2.11.0 .90, redução default 1−min(.025*P,.85); [Nullifying](affixes/weapon/attribute/nullifying.md). |
| neoforge:swim_speed | LivingEntity.travel multiplica fator moveRelative no fluido padrão; jump/sink ±0.04*atributo no WATER_TYPE; [Aquatic](affixes/armor/attribute/aquatic.md). |

IDs acima usam minecraft para generic/player, apothic_attributes para atributos AA; lista integral com namespaces no JSON e na ficha. Nenhuma destas leituras constitui autorização de interceptação por Black Arcana.

## Ghost Health e Overheal

[AA 2.11.0](https://github.com/Shadows-of-Fire/Apothic-Attributes/tree/d596c092adff85c00207145d2a7a6b679e7f1275): árvore recursiva não truncada. Busca literal case-insensitive `ghost.health|ghostHealth` nos 53 arquivos Java de src/main/java retornou referências somente em ALConfig.java (default blocked attributes da apresentação), ApothicAttributes.java (applyAttribs) e api/ALObjects.java (registro). Nenhuma em listeners, mixins, regras de combate, utilitários, efeitos ou compatibilidades inspecionados. en_us.json blob c93052354e462a3546402abbd2454ce739adc388 declara a descrição "Not Yet Implemented". Reproduzir com git grep -inE 'ghost.health|ghostHealth' d596c092adff85c00207145d2a7a6b679e7f1275 -- src/main/java e consultar lang. Isto fecha a fronteira negativa do provider stock, não prova ausência de consumidores de outros mods ou datapacks.

ALObjects.java 1db4e239680668dad0b1f76c276715ef53559b1f; AttributeEvents.java 8d4037e3560dcdeff20abd005c52907580d56de2; ALCombatRules.java a80c270603d127ce4cbb69918328eee593a201e9; LivingEntityMixin.java 711c7b6086aa0ada9e7515713be42f14fa3fdd14; AttributesUtil.java d64498c42e743da65adbe6bd296c69fe785df6b1. OVERHEAL_ABSORPTION é attachment Float default 0, serializa valores positivos; tracker limitado pela absorção atual. Servidor getMaxAbsorption = original + tracked; cliente max(original,currentAbsorption); setter clamped trim no servidor quando tracked>current. Não somar bônus de Ghost Health à absorção nem prometer que o efeito do Overheal existe sem atributo positivo. Draw Speed base 1 [0,4], algoritmo discreto do histórico não alterado. PROT_SHRED clamp atual [0,.90]. Shield movimento negativo não é revertido automaticamente pelo toggle: este limita bônus acima do valor permitido, não força piso. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, STATIC_TECHNICAL_CATALOG_ONLY, NO_MUTATION, NOT_VERIFIED, NOT_TESTED.

## Versão declarada 8.8.0 — fechamento dos consumidores

Apotheosis 8.8.0, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`; AA 2.10.1 / AE 1.6.2 / Placebo 9.9.2 conforme modlist 44fb4488cc4dd6a316f13e3ed29dc070086f0b3a. A tabela da gema é idêntica. A fronteira de 31 atributos pode reutilizar os consumidores demonstrados na versão histórica e a comparação de fontes AA. [Diff oficial 2.10.1→2.11.0](https://github.com/Shadows-of-Fire/Apothic-Attributes/compare/686361b2c7b0e76bf4158890bb8a2e42ef805622...d596c092adff85c00207145d2a7a6b679e7f1275): seis arquivos Java modificados (ALObjects, AttributesLibClient, AttributeEvents, LivingEntityMixin, KnowledgeEffect, AttributesUtil), nenhum Java adicionado/removido, todos com patch disponível e nenhuma linha de delta referenciando ghost.health/ghostHealth (case-insensitive). Isso, junto à busca anterior nos 53 arquivos Java da 2.11.0, demonstra que os únicos locais de referência stock de Ghost Health permanecem os três já enumerados; ALObjects 2.10.1 (blob 18d281a8f884d5f5034b00ce30952e27523e4af3, relido) confirma base 0, faixa 0..1000, sync. en_us.json histórico identificado na ficha declara não implementado; não presumir consumidor de terceiros. Reproduzir comparando ambos commits e git grep -inE 'ghost.health|ghostHealth' 686361b2c7b0e76bf4158890bb8a2e42ef805622 -- src/main/java.

Na 2.10.1, lifeStealOverheal escreve absorção interna min(0.5*maxHealth, atual+dmg*overheal) quando overheal>0 e atual abaixo do cap; não há tracking separado ou extensão de getMaxAbsorption da 2.11.0. PROT_SHRED cap 1.0; ALCombatRules preservado, aplicar shred antes de pierce, não confundir com redução de dano global. O cap 0.90, a proteção de absorção do novo attachment e os toggles 8.9.0 não pertencem à versão declarada. O modificador zero de alcance de ItemAttributeModifierEvent da AA 2.10.1 não aumenta alcance. Os demais consumidores da tabela e histórico permanecem aplicáveis no escopo causal fixado, sem supor estatísticas efetivas ou configurações de outros mods. Fonte stock e hash histórico; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
