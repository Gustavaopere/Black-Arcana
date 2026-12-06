# Withering Archer — Elite

**✅ Contrato técnico estático — fonte da versão exata, sem nova paridade binária comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

[JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_elites/the_nether/withering_archer.json), blob `748c4428087a9f363675f07564196500f1cf9535`, igual ao histórico. JAR físico previamente observado: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Pinnacle ranged altera pool; não garantir disparo de besta. Nuvem, Wither 3600 ticks no potion holder (900 após escala da nuvem), reaplicação e autoria delimitadas historicamente permanecem. [Dossiê atual](../ELITES-8.9.0.md) substitui a tabela histórica de equipamentos Pinnacle e delimita as dependências opcionais; demais parâmetros e cadeia histórica abaixo preservados. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e proveniência

Arqueiro elite com passageiro de nuvem de efeito. Registry apothic_elites; codec apotheosis:elite; ID `apotheosis:the_nether/withering_archer`. [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/the_nether/withering_archer.json), SHA-1 blob `748c4428087a9f363675f07564196500f1cf9535`. JAR declarado Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte pinada; sem releitura física. [Dossiê compartilhado](../ELITES-8.8.0.md).

## Ativação e targeting

Tipos Minecraft: wither_skeleton, skeleton. Nether; Frontier, Ascent, Summit, Pinnacle; exclui spawn_egg, spawner, mob_summoned. Pesos explicitamente definidos em cada tier elegível: weight 100, quality 0.1. Chance stock condicional à seleção e condições: 0.02 (2.0% nominal), comparação inclusiva; não é taxa absoluta de spawn. Sem nova seleção quando condição falha. Gatilho em dois eventos conforme dossiê; finalize=false default. Não há custo de mana, cast ativo ou cooldown próprio.

## Efeitos e parâmetros

max_health ADD_VALUE 20; movement_speed ADD_MULTIPLIED_BASE 0.1; apothic_attributes:arrow_damage ADD_MULTIPLIED_TOTAL 0.25; knockback_resistance ADD_VALUE 0.5. Valores são modificadores solicitados, não totais; clamps da referência host no dossiê, configuração instalada não comprovada. Gear sets: #haven_ranged a #pinnacle_ranged; Haven não tem peso próprio. Chance de afixo: 0.45. Chance de encantamento / níveis primário e secundário: 25% / 20 e 12. Passageiro minecraft:area_effect_cloud com potion apothic_attributes:wither, Duration=200000 ticks, Radius=2.5, ReapplicationDelay=20 ticks, WaitTime=0, particle entity_effect cor 0. Sem owner declarado; parâmetros NBT não provam aplicação. Não há novo cast ou projétil independente definido no perfil; ataques herdados e equipamento estão delimitados no dossiê.

## Estado e interoperabilidade

ApothMobEvents.trySpawnElite/delayedEliteMobs e Elite.transformMiniboss/initElite são pontos observáveis para pesos, chances, atributos, equipamento e entidades auxiliares. UUID do jogador é contexto de geração, não prova de owner. Marca apoth.miniboss muda de string para boolean após init; PLAYER_KEY não removida por initElite. Persistência via NeoForgeData no host de referência; dano não atribuído ao jogador a partir dessas marcas. NO_MUTATION, fail-closed.

## Validação e pendências

JSON e EliteProvider.generate confrontados com consumidores compartilhados, parâmetros e filtros. Evidência PINNED_SOURCE_WITH_RELEASE_SHA_ONLY. Sem releitura física, paridade binária/config efetiva ou homologação de mutação; hook NOT_VERIFIED, QA NOT_TESTED.

## Consumidores complementados

AA arrow_damage sem outros modificadores implica 1.25 de baseDamage na AbstractArrow no ingresso servidor com owner LivingEntity. Poção apothic_attributes:wither: 3600 ticks de Wither I (amplifier 0); nuvem host divide duração por 4, solicita 900 ticks por aplicação. Consulta a cada 5 ticks, AABB de diâmetro 5 e altura 0.5; distância horizontal <=2.5; exclui espectador, exige splash elegível e efeito permitido. Delay por entidade 20 ticks, anotado antes da solicitação. WitherStatusEffect solicita 1 ponto de dano tipo wither quando duração %40==0 no amplifier 0; refresh e imunidades impedem prever DPS a partir do intervalo isolado. NBT sem Owner, raio fixo sem crescimento/delta, descarte nominal em age>=200000; persistência dos parâmetros, não mapa de afetados. tickRiding executa tick antes de reposicionar; remoção do veículo desmonta, não descarta automaticamente a nuvem. [Complemento e fontes](../ELITES-8.8.0.md#complemento-causal--placebo-992-aa-2101-e-fronteira-host-1211). Imunidades efetivas e paridade do host instalado não presumidas.

## Fechamento causal e limite do certificado

Equipamento e ataque dos arqueiros conforme dossiê. A variante Wither Skeleton adiciona fogo ao projétil e solicita Wither 200 ticks no melee bem-sucedido conforme referência host. A nuvem usa os filtros genéricos canHaveStatusEffect/isAffectedBySplashPotions e AABB/radius, sem whitelist do perfil; não prometer autoimunidade da variante (comparação ambígua no espelho decompilado). Atribuição permanece à entidade que produz o efeito, sem owner explicitado pela ficha da nuvem; nenhum vínculo causal de dano ao jogador demonstrado. A prova delimita solicitação e consumidor, não dano aceito ou runtime de terceiros.

[Equipamentos e evidências complementares](../ELITES-8.8.0.md#fechamento-estático-equipamentos-e-consumidores-nativos-delimitados). Nível 2 do perfil stock concluído; NO_MUTATION/fail-closed; não certifica IA genérica de terceiros, JAR físico ou QA futura.
