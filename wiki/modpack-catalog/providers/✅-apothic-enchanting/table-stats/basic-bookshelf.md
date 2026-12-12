# Basic Bookshelf

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

Perfil `apothic_enchanting:basic_bookshelf` do registry `enchanting_stats`. Bloco `apothic_enchanting:basic_bookshelf`. `EnchantingStatRegistry.BlockStats` resolve o alvo após reload e expõe os valores ao leitor de mesa.

| Campo | Valor por bloco | Origem |
| --- | ---: | --- |
| `maxEterna` | 30 | default do codec |
| `eterna` | 2 | JSON |
| `quanta` | 0 | default do codec |
| `arcana` | 0 | default do codec |
| `clues` | 0 | default do codec |

`EnchantmentTableStats.gatherStats` lê a contribuição quando o bloco está em `BOOKSHELF_OFFSETS` e o caminho intermediário passa pela tag de transmissão. O teto positivo limita o acumulado desse grupo durante a soma em ordem crescente. A mesa soma Quanta, Arcana e pistas com os demais fornecedores antes dos clamps. O leitor usa valor direto do JSON para Eterna. A conversão ×2 do fallback aplica-se a blocos sem perfil mapeado. Flags de filtro, estabilidade e tesouro vêm da API separada do bloco. [Agregação e geometria](../systems/table-statistics.md)

O efeito se aplica à mesa e às ofertas compatíveis. O requisito físico é o bloco no entorno válido. A contribuição não despende XP, item, durabilidade ou cooldown e não gera dano ou projétil. O provider controla reload e composição dos dados. Uma perk pode interpretar a contribuição por ID e a Eterna efetiva após agregação e teto pessoal. Hooks mutadores, ordem real de datapacks e QA em jogo seguem pendentes.

O JSON exato está em `data/apothic_enchanting/enchanting_stats/basic_bookshelf.json`. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo binário](../EXACT-1.6.2-N2-EVIDENCE.json) · [JSON da versão publicada](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/enchanting_stats/basic_bookshelf.json)
