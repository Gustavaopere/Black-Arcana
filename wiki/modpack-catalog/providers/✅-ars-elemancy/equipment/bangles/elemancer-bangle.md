# Bracelete Elemancer — Ars Elemancy 1.18.3

✅ **`ars_elemancy:elemancer_bangle`** · `ars_elemancy-1.21.1-1.18.3.jar` · SHA-1 `f7e01437c86fc74e2abb2ad93554dc20c30b214b` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

Descrição técnica própria. [Registro, hashes e reprodução](../../EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Consumidores do host](../../HOST-CONSUMERS.md) · [Família Elemancer](../../EQUIPMENT-CATALOG.md).

A [ficha da família](../elemancer.md) relaciona os demais itens. Escolas da família em `SpellSchools.ELEMENTAL` (Air + Earth + Fire + Water).

## Atributos e gatilhos

`ModItems.<clinit>` @451 registra o bracelete em `curios:bracelet`. Pilha única épica resistente ao fogo. `ElemancyBangle.getAttributeModifiers` @4–533 percorre as bases da escola. Curios equipa e atualiza no servidor por atributo e ID do slot. As operações abaixo são `ADD_VALUE`. Os valores de velocidade disputam o mesmo ID. Vale a última escrita e duas contribuições idênticas não se acumulam. Mudança de clima ou posição sem trocar a pilha não garante recálculo.

| Base | Portador equipado | Evento de dano |
| --- | --- | --- |
| Air | `MOVEMENT_SPEED +0,06` e `ATTACK_KNOCKBACK +1,2`. | Sem ramo ofensivo de Air em `banglesSpecials`. |
| Earth | `KNOCKBACK_RESISTANCE +0,3`. | Solicita Snare 60 ticks, amplificador 0, na vítima. Como defesa do portador, solicita cancelamento de cacto e arbustos de sweet berry ou source berry. |
| Fire | Se a temperatura base do bioma em `getOnPos()` passa de 1,8, `MOVEMENT_SPEED +0,035`. | Define 100 ticks de fogo na vítima. |
| Water | `SWIM_SPEED +0,5` e, sob `isInWaterOrRain`, `MOVEMENT_SPEED +0,035`. | Soma 100 aos ticks congelados da vítima. |

`DamageEvents.banglesSpecials(LivingIncomingDamageEvent)` @0–315 consulta o jogador causador da fonte, diferente da vítima, e exclui sua própria invocação via `getOwnerAlt`. @442–515 trata a defesa terrestre. O ataque pode ser de outra origem além de magia. O callback precede a confirmação do dano, sem rolagem própria. `ISchoolBangle.hasBangle` exige servidor. O bracelete não adquire outro alvo nem cria fonte de dano, projétil ou temporizador de recarga. Retirar o item encerra os modificadores do slot, sem desfazer retroativamente o estado da vítima.

`ISchoolBangle.applyItemModifiers` @0–54 encontra ELEMENTAL no mapa de poder. O acréscimo condicional de +2 ao modificador de dano fica inativo. AOE, alcance, duração do cast e mana pertencem à ação original. [Atribuição e recomputação](../../CURIOS.md) · [Braceletes](../../BANGLES.md).

## Obtenção de `ars_elemancy:elemancer_bangle`

| JSON em `data/ars_elemancy/recipe/` | Tipo | Reagente central | Pedestais | Source |
| --- | --- | --- | --- | ---: |
| `elemancer_bangle_1.json` | `ars_nouveau:enchanting_apparatus` | `ars_elemancy:tempest_bangle` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:lava_bangle` | 7000 |
| `elemancer_bangle_2.json` | `ars_nouveau:enchanting_apparatus` | `ars_elemancy:lava_bangle` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:tempest_bangle` | 7000 |
| `elemancer_bangle_3.json` | `ars_nouveau:enchanting_apparatus` | `ars_elemancy:cinder_bangle` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:mire_bangle` | 7000 |
| `elemancer_bangle_4.json` | `ars_nouveau:enchanting_apparatus` | `ars_elemancy:mire_bangle` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:cinder_bangle` | 7000 |
| `elemancer_bangle_5.json` | `ars_nouveau:enchanting_apparatus` | `ars_elemancy:silt_bangle` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:vapor_bangle` | 7000 |
| `elemancer_bangle_6.json` | `ars_nouveau:enchanting_apparatus` | `ars_elemancy:vapor_bangle` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:silt_bangle` | 7000 |

A pilha no centro fornece o patch de componentes. Inverter o par pode mudar o estado transferido. [Máquina, geometria, custo e recarga de dados](../../ACQUISITION.md).

## Integração e validação

O mapa de atributos, o builder e o evento de dano oferecem pontos distintos para estudar potência e controle. Não contar a tentativa de efeito como dano aceito nem realimentar o evento. [Limites das três integrações](../../INTEGRATION-RULES.md). O servidor resolve o estado. Na ausência do contrato, manter a integração desativada.

**Teste físico pendente.** Comparar equipar, trocar de bioma ou água, reequipar e relogar. Medir atributo pelo ID do slot. Atacar uma vítima, invocação própria e alvo com dano vetado e registrar o estado remanescente.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
