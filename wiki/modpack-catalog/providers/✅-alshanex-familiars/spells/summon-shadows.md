# Summon Shadows

**✅ Contrato técnico estático** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O nome em inglês é **Call the Shadows**. O guia interno descreve cavaleiros sombrios invulneráveis que perseguem inimigos. A seção de dano detalha as condições dessa resistência no código. `PetSpellRegistry.SUMMON_SHADOW` registra `ShadowSummonSpell` como `alshanex_familiars:summon_shadows`. O cast monta uma formação ao redor do conjurador e as sombras adquirem seus alvos pela IA. [Auditoria e proveniência](../EXACT-5.1-SUMMON-SHADOWS.md)

## Parâmetros e custos

| Campo | Contrato estático |
|---|---|
| Escola e nível | Blood, UNCOMMON, máximo declarado 6 |
| Preparação | `LONG`, 30 ticks de base. O Iron’s calcula a duração efetiva com `CAST_TIME_REDUCTION` e o soft cap. |
| Mana | `trunc((50 + 10 × (L−1)) × MANA_MULTIPLIER)` para o cast inicial. O custo consultado vai de 50 a 100 com multiplicador 1. O evento e a origem do cast governam o débito efetivo. |
| Cooldown | 150 s declarados, 3.000 ticks antes do processamento do host e da conclusão do recast |
| Número de sombras | O cast inicial percorre `L` iterações de inserção. |
| Formação | Raio `R=1,5+0,185L`, de 1,685 a 2,610 blocos em L1–L6. O alcance de perseguição vem dos atributos e goals da sombra. |
| Duração e recasts | Duração nominal 400 ticks por sombra. O total nativo é 2, incluindo o cast inicial. Resta um relançamento na janela de 400 ticks. |
| Parâmetro de poder | Base declarada 10 e incremento 3 por nível. A criação das sombras usa nível, posição e duração. |

`ShadowSummonSpell.onCast @25–174` amostra o ângulo `(6,281/L) × i + yaw × π/180` usando os floats nativos. Soma o deslocamento horizontal à posição dos olhos e passa o ponto a `Utils.moveToRelativeGroundLevel` com margem vertical de 10 blocos. O alvo de combate é adquirido depois do spawn. [Posicionamento e registro](../EXACT-5.1-SUMMON-SHADOWS.md)

`SummonManager.initSummon @67` roda antes de `Level.addFreshEntity @167`. O helper registra o dono, a expiração e o UUID da sombra no cast data. O retorno de inserção e o de `addRecast` são descartados. Os números indicam tentativas e estado solicitado ao host. A aceitação de spawn e a consistência desses registros exigem QA em servidor.

## Sombra, dano e targeting

`alshanex_familiars:summoned_shadow` tem caixa registrada de **0,6 × 1,0 bloco** e tracking 64. `ShadowEntity.createAttributes` declara 20 de vida, ataque 6, velocidade de movimento 0,30, velocidade de ataque 3,8, armadura 2 e follow range 64. O swing dura 11 ticks. O intervalo real entre golpes depende dos goals e do estado do combate.

A IA usa combate corpo a corpo e segue o dono. Os argumentos do goal de acompanhamento incluem distância inicial 15, distância de parada 5 e distância de teleporte 25. A lista de prioridades retalia contra quem atacou o dono, reage ao alvo atacado pelo dono, copia o alvo de um dono mob e retalia contra quem atacou a própria sombra. O último predicado exclui o dono da retaliação. As regras de aliança e o dono resolvido entram nos gates do host. [Goals e atribuição](../EXACT-5.1-SUMMON-SHADOWS.md)

`doHurtTarget` usa dano Blood pelo caminho `Utils.doMeleeAttack`. A sombra é a entidade direta da fonte e o dono é o causador resolvido. O dano pedido começa no atributo de ataque, com modificadores nativos e mitigação aplicáveis. O cast usa os atributos de base da sombra ao criá-la.

Em `ShadowEntity.hurt`, entradas abaixo da vida máxima chegam a `PathfinderMob.hurt` com valor zero. Entradas iguais ou maiores passam pelo segundo ramo, que deixa o dano chegar à superclasse se a fonte estiver na tag `BYPASSES_INVULNERABILITY` ou `shouldIgnoreDamage` retornar falso. [Dano e resistência](../EXACT-5.1-SUMMON-SHADOWS.md)

## Recasts, expiração e limpeza

Quando já existe recast ativo, o callback de jogador pula o laço de spawn. O host também pula a operação de débito nesse caminho. A instância inicia com `remainingRecasts = 2 − 1 = 1`. O relançamento esgota esse saldo, solicita a remoção das sombras que o host resolver no nível servidor atual do dono e encaminha o cooldown ao host. O prazo individual de cada sombra continua a partir do cast inicial.

O `SummonManager` guarda a expiração por UUID. A rotina a consulta a cada 20 ticks do servidor e processa entradas com prazo estritamente anterior ao tick atual. Quando o host resolve uma sombra vencida, chama `onUnSummon`, que solicita partículas e descarte. Antimagia usa esse callback. O handler de remoção atualiza dono e expiração conforme o motivo de remoção. O host pode salvar a sombra do nível atual com a duração restante e tentar restaurá-la quando o dono volta. TIMEOUT, COUNTERSPELL e o talismã têm ramos próprios no fim do recast. [Relógios e remoção](../EXACT-5.1-SUMMON-SHADOWS.md)

## Obtenção, Summoner e integração

`allowCrafting` e `allowLooting` retornam falso. A tag `station_only_roll` inclui Summon Shadows entre as magias elegíveis ao sorteio da estação quando as condições nativas se aplicam. [Rota de reroll compartilhada](../EXACT-5.1-ICE-CHAMBER.md#rota-de-obtenção-e-reprodução)

`SummonerPetEntity.createAttackGoal` configura o slot de uso único com delay sorteado de 200 a 400 ticks e nível sorteado de 1 a 4. O compêndio do familiar mostra o mesmo registro. A conclusão da IA chama o callback da magia no host. O NPC usa `CastSource.MOB` e chama `onCast` diretamente. A sincronização e a contagem do recast de jogador exigem `ServerPlayer`. A liquidação completa do estado local da IA segue em QA.

Para perks, formação, número de tentativas, duração, vida, dano e critérios de alvo têm pontos distintos no código. Black Arcana, Enshrouded e RPG Skill Tree podem usar esses parâmetros na modelagem. Atribuição de Mastery distingue o cast, os golpes aceitos e a remoção de cada invocação. Versão física, efeitos no modpack e hooks mutadores seguem pendentes. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. [Selo 5.1](../EXACT-5.1-SUMMON-SHADOWS.json)

## Evidência histórica

O JAR instalado histórico `alshanex_familiars-1.21.1_v4.0.3.jar` confirmou identidade e descritores de `getRecastCount(int, LivingEntity)`, `onRecastFinished(ServerPlayer, RecastInstance, RecastResult, ICastDataSerializable)`, `getEmptyCastData()` e `onCast(Level, int, LivingEntity, CastSource, MagicData)`. A prova de comportamento desta ficha usa os publishers 5.1, 3.16.4 e 2.1. [ABI da 4.0.3](../EXACT-4.0.3-RITUAL-SCHEMA-SPELL-ABI-20261029.md) · [CI histórica](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40933045252)
