# Nature’s Blessing

**Contrato técnico estático N2** · Apothic Enchanting **1.6.2** · ID `apothic_enchanting:natures_blessing` · efeito `apothic_enchanting:bonemeal_crops`.

Usa a interação em um bloco para solicitar o comportamento de bonemeal do host e, quando o helper retorna true, desgasta a ferramenta usada. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md) · [Evidência reproduzível](../EXACT-1.6.2-N2-EVIDENCE.json)

## Registro e parâmetros

O [recurso exato][resource] é byte a byte igual ao JSON do JAR `ApothicEnchanting-1.21.1-1.6.2.jar`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`. O [bootstrap][bootstrap] e o [componente persistente][component] estão na revisão oficial `00fbcf00a2f42701645daf8906e54f67ec65a5dc`.

| Parâmetro publicado | Valor |
|---|---|
| Nível máximo do JSON | 3 |
| Itens suportados | `#minecraft:hoes` |
| Slots declarados | `hand` |
| Custo de durabilidade por ativação aceita pelo helper | `c(L)=5−(L−1)=6−L`, valores 5, 4 e 3 |
| Peso | 2 |
| Potência mínima de encantamento | `15+10(L−1)`, valores 15, 25 e 35 |
| Potência máxima | 200 |
| `anvil_cost` | 3 |

O JSON não declara exclusividade. A [tag publicada][tags] inclui o encantamento em `minecraft:non_treasure`. Potência de encantamento e `anvil_cost` são parâmetros de obtenção/aplicação. Configuração e datapacks podem alterar o [perfil efetivo de níveis e potência][config].

## Interação, alvo e execução

`ApothEnchEvents.rightClick(PlayerInteractEvent.RightClickBlock)` usa a prioridade padrão. Obtém a stack da mão do evento e o par retornado por `EnchantmentHelper.getHighestLevel` para `BONEMEAL_CROPS`. Exige efeito presente e jogador sem Shift pressionado. Chama `BoneMealItem.applyBonemeal` com **uma cópia da stack**, o level, a posição do bloco clicado e o jogador. A elegibilidade do bloco, o crescimento e os hooks de bonemeal pertencem a esse helper do host. [Consumidor completo][consumer]

Quando o helper retorna true, avalia o valor de nível, converte para int e solicita `hurtAndBreak(custo, jogador, slotDaMãoDoEvento)` sobre a stack original se o custo for positivo. Cancela a interação e define `InteractionResult.SUCCESS`. Se o par estiver ausente, Shift estiver pressionado ou o helper retornar false, o handler não faz essas escritas finais. Ele não possui guarda própria de lado cliente/servidor.

O custo é pedido **depois** do helper de bonemeal. Não há reserva prévia de durabilidade nem rollback local do crescimento se a ferramenta quebrar. O eventual consumo feito pelo helper sobre sua stack atua na cópia fornecida. `SUCCESS` e true do helper não medem a alteração final de cada bloco sob RNG e eventos do pack. A fonte não acrescenta limite por tick ou cooldown próprio. Se outro perfil produzir custo calculado não positivo, o ramo de desgaste é pulado. O JSON padrão de níveis 1–3 sempre pede custo positivo. [Ordem e gates][consumer]

## Custos, limites e integração

O alvo é a posição da interação já selecionada pelo host, sem busca de criaturas, AOE ou alcance próprio adicional. O handler não cria dano, projétil ou status de combate e não cobra mana ou XP. A durabilidade solicitada continua sujeita às regras de `ItemStack.hurtAndBreak`, incluindo os efeitos do equipamento e do modo de jogo no host real.

Apothic Enchanting conserva o disparo e o desgaste. RPG Skill Tree pode consultar custo, nível e tipo de ferramenta para planejamento. Black Arcana deve preservar a autorização de interação e sua própria `WorldEffectPolicy` quando criar uma ação sua. A policy Black Arcana não intercepta automaticamente o callback interno do provider. Uma integração precisa confirmar modificação aceita e custo efetivo antes de atribuir Mastery, sem repetir bonemeal ou desgaste.

## Validação

Leitura do source fixado, comparação do JSON com o JAR e inspeção transitória de `ApothEnchEvents.class`. Em `rightClick`, consulta do componente em `@6–9`, teste de Shift em `@21`, cópia em `@28`, bonemeal em `@43`, avaliação e conversão do custo em `@66–71`, desgaste em `@93` e cancelamento/SUCCESS em `@98–105`. Esses pontos confirmam o recorte do provider e não substituem a execução do host.

`physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. QA do pack deve cobrir cada nível, Shift, mão secundária, ferramenta quase quebrada, bloco inelegível, bonemeal sem crescimento observado, eventos cancelados, cliente/servidor e proteção de área. [Limites comuns](../EXACT-1.6.2-N2-SCOPE.md)

[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/natures_blessing.json#L1-L27
[bootstrap]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/ApothEnchantmentProvider.java#L342-L352
[component]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L268-L271
[tags]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/EnchTagsProvider.java#L28-L47
[config]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/EnchantmentInfo.java#L68-L85
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L281-L293
