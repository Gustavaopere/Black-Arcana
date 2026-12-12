# Knowledge of the Ages

**Contrato técnico estático N2** · Apothic Enchanting **1.6.2** · ID `apothic_enchanting:knowledge_of_the_ages` · efeito `apothic_enchanting:drops_to_xp`.

Converte itens da coleção de drops de uma criatura em pedidos de orbes de experiência. O consumidor pertence ao provider. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md) · [Evidência reproduzível](../EXACT-1.6.2-N2-EVIDENCE.json)

## Registro e parâmetros

O [recurso exato][resource] corresponde byte a byte ao JSON do JAR `ApothicEnchanting-1.21.1-1.6.2.jar`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`. A [chave de registro][key] e o [bootstrap][bootstrap] pertencem à revisão oficial `00fbcf00a2f42701645daf8906e54f67ec65a5dc`.

| Parâmetro publicado | Valor |
|---|---|
| Nível máximo do JSON | 3 |
| Itens suportados | `#minecraft:enchantable/sharp_weapon` |
| Itens primários para encantamento | `#minecraft:enchantable/sword` |
| Slot declarado | `mainhand` |
| Efeito por unidade de item | Adição linear `q(L)=25+25(L−1)=25L` XP |
| Peso | 2 |
| Potência mínima de encantamento | `55+45(L−1)`, valores 55, 100 e 145 |
| Potência máxima | 200 |
| `anvil_cost` | 10 |

O recurso não declara condição adicional no efeito nem exclusividade. A [tag publicada][tags] inclui o encantamento em `minecraft:non_treasure`. Potências e `anvil_cost` são parâmetros de obtenção/aplicação, sem débito de XP por conversão. Configuração e datapacks podem alterar o perfil efetivo de encantamento, incluindo [níveis e funções de potência][config].

## Gatilho, destinatários e liquidação

`ApothEnchEvents.dropsLowest(LivingDropsEvent)` roda com prioridade `LOWEST`. Exige vítima diferente de `Player`, causador lógico `DamageSource.getEntity()` do tipo `Player` e mundo do jogador no servidor. Lê a arma atual com `getWeaponItem()` no callback e acumula os efeitos `DROPS_TO_XP` de seus encantamentos usando `modifyItemFilteredCount`. O valor precisa ser positivo. Não exige que a entidade direta do dano seja o jogador. [Gates e consumidor][consumer]

Para cada `ItemEntity` da coleção do evento, preserva a stack se ela pertencer a `#apothic_enchanting:cannot_be_converted_to_xp`. Nos demais casos soma `count × q` e remove a entrada inteira da coleção. A unidade é cada item da stack, sem consultar raridade, valor de venda ou XP original da vítima. No JSON padrão, níveis 1–3 fornecem **25, 50 e 75 XP por item**. Uma stack de 4 itens elegíveis no nível 2 contribui 200 XP.

O acumulador é `int`, com conversão de `float` para `int` a cada soma composta. O padrão usa valores inteiros. Um datapack com frações segue esse arredondamento por entrada. O método divide o total com `ExperienceOrb.getExperienceValue` e solicita orbes nas coordenadas da vítima. Ignora o retorno de `addFreshEntity`. A retirada do loot antecede os pedidos de spawn, sem rollback local se outro sistema recusar a inserção. O handler não substitui a experiência normal em outro evento nem reserva os orbes exclusivamente ao causador. [Conversão e orbes][consumer] · [tag de exclusão][exclusion]

## Custos, limites e integração

O custo operacional é o loot elegível removido. O handler não causa dano, não cobra mana ou durabilidade e não define cooldown, raio de busca ou projétil próprio. O evento existente fornece vítima, fonte e drops. Modificações anteriores da coleção, inclusive rolagens extras de loot, podem participar da conversão. A ordenação com outros listeners de mesma prioridade continua dependente do host.

Apothic Enchanting mantém a conversão e o estado da arma. RPG Skill Tree pode usar os parâmetros para planejar progressão. Black Arcana mantém sua própria causalidade e liquidação de Mastery. Uma integração precisa correlacionar o drop removido ao resultado aceito e evitar gerar XP ou recompensas adicionais para o mesmo fato. A declaração do efeito e os parâmetros de dados não certificam um adapter mutador por jogador.

## Validação

Leitura do source fixado, comparação byte a byte do JSON empacotado e inspeção transitória de `ApothEnchEvents.class`. Localizadores do JAR em `dropsLowest`: arma em `@41`, iteração em `@64`, exclusão em `@118–121`, conversão inteira em `@146`, remoção em `@151` e pedido de orbe em `@216`. O callback `lambda$dropsLowest$2` consulta o componente em `@9` e aplica `modifyItemFilteredCount` em `@23`. Isso verifica este recorte, sem afirmar reprodução integral do build.

`physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. QA do pack deve cobrir vítima jogador, dano indireto, troca de arma, tag de exclusão, loot extra, spawn recusado e concorrência de listeners. [Limites comuns](../EXACT-1.6.2-N2-SCOPE.md)

[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/knowledge_of_the_ages.json#L1-L36
[key]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L353-L377
[bootstrap]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/ApothEnchantmentProvider.java#L254-L266
[tags]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/EnchTagsProvider.java#L28-L47
[config]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/EnchantmentInfo.java#L68-L85
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L143-L171
[exclusion]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L541-L544
