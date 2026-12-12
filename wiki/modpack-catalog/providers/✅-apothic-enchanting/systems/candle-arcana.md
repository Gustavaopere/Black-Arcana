# Arcana de velas

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

O provider estende `CandleBlock` pelo mixin `CandleBlockMixin`. Na posição consultada, `getArcanaBonus` multiplica o inteiro da propriedade `CANDLES` por `1.25F`. Uma, duas, três ou quatro velas no mesmo bloco fornecem, respectivamente, **1,25, 2,50, 3,75 ou 5 pontos**. O método não consulta a propriedade `LIT`. O alvo desse cálculo é o bloco de velas, sem extensão demonstrada a bolos com vela.

`EnchantingStatRegistry.getArcana` dá precedência a um perfil carregado para o bloco. Na ausência desse perfil, consulta a API do bloco. Os 26 perfis distribuídos não atribuem uma entrada própria às velas. `EnchantmentTableStats.gatherStats` exige uma posição de `BOOKSHELF_OFFSETS` e o transmissor intermediário válido. O acumulador soma as contribuições antes de limitar Arcana a 0–100. A [mesa normal](enchanting-table.md) usa o total nos limiares e pesos de seleção e nos requisitos de [infusão](infusion-recipes.md). A [Raven](raven-enchanting-table.md) usa sua própria Arcana persistida no lugar do total ambiental.

A leitura não consome as velas, não cobra XP, não tem cooldown nem cria projétil ou dano. Para uma perk, a propriedade do bloco, a contribuição lida e o total efetivo da oferta são valores distintos. O provider controla a leitura e a seleção. Uma mudança de datapack ou de estado do bloco exige nova leitura. Hooks mutadores e QA em jogo continuam pendentes. Um teste comparativo deve manter a posição e as demais prateleiras fixas, alternar quantidade e iluminação e repetir na Raven.

O JAR fixa `1.25f` em @0, `CandleBlock.CANDLES` em @3 e `fmul` em @16. [Mixin da versão 1.6.2](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/CandleBlockMixin.java) · [Agregação](table-statistics.md) · [Reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json)
