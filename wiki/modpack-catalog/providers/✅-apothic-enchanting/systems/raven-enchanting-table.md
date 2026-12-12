# Mesa de encantamento Raven

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

`apothic_enchanting:raven_enchanting_table` abre `RavenEnchantmentMenu`. `RavenTableStats.TYPE` é um attachment persistente do bloco, com três inteiros Eterna, Quanta e Arcana, cada um com codec 0–100 e default 0. A leitura de `gatherStats` usa esses três valores e recolhe pistas, blacklist, tesouro e estabilidade dos blocos ao redor.

| Fronteira | Contrato |
| --- | --- |
| Edição | `SetRavenStatsPayload` é PLAY serverbound na versão 1. O caminho observado exige menu atual do tipo `RavenEnchantmentMenu`. `setPlayerStats` chama `setRavenStats` e recalcula slots. Eterna é limitada a 0 até `int(MAX_ETERNA do jogador)`; Quanta e Arcana são limitadas a 0–100. |
| Estado | O menu servidor tem referência ao attachment do bloco. O menu cliente recebe posição e três valores na abertura. `StatsPayload`, `CluePayload` e `EnchantmentInfoPayload` são PLAY clientbound versão 1, para estatísticas, pistas e parâmetros de encantamentos, respectivamente. |
| Alvo e geometria | O controlador se refere ao jogador com menu aberto e ao bloco correspondente. O entorno fornece as flags pelo mesmo leitor de posições da mesa normal. O efeito principal é a atualização das ofertas, sem dano, entidade ou projétil. |
| Custo | Ajustar valores nativos aciona o recálculo do menu. A confirmação é que usa XP e lápis-lazúli conforme `ApothEnchantmentMenu`. O attachment não tem contador de tempo próprio. |

`RavenTransferHandler` integra o preenchimento de infusão à interface JEI quando a compatibilidade é carregada. O helper do JEI usa entrada 0 e 36 slots de inventário a partir do índice 2. Se a transferência delegada terminar sem erro e `doTransfer` for verdadeiro, o cliente arredonda os três mínimos da receita para cima, chama `setRavenStats` e envia `SetRavenStatsPayload`. A simulação não envia esse pedido. Os limites do servidor e a confirmação da receita continuam separados. O perfil efetivo do modpack e a persistência após recarga merecem teste em jogo. Black Arcana, Enshrouded e RPG Skill Tree preservam o provider como dono dos valores e do resultado da mesa.

[Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [RavenEnchantmentMenu](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/RavenEnchantmentMenu.java) · [Mesa comum](enchanting-table.md)
