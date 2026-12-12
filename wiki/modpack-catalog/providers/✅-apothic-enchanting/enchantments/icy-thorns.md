# Icy Thorns

**Apothic Enchanting 1.6.2** · `apothic_enchanting:icy_thorns` · `STATIC_TECHNICAL_CATALOG_ONLY`

O recurso do encantamento acrescenta um efeito de Slowness ao atacante lógico quando o portador encantado recebe o callback de pós-ataque. O alvo do status vem de `DamageSource.getEntity()` no dispatch nativo. O efeito `ApplyMobEffect` requer que esse alvo seja `LivingEntity`. A definição não exige um ataque corpo a corpo nem declara um limite espacial próprio. [Definição imutável][json] · [Bootstrap do recurso][bootstrap].

## Equipamento e parâmetros

| Campo do recurso | Valor padrão |
|---|---|
| Itens suportados | `#minecraft:enchantable/chest_armor` |
| Slot ativo | `chest` |
| Nível máximo | 3 |
| Peso | 2 |
| Custo mínimo de seleção | `35 + 20(L−1)` |
| Custo máximo de seleção | 200 |
| `anvil_cost` | 5 |
| Exclusividade | `minecraft:thorns` |

O entry de `minecraft:post_attack` usa `enchanted=victim` e `affected=attacker`. Sua condição `minecraft:random_chance` recebe `c(L)=0.5 + 0.5(L−1)=0.5L`. No predicado nativo consultado, o teste é `random.nextFloat() < c`. Os níveis declarados 1, 2 e 3 fornecem 0.5, 1 e 1.5. Os dois últimos passam pelo teste quando o RNG retorna seu intervalo normal `[0,1)`. A condição não consome o nível do encanto nem declara cooldown ou trava por cast.

O payload usa `minecraft:apply_mob_effect` com `minecraft:slowness`, duração mínima 10, máxima 20, amplificador mínimo 0 e máximo `clamp(2L,1,4)`. No host mapeado 1.21.1/NeoForge 21.1.248 consultado, `ApplyMobEffect.apply` usa o RNG do atacante afetado e solicita duração `round(randomBetween(10,20) × 20)` ticks. O amplificador é `max(0,round(randomBetween(0,clamp(2L,1,4))))`. Isso admite amplificadores de 0 a 2 no nível 1 e de 0 a 4 nos níveis 2 e 3. O sorteio passa por float e arredondamento, sem uma distribuição uniforme de inteiros garantida. Esses valores são pedidos de aplicação, sujeitos a imunidade, merge e remoção do status pelo host.

## Custos, alvos e integração

O callback solicita somente o status. A definição não acrescenta dano, projétil, cura ou débito de mana. Os campos de custo pertencem à seleção/aplicação do encantamento e à bigorna. O JSON não declara desgaste adicional por proc. Desgaste normal da armadura e custos efetivos de aquisição permanecem no fluxo do host.

O contrato pertence ao Apothic Enchanting e ao pipeline nativo de encantamentos. Black Arcana não deve reaplicar o efeito, cobrar recursos paralelos ou atribuir Mastery por cada callback. RPG Skill Tree e Enshrouded podem consultar os parâmetros documentados, com mutação e autoria condicionadas a um contrato próprio. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. O N2 fecha o recorte estático descrito. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md) · [Evidência reproduzível](../EXACT-1.6.2-N2-EVIDENCE.json).

## Validação delimitada

O JAR publicado `ApothicEnchanting-1.21.1-1.6.2.jar`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`, contém um JSON byte-idêntico ao generated resource do pin `00fbcf00a2f42701645daf8906e54f67ec65a5dc`. O SHA-256 do recurso é `36a256804bb7af02cdd7e49d33e07ea00666eca8fe42a36dba15628162df44ee`. O efeito é declarativo e usa o consumidor vanilla. No host mapeado local, os anchors de `ApplyMobEffect.apply` são randomBetween em `@65/99`, fator de ticks em `@68`, round em `@71/102` e addEffect em `@131`. O predicado de chance usa nextFloat em `@15`. Esse contexto de host não promove QA do pack ou paridade integral dos transformadores de runtime. QA pendente cobre fonte direta versus lógica, status já presente, RNG, exclusividade e datapack efetivo.

[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/icy_thorns.json#L1-L57
[bootstrap]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/ApothEnchantmentProvider.java#L294-L313
