# Miner's Fervor

**Apothic Enchanting 1.6.2** · `apothic_enchanting:miners_fervor` · `STATIC_TECHNICAL_CATALOG_ONLY`

O encantamento fornece um `LevelBasedValue` ao componente `apothic_enchanting:miners_fervor`. `ApothEnchEvents.breakSpeedLow(PlayerEvent.BreakSpeed)` lê a ferramenta da mão principal e sobrescreve a velocidade do evento quando seus gates passam. A prioridade do handler é LOW. [Recurso imutável][json] · [Consumidor e gates][consumer].

## Equipamento e parâmetros

| Campo do recurso | Valor padrão |
|---|---|
| Itens suportados | `#minecraft:enchantable/mining` |
| Slot ativo | `mainhand` |
| Nível máximo | 5 |
| Peso | 2 |
| Custo mínimo de seleção | `45 + 30(L−1)` |
| Custo máximo de seleção | 200 |
| `anvil_cost` | 10 |
| Exclusividade | `minecraft:efficiency` |

A função do componente é `F(L)=12 + 4.5(L−1)`. O handler exige stack não vazia, um par retornado por `EnchantmentHelper.getHighestLevel`, `stack.getDestroySpeed(state)>1` e dureza `H>0`. H vem do estado do bloco, level do jogador e posição do evento, com `BlockPos.ZERO` como fallback quando a posição está ausente.

No caminho aceito, a velocidade escrita é **`min(29.9999F,F(L)) × H`**. Nos níveis 1 a 5, o coeficiente antes de H é 12, 16.5, 21, 25.5 e 29.9999. A escrita substitui o valor corrente do evento. O limite 29.9999 atua sobre o coeficiente, e a velocidade final pode ser maior que esse número em blocos mais duros. A propriedade de impedir quebra instantânea depende também da fórmula de progresso, adequação da ferramenta e de modificações posteriores do host. O recorte garante a fórmula e o teto locais, com a ordem final do modpack em QA.

## Alvo, custo e integração

O receptor é a velocidade de mineração do jogador para o bloco presente no evento. O handler não quebra o bloco, não gera drops nem define dano, projétil ou área. O débito normal de durabilidade e a execução da quebra continuam nos consumidores do host. Os custos de seleção e bigorna são metadados de aquisição. Não há custo próprio de mana ou cooldown neste callback. O método não declara uma guarda local de lado.

O contrato pertence ao Apothic Enchanting e ao pipeline nativo de encantamentos. Black Arcana não deve reaplicar o efeito, cobrar recursos paralelos ou atribuir Mastery por cada callback. RPG Skill Tree e Enshrouded podem consultar os parâmetros documentados, com mutação e autoria condicionadas a um contrato próprio. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. O N2 fecha o recorte estático descrito. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md) · [Evidência reproduzível](../EXACT-1.6.2-N2-EVIDENCE.json).

## Validação delimitada

O JAR publicado `ApothicEnchanting-1.21.1-1.6.2.jar`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`, contém o JSON byte-idêntico ao generated resource do release pin `00fbcf00a2f42701645daf8906e54f67ec65a5dc`, SHA-256 `56543df9b80d32e1e59161e8759acc8bb85b32ef41a8631dd03d28715e00e735`. No método compilado `breakSpeedLow`, os anchors são leitura do componente em `@19–22`, gate de ferramenta em `@37–42`, fallback de posição em `@54–66`, dureza positiva em `@73–75`, teto em `@79`, calculate em `@101`, Math.min em `@106`, produto em `@111` e setNewSpeed em `@112`. QA pendente cobre bloco de dureza zero/negativa, ferramenta inadequada, evento sem posição, alterações após LOW e recursos de datapack.

[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/miners_fervor.json#L1-L29
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L246-L263
