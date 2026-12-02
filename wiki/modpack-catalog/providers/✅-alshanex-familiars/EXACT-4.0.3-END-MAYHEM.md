# End Mayhem em Alshanex’s Familiars 4.0.3

Este contrato cobre o cast, o efeito no portador, a seleção periódica, o portal visual e as sete variantes de projétil. Inclui a rota de IA do Dragon Warrior. `STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. [Ficha individual](spells/end-mayhem.md) · [Manifesto reproduzível](EXACT-4.0.3-END-MAYHEM.json)

## Artefatos e registros

| Artefato | Versão | CurseForge projeto/arquivo | SHA-1 |
|---|---|---|---|
| Alshanex’s Familiars | 4.0.3 | 1171602/8675568 | `e5051c2385a426d05bf203ba8081a23d891f6686` |
| Iron’s Spells ’n Spellbooks | 3.16.3 | 855414/8680204 | `017fd8140c477f9ae602cf95594f1c23bef1d6e3` |
| FamiliarsLib | 1.7.1 | 1316458/8059464 | `7fa3f3116e35c12456425ae195924ced33fcc2eb` |

O verificador também confere SHA-256 e tamanho dos três JARs antes de examinar suas classes. O manifesto guarda nomes, descritores, hashes e referências selecionadas a operações. Os JARs e os corpos de métodos de terceiros ficam fora do repositório.

`PetSpellRegistry.<clinit> @76–86` cria `EndMayhemSpell`, registra-o e grava `MAYHEM`. O construtor usa `alshanex_familiars:end_mayhem` como ID próprio. `EffectRegistry.<clinit> @14–24` registra um efeito com o mesmo ID no registro de efeitos. A fábrica do efeito usa `EndMayhemEffect` e categoria `HARMFUL`. O índice conserva uma identidade de magia, e o efeito e os projéteis são consumidores dessa identidade.

## Cast e escala

O construtor declara raridade mínima RARE, escola Ender, máximo 8, cooldown 120 s, `castTime=40`, `baseManaCost=70`, `manaCostPerLevel=10`, `baseSpellPower=8` e `spellPowerPerLevel=1`. O cast é `LONG`. `allowCrafting()` e `allowLooting()` retornam falso. Isso informa as gates genéricas consultadas pelo Iron’s e deixa entrega por datapack, comando ou addon sob a autoridade da origem correspondente.

`AbstractSpell` lê as configurações do spell para raridade, nível máximo, escola, mana, poder e cooldown. Em um ator vivo, o multiplicador `P` resulta de `POWER_MULTIPLIER × SPELL_POWER × SchoolType.getPowerFor(ator)`. Com a escola padrão, o terceiro termo é o atributo Ender. O código do Iron’s usa conversões entre `float` e `double`. `getManaCost` retorna `trunc((70 + 10(L−1)) × MANA_MULTIPLIER)`. `getSpellCooldown` usa `trunc(COOLDOWN_IN_SECONDS × 20)`. `getEffectiveCastTime` aplica o atributo de tempo de cast e o helper de soft cap do Iron’s sobre o tempo base do feitiço.

`attemptInitiateCast` e `castSpell` distinguem checks da origem, tentativa de cast, consumo e cooldown. Os eventos do Iron’s podem cancelar a tentativa e alterar o débito do cast de jogador. `EndMayhemSpell.onCast @5–38` solicita o efeito no próprio ator, guarda o amplificador e a duração calculados, descarta o retorno de `addEffect` e chama `AbstractSpell.onCast`. O efeito usa ambient falso, partículas próprias do status ocultas e ícone visível.

| Propriedade | Valor usado |
|---|---|
| Amplificador ao aplicar | `A = 8 + trunc((L−1) × P_cast)` |
| Duração em ticks do efeito | `trunc((20 + 2(L−1) × P_cast) × 20)` |
| Limite de candidatos por execução periódica | `A + 10` |
| Dano configurado por projétil | `D = 7 + (A−7) × P_tick` |
| Exibição de dano | `getUniqueInfo @11–20` chama o mesmo helper de dano com o nível e os atributos avaliados para a interface. |

O amplificador guarda a contribuição do poder no cast. O dano roda novamente com o poder do portador ao disparar. `getDamageFromAmplifier` usa 1 se recebe ator nulo. Em `P_cast = P_tick = 1`, nível 1 pede 400 ticks, com amplificador 8 e dano configurado 8. Nível 8 pede 680 ticks, amplificador 15 e dano configurado 15. Esses valores são anteriores ao impacto, resistências, gates de equipe e à aceitação de `hurt`.

## Seleção e geração periódica

`EndMayhemEffect.shouldApplyEffectTickThisTick` aceita o restante da duração divisível por 30. `applyEffectTick` consulta entidades vivas numa caixa derivada do corpo do portador e expandida em X/Y/Z por (10, 4, 10). O predicado pede `distanceToSqr < 100` e exclui os casos rejeitados por `isFriendlyFireBetween(candidato, portador)`. Essa ordem importa para o fallback `isAlliedTo` do Iron’s. O helper também resolve invocadores `IMagicSummon` quando disponíveis, consulta veículo raiz, PvP e regras de time. A elegibilidade efetiva de outro familiar depende ainda das relações nativas do FamiliarsLib.

A lista é truncada com `subList(0, min(size, A+10))`, na ordem devolvida pelo mundo. O efeito calcula um ponto sobre uma hemisfera de raio 10 acima do centro corporal de cada alvo e orienta o projétil para esse centro. Pede um portal visual de 15 ticks, depois cria e configura o projétil com posição, ângulos, movimento e `D`. `Level.addFreshEntity @302/356` retorna um booleano descartado. A montagem do projétil usa o portador como owner passado ao construtor. Seleção inicial e vítima colisional podem divergir.

| Resultado de `FrozenUtils.getMagicProjectile` | Sorteio | Probabilidade da escolha |
|---|---:|---:|
| Dragon Egg | 1 | 5% |
| Chorus Flower | 2 | 5% |
| End Stone | 3–6 | 20% |
| Purpur Bricks | 7–9 | 15% |
| Purpur Pilar | 10–12 | 15% |
| Magic Arrow | 13–16 | 20% |
| Magic Missile | 17–20 | 20% |

Cada chamada usa `Random.nextInt(20) + 1`. Os números descrevem a escolha da classe. O número de entidades realmente inseridas, trajetórias e vítimas aceitas depende do mundo e dos eventos do host.

## Origem Dragon Warrior

`DragonWarriorPetEntity.createAttackGoal(FF) @179–200` fornece MAYHEM a `WarlockAttackGoal.setSingleUseSpell`. O `WizardAttackGoal` delegado sorteia inclusivamente a espera 2000–2400 e um nível entre os dois parâmetros inteiros. O atraso é consumido na lógica do goal com alvo. O ramo de uso único grava a flag antes de solicitar `initiateCastSpell`.

Nos defaults de FamiliarsLib, `getOriginalQualityValues()` produz 0,1 e 0,3 e `getTrinketQualityValues()` produz 0,4 e 0,6. `initializeAttackGoal` e `updateGoalSafely` encaminham essas duplas, e a conversão `f2i` do Dragon Warrior produz [0,0] para esse uso único. `SpellData` recebe o nível sem clamp no caminho inspecionado. O valor pedido pela IA é, portanto, 0 nas duas configurações padrão verificadas. Admissão e conclusão em jogo dependem do goal, do ator e do cast do host. O atraso do goal e o cooldown configurável da magia são controles distintos.

## Movimento e colisão herdados

`AbstractMagicProjectile.shoot(Vec3)` multiplica o vetor recebido por `getSpeed()`. Como o efeito fornece direção normalizada, os valores da tabela são magnitudes iniciais nominais. Os construtores das sete classes ativam `noGravity`. O tick base percorre homing, detecção, deslocamento e rotação, com descarte quando `tickCount > 300`. A primeira idade que ultrapassa o limite é 301, condicionada ao processamento da entidade. `checkDespawn` consulta se o chunk está dentro do intervalo de ticking e pode descartar. Seu acionamento externo é separado de `tick`. Antimagia pede efeito de impacto e descarte.

O host combina o filtro vanilla de `Projectile.canHitEntity` com exclusão do owner e de alianças em ambos os sentidos. A caixa de busca do segmento é expandida pelo movimento e inflada em 0,1. A tolerância passada ao teste de interseção é 0,3 e a lista é ordenada pela distância da interseção. `handleHitDetection` usa o clip de blocos COLLIDER sem fluidos. Quando `collidesWithBlocks()` é verdadeiro, o clip limita o segmento da busca de entidades. As colisões com entidades passam por `ProjectileImpactEvent`, cujo cancelamento impede o `onHit` daquela entidade. O callback de bloco pode ser chamado no caminho final, inclusive quando a subclasse permite atravessar blocos. `onHit` delega a `Projectile.onHit` antes da guarda de efeitos visuais.

| Variante | Registro | Tamanho nominal (largura × altura) | Velocidade inicial nominal | Solicitações de impacto |
|---|---|---:|---:|---|
| Dragon Egg | `alshanex_familiars:dragon_egg_entity` | 1 × 1 | 1 | Dano direto e em área com MAYHEM. Cria círculo FIRE_FIELD. |
| Chorus Flower | `alshanex_familiars:chorus_flower_entity` | 1 × 1 | 1 | Dano MAYHEM e tentativas de teleporte da vítima atingida. |
| End Stone | `alshanex_familiars:end_stone_entity` | 1 × 1 | 1 | Empurrão e dano MAYHEM. |
| Purpur Bricks | `alshanex_familiars:purpur_bricks_entity` | 1 × 1 | 1 | Empurrão e dano MAYHEM. |
| Purpur Pilar | `alshanex_familiars:purpur_pilar_entity` | 1 × 1 | 1 | Empurrão e dano MAYHEM. |
| Magic Arrow | `irons_spellbooks:magic_arrow` | 0,8 × 0,8 | 2,7 | Fonte de Magic Arrow, perfuração ilimitada e deduplicação por UUID. |
| Magic Missile | `irons_spellbooks:magic_missile` | 0,5 × 0,5 | 2,5 | Fonte de Magic Missile e consumo do impacto pelo helper do host. |

As cinco fábricas do mod registram `sized(1.0f,1.0f)`, categoria MISC e argumento de tracking 64. A origem de Magic Arrow usa o construtor de tamanho normal. O tipo menor de flecha do Iron’s possui outro binding. Os valores de tracking e o tamanho do registro têm funções distintas da tolerância do raycast e da seleção periódica.

`getDamageSource(this, getOwner())` associa o projétil à entidade direta e atribui a causa ao owner resolvido. As cinco variantes do Alshanex usam `PetSpellRegistry.MAYHEM`, enquanto Arrow e Missile usam `MAGIC_ARROW_SPELL` e `MAGIC_MISSILE_SPELL`. As três magias declaram Ender como escola padrão, cujo registro indica `irons_spellbooks:ender_magic`. Tags, efeitos do host e resistência podem mudar a liquidação. `DamageSources.applyDamage` consulta resistência, a política de friendly-fire e a decisão de `hurt`. Metadados de fonte continuam úteis para atribuir a causa original do feitiço composto.

## End Stone e Purpur

As três variantes usam a mesma cadeia. `onHitEntity @2` chama o super. `EntityHitResult.getEntity @6` fornece o alvo efetivamente atingido. Em seguida, `push @70` aplica impulso a partir do yaw do projétil, com magnitude horizontal de 1,3 e adição vertical de 0,1. `applyDamage @97` recebe o `D` armazenado, com fonte MAYHEM. O booleano é ignorado e o projétil solicita descarte em `@102`. O empurrão pode ser solicitado ainda que o dano seja recusado. Colisão com bloco segue o super e pede descarte sem dano adicional próprio. Os três corpos usam apenas o alvo de colisão, sem busca secundária de alvos.

O super do Iron’s pode encaminhar escudos ao callback de bloco. O override continua depois do retorno do super e pode alcançar o pedido de empurrão e dano mesmo após o descarte solicitado no caminho de bloco. A ordem real sob escudo e eventos deve ser observada na QA. Os modelos de End Stone e Purpur representam os projéteis visualmente.

## Dragon Egg e Dragon Circle

`DragonEggEntity.onHitEntity` executa o super e, no ramo servidor, solicita dano direto `D` com MAYHEM em `@44`. Escreve `invulnerableTime=0` na entidade em `@49–50` e usa a posição dela como centro. O ramo de bloco usa o centro do bloco. Ambos consultam LivingEntity numa caixa de ±3 nos três eixos. O predicado exige `distância horizontal² < 9`, alvo diferente do owner, `isPickable()`, filtro do Iron’s e linha de visão do centro da explosão mais 1,5 em Y ao centro corporal do candidato. Para cada elegível, pedem `D` e chamam `ignoreNextKnockback`. A entidade do dano direto pode voltar na consulta de área caso passe nos filtros.

Os ramos de entidade e bloco criam `DragonCircleEntity` de duração **100 ticks**, raio 3, flag circular e dano **0,1 × D**. No ramo de entidade, os setters aparecem em `@187/197/204/209` e a inserção em `@224`. No ramo de bloco, estão em `@143/153/159/164` e a inserção em `@179`. O retorno booleano de inserção é descartado. O registro usa dimensão nominal 4 × 1,2, e a largura efetiva calculada por `AoeEntity.getDimensions` nesse raio é 6, com altura 1,2. O relógio do host usa reapplication delay padrão **10 ticks**. `AoeEntity.checkHits` consulta a caixa do círculo com inflação padrão zero. Exige o filtro do projétil e, com a flag circular, distância **3D² < raio²**. `canHitTargetForGroundContext` exige alvo no chão ou `alvoY − círculoY < 0,5`. Esse teste é diferente da distância horizontal da explosão do ovo. O filtro exclui o owner e aliados reconhecidos por ele e passa pelo teste vanilla.

`DragonCircleEntity.applyEffect` usa `ISSDamageTypes.FIRE_FIELD` para criar a fonte com o owner, pede `ignoreNextKnockback` e chama `LivingEntity.hurt @43` diretamente. O círculo tem identidade de fonte própria, e o dano do cast pode passar por esse caminho sem um segundo débito. Se o super do ovo encaminhar impacto de escudo ao caminho de bloco, o override de entidade continua ao voltar. Tratar os pedidos de dano e círculo dessa sequência como tentativas. Elas precisam de observação de aceitação e deduplicação em jogo.

## Chorus Flower

`ChorusFlowerEntity.onHitEntity` delega ao super, testa LivingEntity e a rota de servidor, aplica `D` com MAYHEM em `@56` e zera a invulnerabilidade em `@61–62`. Em seguida testa até **16** destinos da vítima com o RNG dela. X e Z recebem deslocamentos em [−8, 8). Y recebe um deslocamento inteiro em [−8, 7], limitado pela altura lógica da dimensão. O alvo pode desmontar antes da tentativa.

A classe chama `EventHooks.onChorusFruitTeleport @201` e usa as coordenadas devolvidas em `randomTeleport @223`. A consulta direta de `isCanceled` não aparece nesse override. A aceitação e os gates de proteção do host devem ser verificados separadamente. Ao obter sucesso, emite `GameEvent.TELEPORT` na posição capturada antes da tentativa, reinicia distância de queda e termina o loop. Jogadores passam por reset do contexto de impulso. O projétil pede descarte ao terminar. No bloco, o caminho próprio chama o super e também descarta.

## Magic Arrow e Magic Missile

Arrow chama `setInfinitePiercing()` no construtor e `collidesWithBlocks()` retorna falso. O callback de entidade usa o dano armazenado e a fonte de Magic Arrow. Registra o UUID atingido ainda que o dano seja negado e chama `consumeEntityImpact(hit,true)`. No callback de bloco, o contador sobe a cada mudança de posição em relação ao contato imediatamente anterior. A comparação usa o valor anterior e pede descarte na sétima mudança contada a partir de zero. Blocos continuam participando do callback e da contagem.

Missile usa a fonte de Magic Missile. A rotina de entidade chama `consumeEntityImpact(hit,true)` após o pedido de dano e o caminho de bloco chama descarte. Sem alteração em pierce ou ricochet, a base consome o impacto. O helper checa se o projétil já foi removido, tenta ricochet e depois resolve pierce ou descarte. O efeito End Mayhem não aciona homing, cursor homing ou ricochet nos corpos examinados. Esses campos permanecem sob a autoridade do host.

## Portal visual

O portal tem dimensão registrada 2 × 2, argumento de tracking 10, atualização configurada de 20 ticks e duração local de 15 ticks na criação pelo efeito. `VisualPortalEntity.tick` usa pré-decremento e solicita descarte ao atingir zero ou menos. O timer aparece como `ticksToLive` no NBT. O cliente solicita partículas de moldura, e a remoção pode solicitar Spark. O callback de antimagia descarta no servidor. A classe visual tem lifecycle próprio, sem aplicação de dano, seleção de vítimas ou teleporte.

## Reprodução e fronteiras

Use Java 21 e os três JARs da tabela.

```sh
python3 docs/qa/alshanex_403_end_mayhem.py \
  --alshanex /caminho/alshanex_familiars-1.21.1_v4.0.3.jar \
  --irons /caminho/irons_spellbooks-1.21.1-3.16.3.jar \
  --familiarslib /caminho/familiarslib-1.7.1.jar --verify
```

A reprodução verifica métodos descritos e campos de configuração, efeito lido e lançado, seleção, fábricas, variantes de colisão, dano e chamadas de IA. O SHA do snapshot Minecraft usado como contexto local para veículo raiz não é parte deste selo. O host completo precisa de ensaio para caster, aliado, familiar do mesmo dono, escudo, spawn abortado, recarga de atributo durante o efeito, repetição de dano do ovo e teleporte cancelado ou recusado. Black Arcana, RPG Skill Tree e Enshrouded podem consultar este contrato para design. A mutação de tamanho, tempo, alvos, dano ou Mastery ainda exige prova própria de autoridade. O recorte físico completo do mod permanece em aberto.
