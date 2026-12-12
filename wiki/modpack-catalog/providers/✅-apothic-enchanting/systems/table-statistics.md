# Estatísticas da mesa, prateleiras e Max Eterna

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

`EnchantingStatRegistry` carrega o registro `apothic_enchanting:enchanting_stats` via codecs do Placebo. `BlockStats` resolve seletores `block`, `blocks` e `tag` e associa os blocos ao registro após o reload. Os valores de `Stats.CODEC` quando ausentes são teto Eterna 30, Eterna/Quanta/Arcana 0 e pistas 0. Para bloco mapeado, o registro usa todos os campos da ficha de dados. Fora do mapa, usa `state.getEnchantPowerBonus(...) × 2` para Eterna e `api.EnchantmentStatBlock` para teto, Quanta, Arcana e pistas. A API também fornece blacklist, tesouro, estabilidade e partículas.

| Campo | Consumidor e expressão |
| --- | --- |
| Área | `EnchantmentTableStats.gatherStats` segue `EnchantingTableBlock.BOOKSHELF_OFFSETS`. `canReadStatsFrom` exige tag `minecraft:enchantment_power_transmitter` no bloco intermediário com `(dx/2, dy, dz/2)` por divisão inteira. O agregador ignora ar. |
| Eterna | `Builder.addEterna` soma por teto. `build` ordena os tetos do menor ao maior e soma o grupo, limitando o acumulado a esse teto se for positivo. Grupos de teto não positivo somam sem esse limite. O construtor final limita Eterna a 0–100. |
| Quanta, Arcana e pistas | Quanta inicial 15, Arcana 0, pistas 1. Soma-se cada bloco. Quanta e Arcana ficam em 0–100, pistas com mínimo zero. Blacklist usa união de chaves. Um fornecedor de tesouro/estabilidade ativa a flag correspondente. |
| Teto pessoal | `Ench.Attributes.MAX_ETERNA` registra `apothic_enchanting:max_eterna`, base 100, faixa 0–100, sincronizável. `ApothicEnchanting.applyAttribs` o adiciona aos tipos apresentados ao evento. `EnchantmentTableStats.eterna(Player)` lê `min(eternaDaMesa, atributoEfetivo)`. Raven também lê o atributo e converte a inteiro ao gravar os controles. |
| Custo e efeito | O requisito é preencher a geometria da mesa com blocos e manter o caminho válido. O agregado não consome blocos ou XP por leitura, nem tem cooldown próprio. O gasto de XP e lápis ocorre na confirmação da oferta. A estatística altera a seleção e as condições da infusão. |

As [velas](candle-arcana.md) fornecem 1,25 de Arcana por vela via `CandleBlockMixin` quando não há perfil para o bloco. Os 26 registros stock ficam em [Perfis de prateleiras](../table-stats/INDEX.md). Os três fornecedores com métodos próprios de estabilidade, tesouro e filtro ficam em [Prateleiras especiais](special-shelves.md). A mesa Raven substitui três valores de estatística, mantendo as flags e pistas recolhidas do entorno.

## Integração e evidência

Alterar Eterna pessoal e alterar a contribuição de um bloco são intervenções em consumidores diferentes. O atributo pode limitar o resultado da mesa antes da oferta e da infusão; Quanta, Arcana e estabilidade são fatos da mesa. Esses valores não são recursos de conjuração do Black Arcana, do RPG Skill Tree ou do Enshrouded. Um contrato mutador que use a API precisa preservar posição, jogador, reload e sincronização.

Os nomes, codecs, defaults, montantes e consumidores são do JAR 1.6.2 e da fonte pinada. A composição efetiva de datapacks e modificadores de atributos permanece pendente de QA. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [Agregação na fonte 1.6.2](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/EnchantmentTableStats.java)
