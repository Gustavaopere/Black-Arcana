# Ice Chamber

**✅ Contrato técnico estático** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

Ice Chamber dispara um raio congelante. O guia embutido descreve o congelamento da área de impacto e a possibilidade de congelar a própria criatura. `PetSpellRegistry.ICE_CHAMBER` registra `IceChamberSpell` como `alshanex_familiars:ice_chamber`. As rotas do jogador, do Frostling e da estação se referem à mesma identidade. A auditoria usa Alshanex 5.1, Iron’s 3.16.4 e FamiliarsLib 2.1 publicados. [Auditoria e proveniência](../EXACT-5.1-ICE-CHAMBER.md)

## Parâmetros e custos

| Campo | Contrato estático |
|---|---|
| Escola e progressão | Ice, EPIC, máximo declarado 5 |
| Preparação | `LONG`, 10 ticks de base. O cálculo efetivo usa o atributo `CAST_TIME_REDUCTION` e o soft cap do Iron’s. |
| Mana | `trunc((25 + 15 × (L−1)) × MANA_MULTIPLIER)`. Origem, evento de cast, recast e creative governam o débito. |
| Cooldown | 15 s declarados, 300 ticks antes do processamento de atributos e eventos do host |
| Dano pedido | `D = 1,5 × S`, com `S` calculado pelo Iron’s a partir de `6 + (L−1)`, do poder geral, do poder da escola e do multiplicador configurado |
| Bônus de congelamento | `F = trunc(15 × S)` em `getFreezeTime` |
| Alcance e caixa candidata | `getRange` retorna 30 blocos. A inflação da caixa candidata é 0,15 bloco. |
| Terreno | Raio fixo de 3 blocos no ponto de impacto, com faixa vertical de −3 a +3 no helper compartilhado |

Com multiplicadores iguais a 1, L1 pede 25 de mana, 9 de dano e F=90. L5 pede 85 de mana, 15 de dano e F=150. Dano, congelamento e cooldown efetivos dependem dos consumidores nativos. O range e o raio de terreno usam constantes próprias. [Métodos do cast](../EXACT-5.1-ICE-CHAMBER.md#cast-mira-e-apresentação)

## Mira, alvo e impacto

`IceChamberSpell.onCast @4–10` usa `Utils.raycastForEntity` com checagem de bloco ativa. O segmento sai dos olhos pela direção normalizada da mira. `RaycastBuilder` recorta o fim do segmento no resultado do clip `COLLIDER`, com `Fluid.NONE`. A caixa do conjurador expandida ao longo desse trecho delimita a busca inicial. O filtro padrão exige `isPickable` e `isAlive` e exclui espectadores. A seleção inclui aliados elegíveis e entidades fora de `LivingEntity`. A inflação de 0,15 atua sobre as caixas dos candidatos na interseção final. O builder usa a interseção de entidade mais próxima à origem ou retorna o resultado do clip. [Bootstrap e geometria](../EXACT-5.1-ICE-CHAMBER.md)

| Resultado | Comportamento observado |
|---|---|
| `ENTITY` | Pede dano Ice via `DamageSources.applyDamage @91` e descarta seu retorno. A origem de terreno é `Entity.blockPosition @287`, seguida do helper no raio 3. A chamada de terreno também ocorre quando o ramo de estátua é pulado. |
| `BLOCK` | `onCast @311–353` constrói o centro a partir do ponto de colisão, truncando X, Y e Z em direção a zero. Coordenadas negativas podem produzir outro centro que o esperado pelo arredondamento para baixo. |
| `MISS` | Chega ao raio visual, aos flocos no ponto do resultado e à finalização de cast. |

Cada cast solicita uma entidade visual `irons_spellbooks:ray_of_frost`, com caixa registrada de 1 × 1 bloco. Sua origem fica 0,75 bloco abaixo dos olhos, e seu comprimento usa a distância dos olhos ao ponto atingido. O visual pede descarte quando o contador ultrapassa 15 ticks e fica fora do save. O cast também solicita 50 flocos no ponto do resultado. A aplicação de dano fica no callback de cast. [Apresentação e impacto](../EXACT-5.1-ICE-CHAMBER.md#resultado-do-impacto)

## Congelamento, estátua e terreno

Em `onCast @78–91`, a fonte grava `freezeTicks = alvo.getTicksRequiredToFreeze() + F`. Se o consumidor `DamageSources.postHitEffects` recebe o evento pós-dano aplicável, com valor positivo e alvo que passa em `canFreeze`, solicita adicionar **`2 × (ticksRequired + F)`** ao contador atual. Esse valor é a escrita solicitada ao host. A duração percebida depende da execução e do estado do alvo. [Consumidor pós-dano](../EXACT-5.1-ICE-AGE.md#congelamento-e-fragmentos)

O ramo de estátua roda depois da tentativa de dano. Exige `LivingEntity`, passa por um teste de friendly-fire com a ordem alvo–conjurador, exclui jogadores e exige `freezeable_entities`. A vida observada precisa estar abaixo de 10% do máximo ou em valor menor ou igual a `D` recalculado. `onCast @179–284` cria a estátua com timer de 200 ticks, grava o dano de estilhaçamento, solicita invisibilidade, morte e remoção da vítima e tenta inserir a estátua. `FrozenEntity` usa dimensões da vítima e pode solicitar oito fragmentos de Icicle, com dano armazenado e dono resolvido. A aceitação da troca, a autoria após reload e a atribuição de Mastery exigem QA. [Estátua e fragmentos](../EXACT-5.1-ICE-AGE.md#congelamento-e-fragmentos)

`FrozenUtils.freezeSurroundingBlocks` usa disco horizontal inclusivo. Faces podem ocupar um vizinho além do disco. A superfície tem derretimento por random tick, e água, lava e blocos de `freeze_ignore` seguem condições próprias. O scope de configuração e as proteções de terreno dependem dos consumidores do servidor. [Ramos de terreno](../EXACT-5.1-ICE-AGE.md#terreno-e-ciclo-do-gelo)

## Obtenção e integração

`allowCrafting` e `allowLooting` retornam falso. A tag `station_only_roll` do publisher inclui Ice Chamber. `ArchmageRerollHelper.creatableSpells` lista magias ativas, exclui `NONE` e aceita a tag no filtro de candidatos da estação. O sorteio verifica raridade, escolhe um candidato e usa o nível mínimo da raridade para criar o pergaminho. A estação aplica filtro de saída após o sorteio e extrai um pergaminho elegível no fluxo de entrada. A fase observada de reroll usa 40 ticks processados. A presença no conjunto permite o resultado pelas condições nativas. A entrega efetiva depende de configuração, insumos e filtros. [Rota de obtenção](../EXACT-5.1-ICE-CHAMBER.md#rota-de-obtenção-e-reprodução)

O Frostling lê Ice Chamber de `frostling/attack` pela lista normal de `WizardAttackGoal`. A rota usa `max(1, trunc(nívelMáximo × qualidadeSorteada))` antes de verificar a parada e solicitar cast. O registro também aparece no compêndio pela lista de ataque. O cast aceito e a frequência real do familiar seguem pendentes.

O Iron’s controla início, custo, cooldown e eventos de dano. Alshanex controla mira, os ramos de impacto e as tentativas de troca e terreno. Black Arcana, Enshrouded e RPG Skill Tree podem consultar os parâmetros para planejar perks. Dano aceito, substituição, terreno e impactos dos fragmentos precisam de atribuição nativa antes de contabilizar Mastery. A igualdade da cópia instalada e a execução em jogo continuam pendentes. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. [Selo 5.1](../EXACT-5.1-ICE-CHAMBER.json)

## Evidência histórica

O inventário anterior confirmou o registro e os descritores na 4.0.3. A prova numérica desta ficha usa os publishers 5.1, 3.16.4 e 2.1. [ABI da 4.0.3](../EXACT-4.0.3-RITUAL-SCHEMA-SPELL-ABI-20261029.md)

## Consumidor de dimensões da estátua — complemento do replay 47972031659

`net/alshanex/alshanex_familiars/mixin/FrozenLivingEntityMixin`, classe SHA-256 `9eb10d413f30197e07565a5cbda8a7251353bd02e47b22e269daf698a8dbb059`, método `modifyDimensions(Pose,CallbackInfoReturnable)V`, Code SHA-256 `e04431586d56a95c1e34790b67c8af640b812349c264e420373fb635deb990cd`: @Mixin LivingEntity, @Inject getDimensions HEAD cancellable=true. Só se this instanceof FrozenEntity @5–8, resolve getFrozenEntitySize @19 e setReturnValue @22; outras entidades seguem fluxo normal. Consumidor da estátua já catalogada, não nova magia nem novo efeito global. [Replay e metadata](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47972031659/job/147160212135). NO_MUTATION.
