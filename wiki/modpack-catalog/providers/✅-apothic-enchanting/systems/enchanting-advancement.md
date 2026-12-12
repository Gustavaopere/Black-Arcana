# Critério de progresso por encantamento

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

`Ench.Triggers.ENCHANTED` registra `apothic_enchanting:enchanted`, implementado por `EnchantedTrigger`. `ApothEnchantmentMenu.clickMenuButton` envia o evento a um `ServerPlayer` depois de trocar a stack e liquidar o clique, acompanhado do critério vanilla `ENCHANTED_ITEM`. O payload lógico do critério contém a stack resultante, nível da opção, Eterna pessoal, Quanta, Arcana e estabilidade.

O codec tem um predicado de jogador para `SimpleCriterionTrigger`, um de item, faixas `levels`, `eterna`, `quanta`, `arcana` e flag `stable`. `TriggerInstance.test` exige interseção de todos os filtros presentes, sem raio, cálculo de dano ou custo adicional. O JAR inclui 13 avanços desse tipo e outros 10 de inventário (`minecraft:inventory_changed`). Nenhum dos 23 declara `rewards`. O custo ocorre no [menu](enchanting-table.md).

| IDs no namespace `apothic_enchanting` | Filtros inclusivos do critério de encantamento |
| --- | --- |
| `30ench`, `60ench`, `80ench`, `100ench` | Nível da oferta a partir de 30, 60, 80 ou 100, respectivamente, até 2000 |
| `arcana50`, `arcana100` | Arcana de 50 ou 100 até 1000 |
| `quanta0`, `quanta50`, `quanta100` | Quanta exatamente zero no primeiro, de 50 ou 100 até 1000 nos demais |
| `enchanting_stats` | Eterna, Quanta e Arcana entre 10 e 2000 |
| `max_stats` | Eterna, Quanta e Arcana entre 100 e 1000 |
| `max_rectified` | Eterna de 50 a 1000, Quanta e Arcana de 100 a 1000 e `stable = true` |
| `max_stable` | Eterna e Arcana de 100 a 1000 e Quanta exatamente zero. O JSON não exige `stable`. |

Os limites dos predicados são intervalos aceitos. A mesa ainda limita Eterna, Quanta e Arcana a 100.

O critério distingue o resultado da mesa de oferta apenas visualizada. RPG Skill Tree pode usar o mesmo fato de conclusão como referência de autoria para futura integração. O critério nativo tem autoridade sobre o avanço declarativo. A validade de uma ponte para Mastery, hooks mutadores e o escopo efetivo de datapacks seguem pendentes. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [EnchantedTrigger](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/advancements/EnchantedTrigger.java)
