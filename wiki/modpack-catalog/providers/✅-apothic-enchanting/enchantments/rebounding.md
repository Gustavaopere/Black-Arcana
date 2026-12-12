# Rebounding

**Apothic Enchanting 1.6.2** · `apothic_enchanting:rebounding` · `STATIC_TECHNICAL_CATALOG_ONLY`

O recurso aciona `ReboundingEffect` em `minecraft:post_attack`, com portador `victim` e entidade afetada `attacker`. O efeito calcula um impulso a partir da posição da entidade afetada e da origem recebida do dispatch. A origem é parte necessária desse contrato. [Recurso imutável][json] · [Fórmula do consumidor][consumer].

## Equipamento e parâmetros

| Campo do recurso | Valor padrão |
|---|---|
| Itens suportados | união NeoForge de `#minecraft:enchantable/chest_armor` e `#minecraft:enchantable/leg_armor` |
| Slots ativos | `armor` |
| Nível máximo | 3 |
| Peso | 2 |
| Custo mínimo de seleção | `22 + 18(L−1)` |
| Custo máximo de seleção | 200 |
| `anvil_cost` | 5 |
| Parâmetro `range` | 4 |
| Força horizontal | `2L` |
| Força vertical | `3L` |

`apply(ServerLevel,int,EnchantedItemInUse,Entity,Vec3)` compara **`entity.distanceToSqr(origin) <= 4`**. O limiar corresponde a distância euclidiana de até 2 blocos. Com `Δ = entity.position − origin`, o vetor passado a `Entity.push` é `(Δx × 2L, Δy × 3L, Δz × 2L)`. O delta conserva sua magnitude. O deslocamento vertical depende do sinal de Δy e fica zero quando as duas alturas coincidem. A definição não declara condição aleatória, dano, teleporte, custo de mana ou cooldown local.

## Origem, targeting e limite demonstrado

O dispatch de `Enchantment.doPostAttack` no host mapeado local 1.21.1/NeoForge 21.1.248 resolve `ATTACKER` por `DamageSource.getEntity()`. O mesmo objeto afetado é encaminhado como alvo e fornece `entity.position()` como origem. Nesse caminho observado, Δ é zero e a chamada do efeito solicita push `(0,0,0)`. O comportamento de lançamento anunciado pelo nome não é presumido no N2. O contrato fecha a identidade, o payload e o cálculo executado para a origem fornecida. O resultado físico do dispatch transformado do pack continua em QA.

O consumidor recebe `Entity`, com ausência de um filtro adicional de espécie ou de uma busca de área dentro do próprio `ReboundingEffect`. O limite espacial é o teste de distância à origem. O item encantado e seus slots são selecionados pelo pipeline nativo. `Entity.push` altera o movimento por chamada do host. Colisão e deslocamento aceitos dependem da entidade e do contexto efetivo.

## Custos, integração e validação

Os campos de seleção e bigorna pertencem à aquisição do encantamento. O efeito não declara desgaste extra por aplicação. O contrato pertence ao Apothic Enchanting e ao pipeline nativo de encantamentos. Black Arcana não deve reaplicar o efeito, cobrar recursos paralelos ou atribuir Mastery por cada callback. RPG Skill Tree e Enshrouded podem consultar os parâmetros documentados, com mutação e autoria condicionadas a um contrato próprio. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. O N2 fecha o recorte estático descrito. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md) · [Evidência reproduzível](../EXACT-1.6.2-N2-EVIDENCE.json).

O JAR publicado `ApothicEnchanting-1.21.1-1.6.2.jar`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`, contém o JSON byte-idêntico ao generated resource do release pin `00fbcf00a2f42701645daf8906e54f67ec65a5dc`, com SHA-256 `7a1f1a9ec00bf4aad97ae3eef54dc6d9ac8fd5294a55098efbb4775d3b0cd5a2`. No `ReboundingEffect.apply` compilado, distância e cálculo de range aparecem em `@4–12`, comparação em `@18–19`, forças em `@76/93/110` e push em `@117`. No host mapeado local, `Enchantment.doPostAttack` resolve atacante em `@64` e encaminha a posição do mesmo local afetado em `@97/99/101–104`. Esses anchors delimitam a interpretação da origem e não afirmam compatibilidade integral do pack. QA pendente cobre callback real, origem efetiva, múltiplos slots, impulso aceito e mudanças por datapack.

[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/rebounding.json#L1-L48
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/entity_effects/ReboundingEffect.java#L13-L31
