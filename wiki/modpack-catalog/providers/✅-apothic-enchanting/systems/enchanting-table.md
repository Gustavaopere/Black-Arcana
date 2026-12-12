# Mesa de encantamento e seleção de ofertas

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

`BlocksMixin` substitui a instância da mesa vanilla por `ApothEnchantingTableBlock`. O provider também registra a mesa `apothic_enchanting:apothic_enchanting_table` e a variante Raven. O menu separa a entrada do jogador do combustível da tag `Tags.Items.ENCHANTING_FUELS`, como lápis-lazúli. O attachment `EnchantmentTableItemHandler.TYPE` serializa apenas o slot de combustível. `EnchantingTableBlockEntityMixin.clearContent` esvazia o handler. Quando o tipo de bloco muda, `ApothEnchantingTableBlock.onRemove` solicita a queda do combustível ainda presente. A abertura e o clique usam jogador e posição da mesa no servidor. `stillValid` exige bloco do tipo `EnchantingTableBlock` e interação a até 4,0 do bloco pela API vanilla.

## Seleção e custo

| Ponto | Comportamento stock |
| --- | --- |
| Elegibilidade | `slotsChanged` exige stack de tamanho 1 e entrada de infusão ou item encantável vazio de encantamentos comuns. Uma stack com apenas maldições passa pela checagem nativa. `ItemMixin` muda o valor base de encantabilidade de `Item` para 1 e redireciona uma checagem de componente dentro de `isEnchantable`. Subclasses ainda podem sobrescrever o método. |
| Oferta | `getEnchantmentCost` arredonda Eterna para a terceira oferta. As duas primeiras arredondam `round(eterna) × U`, com intervalos aproximados 0,2–0,4 e 0,6–0,8 e piso 1. O menu usa Eterna mínima 1,5 nesse cálculo, ajusta o custo uma vez quando abaixo de `slot + 1` e chama `EventHooks.onEnchantmentLevelSet` para cada opção. [Eterna e prateleiras](table-statistics.md) |
| Seleção | `getEnchantmentList` usa seed do jogador + índice do slot. `getPossibleEnchantments` admite tag de mesa ou, com tesouro habilitado, tag de tesouro, exclui blacklist e encantamentos já presentes. `getAvailableEnchantmentResults` chama `isPrimaryItemFor` e seleciona o maior nível com potência dentro dos limites inclusive. `pickEnchantment` sorteia por peso e remove incompatíveis por `Enchantment.areCompatible`. |
| Quanta | `getQuantaFactor` usa `1 + Q × u / 100`, com `u = nextFloat()` quando estável, ou `u = clamp(nextGaussian()/3, −1, 1)` caso contrário. A potência sorteada é `clamp(round(nívelDaOferta × fator), 1, 200)`. |
| Arcana | `Arcana.getForThreshold` seleciona o maior degrau ≤ Arcana (0, 10, …, 90, 99). `LegacyRarity.byWeight` separa pesos originais >10, >5, >2 e ≤2. A tabela abaixo dá pesos substitutos. A seleção pede uma escolha a cada limiar 0/33/66/99 se restarem candidatos. Extras usam `nextInt(limite) <= nível`. O limite fica fixo em `max(50, int(nívelInicial × 1,15))` e o nível da comparação cai pela metade com divisão inteira após cada extra. |
| Encantabilidade | A chance calculada começa em `min(0,80, encantabilidade/100)`, com adendo `clamp(3,5 × ln(encantabilidade − 80)/100, 0, 0,20)`. O publisher chama `nextFloat` em @280 e pula o incremento com `fcmpl; iflt 320` em @287–288. Para encantabilidade de 1 a 79, o logaritmo de número negativo resulta em `NaN`. O clamp de Java 21 mantém `NaN` e `fcmpl` devolve −1, saltando o +1. Em 80, o logaritmo de zero dá −∞ e o adendo fica em zero. Para chance finita o incremento exige sorteio ≥ chance. A seleção inicial requer encantabilidade positiva. O guia de release descreve a chance de aumento de forma diferente. A reprodução em modpack segue pendente. |
| Liquidação | `clickMenuButton` exige botão 0–2, item presente, custo positivo e, fora de criativo, `slot + 1` de combustível e nível suficiente para a oferta e para o slot. Se houver seleção, debita XP com `MiscUtil.getExpCostForSlot`, soma de `EnchantmentUtils.getExperienceForLevel(nível − i)` para `i=0..slot` menos 1. Aplica seleção ou infusão, consome combustível fora de instabuild, avança seed, chama critérios e atualiza o menu. |

| Limiar de Arcana | Comum | Incomum | Raro | Muito raro |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | 5 | 2 | 1 |
| 10 | 8 | 5 | 3 | 1 |
| 20 | 7 | 5 | 4 | 2 |
| 30 | 5 | 5 | 4 | 2 |
| 40 | 5 | 5 | 4 | 3 |
| 50 | 5 | 5 | 5 | 5 |
| 60 | 3 | 4 | 5 | 5 |
| 70 | 2 | 4 | 5 | 5 |
| 80 | 2 | 4 | 5 | 7 |
| 90 | 1 | 3 | 5 | 8 |
| 99 | 1 | 2 | 5 | 10 |

O alvo é a stack na mesa. O menu não cria projétil, dano, mana ou cooldown próprio. `CluePayload` envia pistas por opção do servidor ao cliente; cada pista retira um candidato da lista de apresentação. A quantidade de pistas é uma estatística da mesa. A terceira opção pode exibir a sentinela de infusão. [Sistema de infusão](infusion-recipes.md) · [Mesa Raven](raven-enchanting-table.md)

## Integração e evidência

`api.EnchantableItem.selectEnchantments` recebe a lista candidata, RNG do provider, stack, nível corrente e estatísticas. O contrato permite ajuste da seleção pelo próprio item. Custos e conclusão do menu permanecem sob autoridade do provider; os resultados de efeitos dependem dos encantamentos aplicados. Black Arcana, RPG Skill Tree e Enshrouded podem distinguir oferta, item encantado e efeito equipado. Uma oferta calculada ainda não constitui aquisição nem evento de Mastery.

`ApothEnchantmentMenu`, `ApothEnchantmentHelper`, `Arcana`, `LegacyRarity` e `MiscUtil` foram conferidos no JAR publicado e no source pinado. Configuração efetiva, compatibilidade de outros listeners, hooks mutadores e QA física seguem pendentes. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [Seleção na fonte 1.6.2](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/ApothEnchantmentHelper.java)
