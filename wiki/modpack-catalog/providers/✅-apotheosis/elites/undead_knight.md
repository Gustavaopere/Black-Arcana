# Undead Knight — Elite

**⚠️ Contrato técnico parcial — Apotheosis 8.8.0.**

## Identidade e proveniência

Arqueiro elite montado em cavalo-esqueleto. Registry apothic_elites; codec apotheosis:elite; ID `apotheosis:overworld/undead_knight`. [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/overworld/undead_knight.json), SHA-1 blob `679c0c7df4d6e51b2885449129942f604512f071`. JAR declarado Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte pinada; sem releitura física. [Dossiê compartilhado](../ELITES-8.8.0.md).

## Ativação e targeting

Tipos Minecraft: skeleton, stray, bogged. Overworld; Frontier, Ascent, Summit, Pinnacle; exclui spawn_egg, spawner, mob_summoned; exige NEEDS_SURFACE. Pesos explicitamente definidos em cada tier elegível: weight 100, quality 0.1. Chance stock condicional à seleção e condições: 0.01 (1.0% nominal), comparação inclusiva; não é taxa absoluta de spawn. Sem nova seleção quando condição falha. Gatilho em dois eventos conforme dossiê; finalize=false default. Não há custo de mana, cast ativo ou cooldown próprio.

## Efeitos e parâmetros

max_health ADD_VALUE 10–30; apothic_attributes:arrow_damage ADD_MULTIPLIED_TOTAL 0.30–0.50; knockback_resistance ADD_VALUE 0.5. Valores são modificadores solicitados, não totais nem clamps comprovados. Gear sets: #haven_ranged a #pinnacle_ranged; Haven não tem peso próprio. Chance de afixo: 0.35. Chance de encantamento / níveis primário e secundário: 25% / 20 e 12. Cavalo-esqueleto montaria; Tame=1, NeoForgeData apoth.burns_in_sun=1; bases NBT generic.movement_speed=0.3 e generic.knockback_resistance=0.5. Não há dano/projétil próprio declarado no perfil; os ataques herdados e equipamento ainda precisam de fechamento causal.

## Estado e interoperabilidade

ApothMobEvents.trySpawnElite/delayedEliteMobs e Elite.transformMiniboss/initElite são pontos observáveis para pesos, chances, atributos, equipamento e entidades auxiliares. UUID do jogador é contexto de geração, não prova de owner. Marca apoth.miniboss muda de string para boolean após init; PLAYER_KEY não removida por initElite. Persistência host e atribuição de dano ainda não verificadas. NO_MUTATION, fail-closed.

## Validação e pendências

JSON e EliteProvider.generate confrontados com consumidores compartilhados. Lacunas materiais: Consumidor arrow_damage, gear sets, leitura NBT de atributos, consumidor apoth.burns_in_sun e clamps host. Sem certificação nova, hook NOT_VERIFIED, QA NOT_TESTED.

## Consumidores complementados

AA arrow_damage sem outros modificadores implica fator 1.30–1.50 de baseDamage no ingresso da AbstractArrow servidor com owner LivingEntity; persistência done impede reaplicação. AdventureEvents.update(EntityTickEvent.Post) consome presença de apoth.burns_in_sun: servidor, dia, f>0.5, nextFloat()*30<(f-0.4)*2, sem água/chuva/bolha/neve fofa e céu visível no bloco dos olhos, solicita 160 ticks de fogo. Não comprova dano aceito. AttributeContainer.readNbt resolve ID de atributo, busca registry/instância, aplica base em EntityAttributeInstance.readNbt; falta confirmar parser de IDs sem namespace e desserialização NeoForgeData da montaria. [Complemento e fontes](../ELITES-8.8.0.md#complemento-causal--placebo-992-aa-2101-e-fronteira-host-1211). Gear sets concretos e equivalência host continuam pendentes.
