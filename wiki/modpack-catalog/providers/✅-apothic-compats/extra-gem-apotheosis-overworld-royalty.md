# Extra Gem Apotheosis Overworld Royalty

**✅ Contrato técnico estático certificado (carregamento condicionado)** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:overworld/royalty`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/overworld/royalty`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/overworld/royalty.json) — blob `4a70223133709c6a24f3fa6fe7f9460664627ddc`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:all_stats`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attributes":["minecraft:generic.max_health","minecraft:generic.knockback_resistance","minecraft:generic.movement_speed","minecraft:generic.attack_damage","minecraft:generic.attack_knockback","minecraft:generic.attack_speed","minecraft:generic.armor","minecraft:generic.armor_toughness","minecraft:generic.luck","minecraft:generic.step_height","minecraft:player.block_interaction_range","minecraft:player.entity_interaction_range","apothic_attributes:armor_pierce","apothic_attributes:armor_shred","apothic_attributes:arrow_damage","apothic_attributes:arrow_velocity","apothic_attributes:cold_damage","apothic_attributes:crit_chance","apothic_attributes:crit_damage","apothic_attributes:current_hp_damage","apothic_attributes:dodge_chance","apothic_attributes:experience_gained","apothic_attributes:fire_damage","apothic_attributes:ghost_health","apothic_attributes:healing_received","apothic_attributes:life_steal","apothic_attributes:mining_speed","apothic_attributes:overheal","apothic_attributes:prot_pierce","apothic_attributes:prot_shred","neoforge:swim_speed"],"operation":"add_multiplied_total","values":{"flawed":0.025,"normal":0.05,"flawless":0.075,"perfect":0.1}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; AllStatsBonus usa mapa de pureza discreto e emite um modificador por atributo com salt indexado. Não somar categorias ou extrapolar purezas. Categorias stock e consumidores delimitados abaixo. Dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; sockets e pureza pertencem ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/overworld/royalty.json), blob `c0d78f19c780e41604ecf1c71887eaaeb6d4ae58`; unique=true, min_purity=flawed; categorias stock `apotheosis:helmet, apotheosis:breaker, apotheosis:bow, apotheosis:shield`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Cadeia causal e composição — Nível 2

A modlist publicada mantém #030 Apotheosis 8.8.0, #033 Apothic Compats 0.2.4.2, #034 Apothic Attributes 2.10.1 e #211 Curios 9.6.1. As fichas do host que também contêm revisão 8.9.0 são usadas **somente nas seções históricas 8.8.0**. A divergência entre o registro mais novo no Black Arcana e a modlist não autoriza substituir a versão declarada. Não foi relido JAR. [AllStatsBonus.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/special/AllStatsBonus.java), blob 1a394ff19208d9931884c21560bd759c30b8aef5: CODEC usa GemClass, operação, Purity.mapCodec(float), HolderSet de atributos do registry; supports testa presença da pureza; addModifiers(GemInstance, StackAttributeModifiersEvent):void emite o mesmo m por Holder com salt 0..30 em ordem da lista resolvida, ID da gema/categoria/socket/salt, grupo da categoria; skipModifierIds usa a mesma sequência. Nenhuma escolha aleatória. O tooltip m×100 não mede dano, HP, distância ou chance absolutos.

Para cada atributo presente no portador: B=base+ΣADD_VALUE, X=B×(1+ΣADD_MULTIPLIED_BASE)×Π(1+ADD_MULTIPLIED_TOTAL), clamp do tipo após composição. Royalty acrescenta um fator 1+m antes do clamp, m=0,025/0,05/0,075/0,1. Não é +10 pontos percentuais de crítico/esquiva/lifesteal: com crítico chance base 0,05 e perfect isolada, 0,055 (5,5%), não 15%; atributos com base zero e sem modificador aditivo permanecem zero. Atributo negativo (luck) pode tornar-se mais negativo. Não garantir aplicação em entidade sem atributo, slot inválido ou outro datapack. A gema possui exatamente os 31 IDs explícitos acima; não escala automaticamente spell power, mana, cooldown reduction, projectile_damage ou outros atributos.

## Consumidores: 12 atributos vanilla e 1 NeoForge

Referências: [armadura 8.8.0](../✅-apotheosis/ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md), [melee 8.8.0](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md), [atributos vanilla](EVIDENCE-EXTRA-GEM-ATTRIBUTE-CONSUMERS-1.21.1.md). Espelho 1.21.1 declarado, não fonte Mojang nem prova binária; NeoForge 21.1.250 pinado.

| ID (prefixo minecraft: salvo indicação) | Base/faixa declarada e consumidor |
|---|---|
| generic.max_health | 20 [1,1024]; LivingEntity.getMaxHealth/setHealth limita vida corrente; updateAttributes reduz HP acima do teto. Não cura jogador ao equipar. Exceção não-player da rota detectEquipmentUpdates no mixin Apotheosis não é comprovada para slots Curios. |
| generic.knockback_resistance | 0 [0,1]; knockback usa força do evento ×(1−R); força ≤0 encerra; não toda movimentação. |
| generic.movement_speed | registro 0,7, jogador 0,1 [0,1024]; Player.getMovementSpeed/tickMovement e LivingEntity.travel, aceleração solo speed×0,21600002/fricção³; ramos aéreos e voo não são multiplicação universal. |
| generic.attack_damage | registro 2, jogador 1 [0,2048]; Player.attack calcula dano base efetivo ×(0,2+0,8h²), encantamento separado ×h, crítico e mitigação posteriores; riptide usa dano próprio. |
| generic.attack_knockback | 0 [0,5]; getKnockbackAgainst/Player.attack e Mob.doHurtTarget, força de ataque com encantamentos e sprint condicional; knockback passa pela resistência do alvo. |
| generic.attack_speed | 4 [0,1024]; h=clamp((ticks+0,5)/(20/S),0,1) no ataque vanilla. Não é cooldown de magia. |
| generic.armor | 0 [0,30] vanilla, limites podem ser alterados pelo host; getArmorValue/truncagem, mitigação ALCombatRules sob gates de dano e configuração. |
| generic.armor_toughness | 0 [0,20] vanilla; resistência a shred/pierce default min(T×0,02;0,6). Não somar como armadura. |
| generic.luck | 0 [-1024,1024]; Player.getLuck e contexto loot; LeafEntry max(floor(weight+quality×luck),0), Apotheosis TieredWeights usa round. |
| generic.step_height | 0,6 [0,10] blocos; LivingEntity.getStepHeight e Entity.adjustMovementForCollisions: degrau condicionado a bloqueio horizontal, solo/colisão descendente, melhora de movimento e espaço; passageiro Player pode elevar mínimo para 1. Não teleporta. |
| player.block_interaction_range | 4,5 [0,64] blocos; PlayerEntity.getBlockInteractionRange e canInteractWithBlockAt: distância quadrática mínima olho–caixa do bloco <(R+adicional)². ServerPlayNetworkHandler.onPlayerInteractBlock usa adicional 1 e valida coordenada de hit antes de dispatch; não remove demais validações. |
| player.entity_interaction_range | 3 [0,64] blocos; canInteractWithEntity/In usa bounding box e distância quadrática <(R+adicional)²; servidor usa adicional 1 e filtros de mundo/entidade. Não alcance de cast universal. |
| neoforge:swim_speed | 1 [0,1024]; LivingEntity.travel multiplica aceleração aquática no caminho padrão, ILivingEntityExtension.jumpInFluid/sinkInFluid ±0,04×S apenas WATER_TYPE; custom fluid handler pode desviar. |

Prova adicional de alcance de bloco e entidade: [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) blob 0129bf3cf770b84040f6cc3f90abc8faa145ce65, [ServerPlayNetworkHandler.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/server/network/ServerPlayNetworkHandler.java) blob 882358955764ad0e269798484fab5c418f6d3b63; [EntityAttributes.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java) blob 4d07dec63df6136d1bedad19706efde5abacfd15. Reuso das seções históricas de [Elastic](../✅-apotheosis/affixes/armor/attribute/elastic.md), [Windswept](../✅-apotheosis/affixes/armor/attribute/windswept.md), [Forceful](../✅-apotheosis/affixes/melee/attribute/forceful.md), [Lengthy](../✅-apotheosis/affixes/melee/attribute/lengthy.md), [Blessed](../✅-apotheosis/affixes/armor/attribute/blessed.md) e [Aquatic](../✅-apotheosis/affixes/armor/attribute/aquatic.md).

## Consumidores: 18 atributos de Apothic Attributes 2.10.1

[ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java) blob 18d281a8f884d5f5034b00ce30952e27523e4af3; [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) blob 9d20549dbbba4270ac9462a9401e71002c387968. Cada link abaixo aponta para o contrato técnico de fonte exata do consumidor, não novo objeto deste addon.

| ID (prefixo apothic_attributes:) | Base/faixa e rota |
|---|---|
| [armor_pierce](../✅-apothic-attributes/attributes/armor-pierce.md) | 0 [0,1000]; ALCombatRules subtrai P×(1−resistência de toughness) após shred quando P>0,001. |
| [armor_shred](../✅-apothic-attributes/attributes/armor-shred.md) | 0 [0,2]; armadura ×(1−S×(1−resistência)), se S>0,001; dano negativo de armadura segue config, não ignora gates. |
| [arrow_damage](../✅-apothic-attributes/attributes/arrow-damage.md) | 1 [0,10]; join AbstractArrow servidor com owner living e marker livre; baseDamage×A, não dano final. |
| [arrow_velocity](../✅-apothic-attributes/attributes/arrow-velocity.md) | 1 [0,10]; join aplica fator vetorial; [passe independente Compats](projectile-velocity.md) produz A² quando ambos elegíveis e mesmo valor lido; markers distintos; não confundir com projectile_damage. |
| [cold_damage](../✅-apothic-attributes/attributes/cold-damage.md) | 0 [0,1000]; aux físico direto, d=força×atributo, sweep cap; sucesso hurt aplica slowness min(150,15d) ticks, amp=max(0,log2(round(d/5))). |
| [crit_chance](../✅-apothic-attributes/attributes/crit-chance.md) | 0,05 [0,10]; apothCriticalStrike, causador living e tipo elegível, enquanto RNG≤C e M>1, soma D original×(M−1), C−=1, M×=0,85. |
| [crit_damage](../✅-apothic-attributes/attributes/crit-damage.md) | 1,5 [1,100]; M na fórmula anterior e vanillaCritDmg usa max(multiplier anterior,M) quando crítico vanilla. |
| [current_hp_damage](../✅-apothic-attributes/attributes/current-hp-damage.md) | 0 [0,1]; primeiro auxílio, bruto A×HP atual, força e sweep como demais auxiliares, tag física e cannot_critically_strike. |
| [dodge_chance](../✅-apothic-attributes/attributes/dodge-chance.md) | 0 [0,1]; incoming melee dentro do alcance ou ProjectileImpact ENTITY living; RNG resemeado por tick/UUID, comparação ≤; cancela evento em sucesso, não garante independência entre golpes. |
| [experience_gained](../✅-apothic-attributes/attributes/experience-gained.md) | 1 [0,1000]; BlockDropsEvent com breaker living e LivingExperienceDropEvent com attackingPlayer, (int)(XP×A); não XP de missões. |
| [fire_damage](../✅-apothic-attributes/attributes/fire-damage.md) | 0 [0,1000]; aux físico direto, d=força×A com cap sweep, sucesso hurt soma (int)(10d) ticks de fogo; tipo auxiliar magic/bypass armor. |
| [ghost_health](../✅-apothic-attributes/attributes/ghost-health.md) | 0 [0,1000]; registro e aplicação aos living comprovados, censo nominal nativo não encontrou consumidor de regeneração/vida extra. Não promete efeito; consumidor externo ou indireto não excluído. |
| [healing_received](../✅-apothic-attributes/attributes/healing-received.md) | 1 [0,1000]; LivingHealEvent HIGH amount×A do receptor, cancela se ≤0; não cria cura. |
| [life_steal](../✅-apothic-attributes/attributes/life-steal.md) | 0 [0,10]; post físico direto living, cura solicitada min(newDamage,HP prévio)×A quando A>0,001. |
| [mining_speed](../✅-apothic-attributes/attributes/mining-speed.md) | 1 [0,10]; BreakSpeed HIGH multiplica velocidade do evento do jogador. |
| [overheal](../✅-apothic-attributes/attributes/overheal.md) | 0 [0,10]; post físico direto living após lifesteal, se A>0 e absorção<maxHP/2, setter interno min(maxHP/2, absorção+d×A), d=min(newDamage,HP prévio). |
| [prot_pierce](../✅-apothic-attributes/attributes/prot-pierce.md) | 0 [0,34]; ALCombatRules.getDamageAfterProtection subtrai P após shred se >0,001, proteção≤0 retorna D; default D×(1−min(0,025×proteção,0,85)) quando positiva. |
| [prot_shred](../✅-apothic-attributes/attributes/prot-shred.md) | 0 [0,1]; proteção×(1−S) antes de pierce se S>0,001, mesma mitigação, não vulnerabilidade por proteção negativa. |

Auxílios: meleeDamageAttributes exige servidor, alvo vivo, directEntity LivingEntity, physical e não is_non_physical, !noRecurse; ordem current HP → fire → cold; AuxDmgTracker exige bruto>0,001, força≥0,55, sweep min(d,1+ratio×d), mantém estado por tipo e restaura invulnerability em finally; força e dano efetivo não são fixos. Não disparar novamente por uma perk. ALCombatRules usa toughness resistência default min(0,02T,0,6), fórmulas configuráveis; armadura efetiva X>0 usa D×A/(A+X), A=10 se D<20 ou 10+(D−20)/2; X≤0 usa D×(1+0,015×−X) default. Não inferir mitigação quando tipo bypass. Os consumidores acima usam valores efetivos do host, não magnitude bruta da gema.

## Custos, estado, autoridade e validação

SocketHelper/SocketingRecipe valida e grava cópia da stack e gema no componente SOCKETED_GEMS; consumo nativo do smithing. CurioAttributeModifierEvent HIGH adapta slots e publica StackAttributeModifiersEvent; grupo/category e socket válidos são precondições, nenhum alvo externo selecionado pela gema. Desequipar/invalidar socket remove participação no cálculo pela rota host; não criar cooldown, mana, carga ou estado Black Arcana. Curios 9.6.1 declara NeoForge >=21.1.265 na fonte, contra 21.1.250 da modlist, logo não presumir launch. [Curios](EVIDENCE-CURIOS-9.6.1.md). Reproduzir pela revisão e blobs dos JSONs, AllStatsBonus, ALObjects, consumidores e referências; não executado JAR, não verificado SHA-256, config real, QA ou hook. STATIC_TECHNICAL_CATALOG_ONLY / PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
