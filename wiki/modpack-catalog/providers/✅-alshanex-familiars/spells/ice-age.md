# Ice Age

**✅ Contrato técnico estático** · Alshanex’s Familiars 5.1 · `alshanex_familiars:ice_age`

Ice Age canaliza ondas crescentes ao redor do conjurador. As ondas solicitam dano Ice, podem substituir criaturas enfraquecidas por estátuas congeladas e também afetam o terreno. `PetSpellRegistry.ICE_AGE` registra `IceAgeSpell`. O recorte usa os JARs publisher Alshanex 5.1, Iron’s 3.16.4 e FamiliarsLib 2.1. A identidade da cópia instalada segue pendente. [Auditoria dos três JARs](../EXACT-5.1-ICE-AGE.md)

## Parâmetros e custo

| Campo | Contrato estático |
|---|---|
| Escola, raridade e nível | Ice, COMMON, máximo declarado 10 |
| Canalização | CONTINUOUS. `getCastTime(L)` retorna `55 + 5L` ticks. Iron’s arredonda o produto pelo atributo `CAST_TIME_REDUCTION` para ator vivo. |
| Mana | `trunc((5 + L − 1) × MANA_MULTIPLIER)` por consulta. A origem do cast, o evento do Iron’s e o estado de recast governam o débito. |
| Cooldown | 20 s declarados, equivalentes a 400 ticks antes do processamento nativo. |
| Dano pedido | `D = 1 + 0,4 × S`, com `S` calculado pelo Iron’s a partir de `5 + L − 1`, dos poderes geral e da escola e do multiplicador configurado. |
| Raio nominal | `R = 6 + 1,5L`. `getRadius` usa o nível e ignora os atributos do conjurador. |

Com multiplicadores iguais a 1, L1 produz dano pedido 3, duração base 60 ticks e raio nominal 7,5. L10 produz dano 6,6, duração base 105 ticks e raio nominal 21. Para jogador, `MagicManager.lambda$tick$0 @159–210` consulta o custo periódico e testa uma reserva de duas vezes esse valor nas origens que consomem mana. O débito usa o custo do `SpellOnCastEvent`. O callback da onda usa o nível que `MagicData` guardou ao iniciar o cast. Os pedidos de onda e as operações de mana têm cadências verificáveis na cadeia do host. [Offsets da canalização](../EXACT-5.1-ICE-AGE.md#canalização-alvo-e-ia)

## Ondas, seleção e fonte de dano

`onServerCastTick @5–51` aumenta `initialRadius` em 2 quando `(remaining + 1) % 10 == 0`. `freezeAround` roda enquanto o raio inteiro da onda é menor ou igual a `R`. Uma sessão isolada iniciada em zero solicita ondas nos raios 2, 4, 6 e seguintes, sujeitas ao tempo de canalização. `onServerCastComplete @0–16` zera o campo na instância registrada do feitiço. Casts simultâneos e cancelamentos intercalados precisam de QA para comprovar o isolamento entre conjuradores.

`freezeAround @109–148` consulta a caixa do conjurador expandida em `(r, 4, r)`, filtra aliança e exige linha de visão. O consumidor exige uma instância de `LivingEntity` com distância² estritamente menor que `r²`, repete a checagem de aliança e exclui as estátuas. A fonte padrão é `irons_spellbooks:ice_magic`, com `freezeTicks=80`. No evento pós-dano, `DamageSources.postHitEffects @79–108` solicita **+160 no contador de congelamento** quando a vítima passa em `canFreeze`. O número descreve uma escrita do host. O efeito percebido depende do tratamento posterior do contador.

## Estátua e fragmentos

Depois do pedido de dano, a magia avalia a vida da vítima. Uma criatura que pertence à tag `freezeable_entities` e cuja vida observada fica abaixo de 10% do máximo ou menor ou igual ao valor recalculado de `D` pode entrar no ramo de substituição. A magia exclui jogadores desse ramo. O callback ignora o retorno de `applyDamage`, solicita invisibilidade, morte e remoção da vítima e depois tenta inserir `alshanex_familiars:frozen_entity`. A aceitação da troca e sua atribuição a progressão exigem validação em jogo.

A estátua parte de 0,5 × 0,5 blocos e atualiza suas dimensões pelas da criatura copiada. Seu contador de 200 ticks processados pode acionar o estilhaçamento, que solicita oito projéteis `irons_spellbooks:icicle` de 0,5 × 0,5, separados por 45°, com velocidade inicial nominal 0,55 e gravidade. Cada fragmento recebe o dano armazenado na estátua, usa o invocador resolvido como proprietário e solicita dano pela fonte de Icicle no impacto. O projétil pede descarte ao colidir com bloco e preserva a perfuração infinita na rota observada de impacto em entidade. O save adicional guarda dimensões, aparência e UUID do invocador. Seus métodos de leitura e escrita omitem timer e dano de estilhaçamento. A duração, o dano e a autoria dos fragmentos após descarregamento requerem QA.

## Terreno e integração

`FrozenUtils.freezeSurroundingBlocks` varre um **disco horizontal inclusivo** de raio `r` na faixa vertical de −3 a +3 em torno do bloco do conjurador. A rotina aplica camadas de gelo em faces elegíveis, pode converter água em gelo fosco e lava em magma. A opção `SPELL_GREIFING`, com padrão publicado `false`, condiciona a conversão direta dos blocos da tag `freeze_ignore`. As faces de gelo podem ocupar o bloco vizinho além do disco ou da faixa em Y. `IceSurfaceBlock.randomTick` solicita derretimento com chance de 1/2 por random tick recebido ou com luz de bloco acima de `11 − getLightBlock`. Proteções de mundo, conversões aceitas e duração efetiva precisam de QA. [Ramos de terreno](../EXACT-5.1-ICE-AGE.md#terreno-e-ciclo-do-gelo)

O Frostling usa a mesma magia no `WizardAttackGoal`, com espera sorteada entre 400 e 600 ticks elegíveis na rota de uso único. Os limites padrão de qualidade convertem-se em nível pedido 0 nessa rota. O goal pode pedir interrupção durante o cast quando o alvo ultrapassa distância² 120. O compêndio do familiar lista o mesmo ID. `allowCrafting` e `allowLooting` retornam falso, e as demais condições de obtenção exigem validação.

Para perks e Mastery, a onda, a substituição e os impactos de fragmentos têm consumidores distintos. A atribuição deve preservar o dono nativo e o débito do host. Hooks mutadores, settlement de mana e dano, aceitação da troca e isolamento multiplayer seguem pendentes. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. [Selo 5.1](../EXACT-5.1-ICE-AGE.json)

## Evidência histórica

O inventário anterior confirmou o registro e os descritores da 4.0.3. O contrato numérico desta ficha foi selado para os publishers da 5.1. [ABI da 4.0.3](../EXACT-4.0.3-RITUAL-SCHEMA-SPELL-ABI-20261029.md)
