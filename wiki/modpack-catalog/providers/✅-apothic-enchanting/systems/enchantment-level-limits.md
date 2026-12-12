# Limites configuráveis de encantamento

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

Em reload, `ApothEnchEvents.reload` reconstrói `ApothicEnchanting.ENCHANTMENT_INFO` a partir dos holders do registry usando configuração `enchantments` do Apothic Attributes. O alvo é cada identidade de encantamento carregada, inclusive de outros mods. `EnchantmentInfoPayload` sincroniza o mapa. `getEnchInfo` usa fallback do encantamento em ausência de entrada e prevê erro se a informação for consultada no servidor antes da carga.

| Campo | Contrato |
| --- | --- |
| Limite normal e de loot | `Max Level` e `Max Loot Level` aceitam 1–127 e são independentes. Loot tem default no máximo da definição original. O máximo normal mantém nível único no default e usa potência até 200 nos demais. `EnchHooks.getMaxLevel` e `getMaxLootLevel` são referenciados por coremods distintos. Ambos calculam `min(limiteConfigurado, hardCapIMC)`. |
| Hard cap | `ApothicEnchanting.handleIMC` recebe `set_ench_hard_cap` com par chave de encantamento não nula e inteiro positivo. A chave indexa o mapa `ENCH_HARD_CAPS`, com fallback 127. O IMC restringe os getters de máximo normal e loot. |
| Limite efetivo | `Forced Level Cap` aceita −1–127 e default −1. Um cap diferente de −1 abaixo de `Max Level` é ignorado durante carregamento. `ApothEnchEvents.clamp(GetEnchantmentLevelEvent)` reduz níveis retornados acima do cap ativo. A consulta dos níveis tem autoridade distinta do armazenamento no item. |
| Potência | O máximo de potência default é 200. Até o máximo original, `DefaultMinPowerFunction` lê `getMinCost(L)`. Acima dele e de nível 1, adiciona `d × int((L − maxOriginal)^1,6)` a `getMinCost(L)`, onde `d` é diferença do custo mínimo entre os últimos dois níveis e recebe 15 quando zero. `Min Power Function` e `Max Power Function` aceitam expressões com variável `x` igual ao nível. A mesa usa limites inclusivos. |

`ApothicEnchanting.getDefaultMaxLevel` conserva o máximo original se for 1 ou se a potência mínima inicial já for ≥200. Nos outros casos testa níveis sucessivos. Retorna o nível recém-testado se a potência se repetir ou chegar a 200, e retorna o nível anterior ao ultrapassar 200.

O script `ench_info_loot_redirector.js` seleciona `EnchantRandomlyFunction`, `VillagerTrades$EnchantBookForEmeralds`, `EnchantmentHelper` e `SingleEnchantment`. O script `ench_info_redirector.js` inclui `AnvilMenu`, `EnchantCommand`, `CreativeModeTabs`, `Enchantment` e `EnchantedBookItem`, além de classes opcionais. Esses conjuntos delimitam a busca por chamadas de máximo em cada caminho. O resultado da transformação no modpack depende do carregador.

A configuração afeta disponibilidade e nível de encantamento. A leitura desses caps não tem custo de mana, cooldown, alvo espacial, projétil ou dano. A aplicação na mesa, loot ou bigorna depende do chamador. O ajuste por IMC é uma interface de carregamento do provider, sem contrato de mutação dinâmica por jogador verificado. Perks de RPG e magia devem preservar a distinção entre nível nominal, nível máximo de aquisição e nível efetivo consultado.

O selo cobre classes, coremods, recursos e versões. A aplicação de mixins/coremods, o conteúdo efetivo do config e a composição com datapacks seguem pendentes de QA. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [EnchantmentInfo](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/EnchantmentInfo.java)
