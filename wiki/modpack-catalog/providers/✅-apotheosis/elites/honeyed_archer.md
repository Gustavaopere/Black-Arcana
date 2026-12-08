# Honeyed Archer — Elite

**✅ Contrato técnico estático — fonte da versão exata, sem nova paridade binária comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

[JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_elites/overworld/honeyed_archer.json), blob `4002ecd4e8a1b6aa0ce73c5bb3770da9b62d0913`, igual ao histórico. JAR físico previamente observado: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Pinnacle ranged altera pool, podendo equipar crossbow com Crescendo. Esqueleto usa BowItem no ramo ranged de referência; não garantir disparo de besta. Montaria, anger e consumidor do arco preservados. [Dossiê atual](../ELITES-8.9.0.md) substitui a tabela histórica de equipamentos Pinnacle e delimita as dependências opcionais; demais parâmetros e cadeia histórica abaixo preservados. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e proveniência

Arqueiro elite montado em abelha. Registry apothic_elites; codec apotheosis:elite; ID `apotheosis:overworld/honeyed_archer`. [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/overworld/honeyed_archer.json), SHA-1 blob `4002ecd4e8a1b6aa0ce73c5bb3770da9b62d0913`. JAR declarado Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte pinada; sem releitura física. [Dossiê compartilhado](../ELITES-8.8.0.md).

## Ativação e targeting

Tipos Minecraft: skeleton, stray, bogged. Overworld; Frontier, Ascent, Summit, Pinnacle; exclui spawn_egg, spawner, mob_summoned; exige NEEDS_SURFACE. Pesos explicitamente definidos em cada tier elegível: weight 100, quality 0.1. Chance stock condicional à seleção e condições: 0.008 (0.8% nominal), comparação inclusiva; não é taxa absoluta de spawn. Sem nova seleção quando condição falha. Gatilho em dois eventos conforme dossiê; finalize=false default. Não há custo de mana, cast ativo ou cooldown próprio.

## Efeitos e parâmetros

max_health ADD_VALUE 10–20; apothic_attributes:arrow_damage ADD_MULTIPLIED_TOTAL 0.25–0.35; knockback_resistance ADD_VALUE 0.5. Valores são modificadores solicitados, não totais; clamps da referência host no dossiê, configuração instalada não comprovada. Gear sets: #haven_ranged a #pinnacle_ranged; Haven não tem peso próprio. Chance de afixo: 0.25. Chance de encantamento / níveis primário e secundário: 25% / 20 e 12. Uma abelha montaria; NBT AngerTime=99999999 e CannotEnterHiveTicks=999999, sem garantia de duração ou targeting efetivos. Não há novo cast ou projétil independente definido no perfil; ataques herdados e equipamento estão delimitados no dossiê.

## Estado e interoperabilidade

ApothMobEvents.trySpawnElite/delayedEliteMobs e Elite.transformMiniboss/initElite são pontos observáveis para pesos, chances, atributos, equipamento e entidades auxiliares. UUID do jogador é contexto de geração, não prova de owner. Marca apoth.miniboss muda de string para boolean após init; PLAYER_KEY não removida por initElite. Persistência via NeoForgeData no host de referência; dano não atribuído ao jogador a partir dessas marcas. NO_MUTATION, fail-closed.

## Validação e pendências

JSON e EliteProvider.generate confrontados com consumidores compartilhados, parâmetros e filtros. Evidência PINNED_SOURCE_WITH_RELEASE_SHA_ONLY. Sem releitura física, paridade binária/config efetiva ou homologação de mutação; hook NOT_VERIFIED, QA NOT_TESTED.

## Consumidores complementados

AA arrow_damage default 1, clamp declarado [0,10]; sem outros modificadores, multiplicador 1.25–1.35 em baseDamage da AbstractArrow no ingresso servidor, uma vez, condicionado a owner LivingEntity. Não multiplica diretamente dano final. Chance de afixo 0.25 só permite tentativa, slot válido e raridade são sorteados; secundário em slots não vazios exclui o afixado. BeeEntity lê e decrementa CannotEnterHiveTicks no servidor; impede canEnterHive enquanto positivo. Angerable lê AngerTime, mas AngryAt ausente não fornece alvo; gamerule universal anger, target e tick podem alterar estado e duração. Não prometer agressão contínua. [Complemento e fontes](../ELITES-8.8.0.md#complemento-causal--placebo-992-aa-2101-e-fronteira-host-1211). Sem paridade física.

## Fechamento causal e limite do certificado

Equipamento conforme tabela de gear sets: bow:crossbow 16:4, 12:8, 10:10, 10:10 conforme tier. NeoForge usa BowItem para selecionar IA de arco; besta não ativa por si esse caminho. Skeleton/Stray/Bogged conservam ataques herdados (incluindo Slowness/Poison nas flechas correspondentes); parâmetros de navegação/disparo no dossiê. Abelha sting: inteiro de attack_damage (base 2), sucesso contra LivingEntity incrementa ferrões e solicita Poison I 200 ticks Normal/360 Hard; HasStung e stopAnger, ramo de morte pós-ferroada probabilístico. Não assume targeting compartilhado nem owner do jogador.

[Equipamentos e evidências complementares](../ELITES-8.8.0.md#fechamento-estático-equipamentos-e-consumidores-nativos-delimitados). Nível 2 do perfil stock concluído; NO_MUTATION/fail-closed; não certifica IA genérica de terceiros, JAR físico ou QA futura.
