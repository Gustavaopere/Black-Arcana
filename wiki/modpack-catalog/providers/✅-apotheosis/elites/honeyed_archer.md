# Honeyed Archer — Elite

**⚠️ Contrato técnico parcial — Apotheosis 8.8.0.**

## Identidade e proveniência

Arqueiro elite montado em abelha. Registry apothic_elites; codec apotheosis:elite; ID `apotheosis:overworld/honeyed_archer`. [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/overworld/honeyed_archer.json), SHA-1 blob `4002ecd4e8a1b6aa0ce73c5bb3770da9b62d0913`. JAR declarado Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte pinada; sem releitura física. [Dossiê compartilhado](../ELITES-8.8.0.md).

## Ativação e targeting

Tipos Minecraft: skeleton, stray, bogged. Overworld; Frontier, Ascent, Summit, Pinnacle; exclui spawn_egg, spawner, mob_summoned; exige NEEDS_SURFACE. Pesos explicitamente definidos em cada tier elegível: weight 100, quality 0.1. Chance stock condicional à seleção e condições: 0.008 (0.8% nominal), comparação inclusiva; não é taxa absoluta de spawn. Sem nova seleção quando condição falha. Gatilho em dois eventos conforme dossiê; finalize=false default. Não há custo de mana, cast ativo ou cooldown próprio.

## Efeitos e parâmetros

max_health ADD_VALUE 10–20; apothic_attributes:arrow_damage ADD_MULTIPLIED_TOTAL 0.25–0.35; knockback_resistance ADD_VALUE 0.5. Valores são modificadores solicitados, não totais nem clamps comprovados. Gear sets: #haven_ranged a #pinnacle_ranged; Haven não tem peso próprio. Chance de afixo: 0.25. Chance de encantamento / níveis primário e secundário: 25% / 20 e 12. Uma abelha montaria; NBT AngerTime=99999999 e CannotEnterHiveTicks=999999, sem garantia de duração ou targeting efetivos. Não há dano/projétil próprio declarado no perfil; os ataques herdados e equipamento ainda precisam de fechamento causal.

## Estado e interoperabilidade

ApothMobEvents.trySpawnElite/delayedEliteMobs e Elite.transformMiniboss/initElite são pontos observáveis para pesos, chances, atributos, equipamento e entidades auxiliares. UUID do jogador é contexto de geração, não prova de owner. Marca apoth.miniboss muda de string para boolean após init; PLAYER_KEY não removida por initElite. Persistência host e atribuição de dano ainda não verificadas. NO_MUTATION, fail-closed.

## Validação e pendências

JSON e EliteProvider.generate confrontados com consumidores compartilhados. Lacunas materiais: Consumidor arrow_damage do AA, gear sets, clamps host, agressividade/colmeia da abelha. Sem certificação nova, hook NOT_VERIFIED, QA NOT_TESTED.

## Consumidores complementados

AA arrow_damage default 1, clamp declarado [0,10]; sem outros modificadores, multiplicador 1.25–1.35 em baseDamage da AbstractArrow no ingresso servidor, uma vez, condicionado a owner LivingEntity. Não multiplica diretamente dano final. Chance de afixo 0.25 só permite tentativa, slot válido e raridade são sorteados; secundário em slots não vazios exclui o afixado. BeeEntity lê e decrementa CannotEnterHiveTicks no servidor; impede canEnterHive enquanto positivo. Angerable lê AngerTime, mas AngryAt ausente não fornece alvo; gamerule universal anger, target e tick podem alterar estado e duração. Não prometer agressão contínua. [Complemento e fontes](../ELITES-8.8.0.md#complemento-causal--placebo-992-aa-2101-e-fronteira-host-1211). Pendentes gear sets concretos e consumidores de combate da montaria/arqueiro relevantes; sem paridade física.
