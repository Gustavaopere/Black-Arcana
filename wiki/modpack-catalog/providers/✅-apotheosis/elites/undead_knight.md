# Undead Knight — Elite

**✅ Contrato técnico estático — fonte da versão exata, sem nova paridade binária comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

[JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_elites/overworld/undead_knight.json), blob `679c0c7df4d6e51b2885449129942f604512f071`, igual ao histórico. JAR físico previamente observado: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Pinnacle ranged altera pool; não garantir ataque de besta. A combustão solar do cavalo e o NBT de montaria conservam os consumidores anteriores. [Dossiê atual](../ELITES-8.9.0.md) substitui a tabela histórica de equipamentos Pinnacle e delimita as dependências opcionais; demais parâmetros e cadeia histórica abaixo preservados. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e proveniência

Arqueiro elite montado em cavalo-esqueleto. Registry apothic_elites; codec apotheosis:elite; ID `apotheosis:overworld/undead_knight`. [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_elites/overworld/undead_knight.json), SHA-1 blob `679c0c7df4d6e51b2885449129942f604512f071`. JAR declarado Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte pinada; sem releitura física. [Dossiê compartilhado](../ELITES-8.8.0.md).

## Ativação e targeting

Tipos Minecraft: skeleton, stray, bogged. Overworld; Frontier, Ascent, Summit, Pinnacle; exclui spawn_egg, spawner, mob_summoned; exige NEEDS_SURFACE. Pesos explicitamente definidos em cada tier elegível: weight 100, quality 0.1. Chance stock condicional à seleção e condições: 0.01 (1.0% nominal), comparação inclusiva; não é taxa absoluta de spawn. Sem nova seleção quando condição falha. Gatilho em dois eventos conforme dossiê; finalize=false default. Não há custo de mana, cast ativo ou cooldown próprio.

## Efeitos e parâmetros

max_health ADD_VALUE 10–30; apothic_attributes:arrow_damage ADD_MULTIPLIED_TOTAL 0.30–0.50; knockback_resistance ADD_VALUE 0.5. Valores são modificadores solicitados, não totais; clamps da referência host no dossiê, configuração instalada não comprovada. Gear sets: #haven_ranged a #pinnacle_ranged; Haven não tem peso próprio. Chance de afixo: 0.35. Chance de encantamento / níveis primário e secundário: 25% / 20 e 12. Cavalo-esqueleto montaria; Tame=1, NeoForgeData apoth.burns_in_sun=1; bases NBT generic.movement_speed=0.3 e generic.knockback_resistance=0.5. Não há novo cast ou projétil independente definido no perfil; ataques herdados e equipamento estão delimitados no dossiê.

## Estado e interoperabilidade

ApothMobEvents.trySpawnElite/delayedEliteMobs e Elite.transformMiniboss/initElite são pontos observáveis para pesos, chances, atributos, equipamento e entidades auxiliares. UUID do jogador é contexto de geração, não prova de owner. Marca apoth.miniboss muda de string para boolean após init; PLAYER_KEY não removida por initElite. Persistência via NeoForgeData no host de referência; dano não atribuído ao jogador a partir dessas marcas. NO_MUTATION, fail-closed.

## Validação e pendências

JSON e EliteProvider.generate confrontados com consumidores compartilhados, parâmetros e filtros. Evidência PINNED_SOURCE_WITH_RELEASE_SHA_ONLY. Sem releitura física, paridade binária/config efetiva ou homologação de mutação; hook NOT_VERIFIED, QA NOT_TESTED.

## Consumidores complementados

AA arrow_damage sem outros modificadores implica fator 1.30–1.50 de baseDamage no ingresso da AbstractArrow servidor com owner LivingEntity; persistência done impede reaplicação. AdventureEvents.update(EntityTickEvent.Post) consome presença de apoth.burns_in_sun: servidor, dia, f>0.5, nextFloat()*30<(f-0.4)*2, sem água/chuva/bolha/neve fofa e céu visível no bloco dos olhos, solicita 160 ticks de fogo. Não comprova dano aceito. AttributeContainer.readNbt resolve ID de atributo, busca registry/instância, aplica base em EntityAttributeInstance.readNbt; parser e NeoForgeData confirmados na seção de fechamento. [Complemento e fontes](../ELITES-8.8.0.md#complemento-causal--placebo-992-aa-2101-e-fronteira-host-1211). Equivalência binária do host instalado não demonstrada.

## Fechamento causal e limite do certificado

Equipamento e ataque dos arqueiros conforme dossiê: não confundir CrossbowItem com BowItem. IDs sem namespace resolvidos como minecraft, bases 0.3/0.5 se instância disponível. NeoForge Entity.load lê NeoForgeData e getPersistentData expõe a chave de combustão solar; Tame é separado de Owner, sem UUID declarado. O consumidor de fogo já foi delimitado; dano final e estado da montaria no modpack não inferidos.

[Equipamentos e evidências complementares](../ELITES-8.8.0.md#fechamento-estático-equipamentos-e-consumidores-nativos-delimitados). Nível 2 do perfil stock concluído; NO_MUTATION/fail-closed; não certifica IA genérica de terceiros, JAR físico ou QA futura.
