# Wind Leap · impulso e impacto

**Habilidade inata condicional de Epic Fight** · `apprenticecodex:wind_leap`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** O impulso do [Smashcast Scepter](../tools/smashcast-scepter.md) prepara uma queda que pode disparar um ataque. O alcance de busca, o deslocamento do jogador e o volume de contato são grandezas distintas.

## Ativação e consumidores

`EpicFightCompat.register` habilita a compatibilidade quando Epic Fight está presente (modlist #260, 21.17.3.1). `EpicFightWindLeapSkill.createWindLeapBuilder` usa `HELD` e `WEAPON_CHARGE`. `isExecutableState` requer o estado admitido pela superclasse, pés no chão e cetro na mão principal. Ao soltar, `onStopHolding` limita a carga, despacha `launchWindLeap` e cancela a retenção. A rotina confere o cetro novamente.

Alvo preferido do patch de combate, depois teste na direção da mira até 8 blocos com parâmetro 1,25. Filtra seres vivos, vivos de fato, diferentes do jogador, fora de sua aliança e do modo espectador. Na ausência de alvo usa a direção horizontal do olhar e depois a rotação horizontal. Abaixo de `1e−6` de comprimento ao quadrado, a normalização pode retornar zero.

## Parâmetros e custos

O JSON declara consumo 24 de carga. A barra é de Epic Fight. Não há cálculo próprio de custo em mana para o salto. Faixa de carga 0–30 ticks e retenção máxima admitida 60. Para `r = clamp(t/30,0,1)`, substitui o movimento por componente vertical `1 + 0,2r` e horizontal na direção unitária multiplicada por `2 × (0,075 + 0,012r)`, zero se não houver direção. Os extremos horizontais são 0,15 e 0,174 bloco/tick. Não usar esses valores como distância percorrida.

`tick` exige queda maior que 1,5 fora de água, solo, voo de elytra e queda lenta. Expande a caixa do jogador em 0,75 bloco. Busca com mais 0,5, mas exige interseção com a primeira expansão. Seleciona o elegível mais próximo pelo centro. `attackWithWindLeap` pede um ataque de mão principal usando `SWORD_AIR_SLASH`, `WEAPON_INNATE`, acréscimo de 50 em negação de armadura, impacto ×1,6 e sem atordoamento. O impacto não é multiplicador direto de dano.

## Autoria e ciclo de vida

Servidor grava contexto por UUID e sincroniza movimento e animação. Morte, aterrissagem, troca do cetro, mais de 120 ticks de mundo ou o ataque elegível encerram essa janela. `onDealDamagePre` cruza a queda corrente com o máximo guardado na janela de 20 ticks. `SmashcastScepterAttackEvent.registerEpicFightSmashcastImpact` fornece o bônus, somado se positivo. O caminho de combo descendente (`vy < −0,05`) tem gatilho distinto.

## Contrato de integração

Observar lançamento, contato e dano aceito com o mesmo UUID e janela. Alterar futuramente a potência do salto mexeria na queda. Uma perk de alcance precisaria distinguir a busca da colisão. Creditar Mastery uma vez por resolução. Nenhum callback examinado garante alteração segura. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[EpicFightWindLeapSkill](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightWindLeapSkill.java) · `436c3bdf32043ba1` · [EpicFightSmashcastScepterCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightSmashcastScepterCompat.java) · `d72ddcb6f48b0e58` · [SmashcastScepterAttackEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/smashcastscepter/SmashcastScepterAttackEvent.java) · `32aafdd94c6a9c60` · [EpicFightCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightCompat.java) · `a33c8e6934e839d9`

- `data/apprenticecodex/skill_parameters/wind_leap.json` · SHA-256 `e3c9cdd9c851e5ff452a890309a545290da5c4736010e4a599ad8a2ec2b63370`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.compat.epicfight.EpicFightWindLeapSkill`

**NÃO VERIFICADO em jogo.** Comparar carga 0, 30 e 60, mira vertical, aliado, queda lenta, troca de mão, duas vítimas e dano cancelado.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
