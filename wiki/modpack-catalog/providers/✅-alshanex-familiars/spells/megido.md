# Megido

**✅ Contrato técnico estático** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O nome em inglês é **Electric Rain**. O guia do mod descreve uma chuva de raios sobre entidades próximas. `PetSpellRegistry.MEGIDO` registra `MegidoSpell` como `alshanex_familiars:megido`. O cast usa um alvo fixado na preparação, tenta inserir oito orbs do Iron’s e cria uma entidade de cadeia do Alshanex. [Proveniência e auditoria](../EXACT-5.1-MEGIDO.md)

## Parâmetros e custos

| Campo | Contrato estático |
|---|---|
| Escola e progressão | Lightning, UNCOMMON, nível máximo declarado 10 |
| Preparação | `LONG`, 10 ticks de base. O Iron’s calcula a duração efetiva com `CAST_TIME_REDUCTION` e o soft cap. |
| Mana | `trunc((25 + 7 × (L−1)) × MANA_MULTIPLIER)`. Origem, evento de cast e estado de recast governam o débito. |
| Cooldown | 20 s declarados, 400 ticks antes do processamento nativo |
| Dano da cadeia | `D = S`. `getDamage @0–6` devolve `getSpellPower`. No caminho com conjurador, `S` parte de `6 + (L−1)`, com multiplicadores configurado, geral e da escola. |
| Seleção inicial | 30 blocos, expansão de 0,35 na caixa candidata |
| Distribuição dos orbs | Raio 10 no plano XZ, altura entre o topo do alvo mais 1 e mais 4 |
| Salto | `range=15`, distância² estritamente menor que 225 após seleção |
| Limite da cadeia | `maxConnections=Integer.MAX_VALUE` no campo. O relógio nativo oferece até 11 saltos além da visita inicial. |

Com multiplicadores iguais a 1, os níveis 1 e 10 consultam 25 e 88 de mana e pedem 6 e 15 de dano por visita elegível da cadeia. O host governa o dano aceito. [Métodos e constantes](../EXACT-5.1-MEGIDO.md#seleção-inicial-e-geração)

## Preparação e alvo persistido para o cast

`checkPreCastConditions @5–9` chama `Utils.preCastTargetHelper`. A seleção sai dos olhos pela direção normalizada da mira, recorta o segmento com `COLLIDER` e `Fluid.NONE` e usa o filtro do Iron’s para candidatos selecionáveis, vivos e fora do modo espectador. O helper trata uma instância de `LivingEntity`, o primeiro passageiro do tipo `LivingEntity` de `PreventDismount` e um pai elegível de `PartEntity`. A aliança é avaliada nos consumidores de dano e de salto.

`MagicData.setAdditionalCastData @214` guarda o UUID em `TargetEntityCastData`. `onCast @2–35` resolve esse UUID no `ServerLevel` e reutiliza a entidade recuperada. A resolução fica separada da seleção inicial de alcance e visão. O alvo fica no estado transitório de `MagicData`, que o encerramento padrão limpa. Com a entidade indisponível na resolução, o código segue ao callback base do cast. [Overloads do pré-cast e estado](../EXACT-5.1-MEGIDO.json)

## Geração e cadeia

`onCast @38–223` escolhe o ângulo e a distância radial de cada orb. O centro XZ corresponde à posição do alvo com meia largura somada nos dois eixos. O laço chama `setPos` e `setDamage(0)` para cada uma das oito tentativas. Em `@226–273`, o cast também tenta inserir `MegidoEntity` com o conjurador como owner, a entidade selecionada como vítima inicial e `D` armazenado. O retorno de inserção é descartado nas duas rotas.

| Entidade | Tipo registrado | Tamanho e fonte |
|---|---|---|
| `MegidoEntity` | `irons_spellbooks:chain_lightning` | Caixa registrada 1 × 1. A fábrica nativa do tipo cria `ChainLightning`. O cast instancia `MegidoEntity` e a visita usa a fonte de `CHAIN_LIGHTNING_SPELL`. |
| `BallLightning` | `irons_spellbooks:ball_lightning` | Caixa 1,1 × 1,1. Getter de velocidade nominal 0,6. O cast de Megido usa posicionamento direto. O impacto do orb usa a fonte de `BALL_LIGHTNING_SPELL`. |

`MegidoEntity.tick` primeiro delega ao projétil base. A cadeia no servidor usa `p=tickCount−1`. Em `p=0` visita a vítima inicial. Os saltos têm uma oportunidade a cada 6 ticks até `p=66` e exigem `hits < maxConnections`. O limite derivado é **12 visitas**, sujeito às condições de execução. Uma visita pode ser a um orb ou a um alvo já visitado.

A escolha sai do último nó em `lastVictims`. De um orb, procura a instância elegível de `LivingEntity` mais próxima e sorteia outro orb se necessário. De um alvo, prioriza um orb aleatório e usa a instância elegível mais próxima como alternativa. A busca parte da caixa do nó inflada por 15, retira o próprio nó e usa os filtros nativos de owner e aliança no ramo `LivingEntity`. O ramo de orb seleciona pelo tipo. Depois da escolha, a comparação de distância valida o candidato daquele slot. `doHurt` conta todos os nós visitados e solicita dano com `D` para nós fora do tipo `BallLightning`. A fonte direta é a entidade Megido e o causador é o owner. [Filtros, bootstrap e sequência da cadeia](../EXACT-5.1-MEGIDO.md#cadeia-e-entidades)

## Impactos próprios dos orbs

`BallLightning.handleHitDetection` processa primeiro o clip de bloco. Em `MISS`, consulta entidades na própria caixa expandida em 0,25. `canHitVictim` permite nova tentativa após pelo menos dez ticks do alvo, usando seu UUID no mapa daquele orb. `onHitEntity` pede supressão de knockback de `LivingEntity`, chama o dano do Iron’s e atualiza o mapa após a tentativa. Na rota de `LivingEntity`, o dano inicial 0 chega ao caminho de `SpellDamageEvent`.

O orb pede descarte ao ultrapassar 100 ticks ou chegar à sexta execução de `onHitBlock`. O callback do host também pode receber um impacto sintético de escudo. A cadeia interpreta visitas e dano separadamente dos timers e impactos de orb. [Offsets de colisão e ciclo de vida](../EXACT-5.1-MEGIDO.md#cadeia-e-entidades)

## Obtenção, Mage e integração

`allowCrafting` e `allowLooting` retornam falso. O publisher inclui Megido em `station_only_roll`. A rota de reroll considera a magia habilitada e depende de raridade, sorteio e filtros. [Rota de obtenção compartilhada](../EXACT-5.1-ICE-CHAMBER.md#rota-de-obtenção-e-reprodução)

`MagePetEntity.createAttackGoal @73–118` configura Lightning Bolt e depois Megido no mesmo slot de uso único de `WizardAttackGoal`. A última configuração usa Megido, sorteia delay de 400 a 500 ticks e converte os limites de qualidade em inteiros. Os intervalos padrão resultam em nível pedido 0 por essa rota. O compêndio mostra as duas magias. A aceitação do pedido e a frequência real do pet exigem teste.

Black Arcana, Enshrouded e RPG Skill Tree podem usar as três medidas de distância e os limites temporais para planejar perks. A atribuição para Mastery precisa distinguir o cast, as visitas da cadeia e os impactos aceitos de cada orb pelo owner nativo. Hooks mutadores, valores efetivamente liquidados, proteção de terreno e a cópia física instalada seguem pendentes. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. [Selo 5.1](../EXACT-5.1-MEGIDO.json)

## Evidência histórica

As sondas da 4.0.3 registraram a ABI, as constantes e as chamadas usadas para orientar o recorte atual. [ABI](../EXACT-4.0.3-RITUAL-SCHEMA-SPELL-ABI-20261029.md) · [Constantes](../EXACT-4.0.3-MEGIDO-RANGE-RADIUS-LITERALS-20261029.md) · [Callsites](../EXACT-4.0.3-MEGIDO-GETTER-CALLSITES-20261029.md) · [Primeiro consumo](../EXACT-4.0.3-MEGIDO-ONCAST-FIRST-USE-20261029.md) · [Dano e conexões](../EXACT-4.0.3-MEGIDO-DAMAGE-CONNECTIONS-20261029.md) · [Alvo no cast](../EXACT-4.0.3-MEGIDO-ONCAST-TARGET-ENTITY-ABI-20261029.md) · [Ciclo de vida das duas entidades](../EXACT-4.0.3-MEGIDO-DUAL-ENTITY-LIFECYCLE-20261029.md)
