# Berserker's Fury

**Dossiê técnico estático — 11/12/2026.** `technical_perk_dossier: 1`; taxonomia `enchantment`; escopo **N2 de identidade e mecânica delimitadas abaixo**. Mutação por perk `NOT_VERIFIED / CONDITIONED`; QA físico `NOT_TESTED`. **+0 spells e +0 novas identidades**: detalha encantamento já pertencente ao inventário do provider.

## Identidade, versão e dados padrão

Provider **Apothic Enchanting**, `mod_id=apothic_enchanting`; registry **`apothic_enchanting:berserkers_fury`**, nome de exibição separado do ID. JAR **`ApothicEnchanting-1.21.1-1.6.2.jar`**, versão 1.6.2/MC 1.21.1/NeoForge; inventário histórico e publicação com SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, SHA-256 **`652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6`**, 5.415.666 bytes, CurseForge **1063926/8797650**. Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`**. Registro/chave em `dev.shadowsoffire.apothic_enchanting.Ench.Enchantments`; efeito **`apothic_enchanting:berserking`**. [Chaves][keys], [recurso exato][resource].

O recurso `data/apothic_enchanting/enchantment/berserkers_fury.json` tem SHA-256 **`1027fd9ab3585f43d7d448dcbfd4a3d72acd9ebc2427abec824efb4e49676dd6`** e bytes iguais entre o JAR consultado e o resource gerado do pin. As âncoras de bytecode abaixo foram conferidas no JAR; não equivalem a executar o modpack ou provar reprodutibilidade integral do build. [Escopo comum](../EXACT-1.6.2-N2-SCOPE.md) · [manifesto de evidência](../EXACT-1.6.2-N2-EVIDENCE.json). Prosa é factual/parafraseada; não importa código, assets ou traduções upstream.

| Campo do JSON padrão | Valor |
|---|---|
| Nível máximo / peso | 3 / 1 |
| Custo mínimo de seleção no nível L | 50+40×(L−1) |
| Custo máximo de seleção | 200+0×(L−1) |
| Anvil cost | 10 |
| Itens suportados / slots declarados | `#minecraft:enchantable/chest_armor` / `chest` |

Esses custos são metadados de enchanting/anvil, **não mana, dano, cooldown ou débito por proc**. Tags/JSONs e limites efetivos carregados podem mudar por datapack/config; nível máximo padrão não prova um cap universal dos comandos/modifiers. O resource do provider inclui este ID em `minecraft:non_treasure`; isso não garante uma rota Survival nem a rolagem final de um item. [Dados][resource], [tag][non-treasure].

## Admissão, custo e resultado

`ApothEnchEvents#livingHurt(LivingDamageEvent.Post)` é listener de prioridade implícita NORMAL e chama `enchantments.components.BerserkingComponent#attemptToGoBerserk`. É **a vítima** que consulta seu equipamento: exige DamageSource.getEntity não nulo e ausência do cooldown do **tipo de component** BERSERKING. Não exige que o causador seja Player/Living nem um ataque melee. Não há teste local de HP baixo, aleatoriedade de proc ou guarda explícita de cliente; cria damageContext com cast para ServerLevel, conforme o evento servidor esperado. [Evento][event], [handler][berserk].

`ApothEnchantmentHelper#getHighestEquippedLevel` percorre equipamentos, escolhe a entrada de **maior nível que contém o component**, sem somar níveis; empate preserva a primeira encontrada. O JSON padrão só declara chest/chest_armor, mas o consumidor reconhece component, não compara o registry ID. O encantamento consta também de **minecraft:curse**. Maldição do provider não é Black Arcana Corruption. [Seleção][highest], [curse][curse].

Ordem real: processa hp_cost a partir de 0; **zera invulnerableTime**, pede `target.hurt(corrupted,hpCost)` e ignora seu booleano; só então solicita os três buffs e grava o cooldown. Não verifica sobrevivência, retorno de addEffect ou sucesso do custo antes dos buffs. A source de custo é **`apothic_enchanting:corrupted`**, criada sem causador; o handler não satisfaz de novo seu gate de causador por esse dano próprio. O resource de dano declara exhaustion .1/scaling never e tags bypasses_armor/bypasses_effects; isso não certifica bypass de todo outro mecanismo do pack. [Handler][berserk], [damage type][damage], [armor][bypass-armor], [effects][bypass-effects].

| L padrão | Custo solicitado de HP | Resistance / Strength / Speed | Duração de cada buff | Cooldown |
|---|---|---|---|---|
| 1 |2.5| amplifier 0 (nível I) |500 ticks=25s nominais |900 ticks=45s nominais |
| 2 |6.25| amplifier 1 (nível II) |500 ticks |900 ticks |
| 3 |15.625| amplifier 2 (nível III) |500 ticks |900 ticks |

hp_cost é **float(2.5^L)**: `ExponentialLevelBasedValue#calculate` avalia Math.pow(base,exponent.calculate(L)); exponent omitido usa valor linear por nível. Não é2.5×L nem percentual de max HP. `VariableMobEffect#createEffectInstance` trunca duração e amplifier para int; o default pede amplifier=L−1, ambientfalse, visibletrue, showIcon=visible. Efeitos/merge/dano final continuam host-owned; não converter custo pedido em perda garantida de HP. [Exponencial][exponential], [instância][variable], [dados][resource].

Cooldown usa NBT da própria vítima, chave `apothic_enchanting.cooldown.`+ID do component (`apothic_enchanting:berserking`), e compara deadline>level.gameTime. `startCooldown` grava gameTime+int 900 **após** custo/buffs. Não é cooldown por stack, por cast ou CDR Iron's. Troca de peitoral não apaga explicitamente a chave; save/logout/dimension change efetivos exigem QA. [Tracker][cooldown].

## Parâmetros, integração e causalidade

| Eixo | Contrato estático e limite |
|---|---|
| Alvo / alcance / geometria | Self=vítima do Post já ocorrido; sem raycast, LOS, raio, projétil ou busca de aliados. Range de aquisição/impacto **N/A neste proc**. |
| Escala / caps | Component contém listas condicionais de hp_cost/mob_effects/cooldown; defaults acima. Não há clamp próprio de custo, quantidade de buffs ou nível no handler. |
| Recurso / efeitos | HP via corrupted; buffs nativos e cooldown por entidade. Sem mana, cast time, summon, terreno ou loot próprios. |
| Possibilidade de perk | **B / evento e data component nativos identificados**; getters/processadores não são setter seguro por jogador. Alterar resource global não é perk isolada. Mutação adapter **CONDITIONED**. |
| Deduplicação | Post recebido→custo nativo→pedidos de buffs→deadline. Não premiar cada buff/custo como novo cast ou reexecutar o handler Black Arcana. |

Assinatura ocupada: auto-buff reativo ao sofrer dano com custo exponencial de HP e cooldown compartilhado pelo component. Variação de nome/VFX não cria magia original. Apothic/host possuem dano, efeitos e tracker; RPG mantém progressão contratada, Black Arcana seus custos/estados/mundo próprios.

## Validação N2 e QA delimitada

JSON exato conferido e métodos do JAR: attemptToGoBerserk **@29 isOnCooldown, @39 maior nível, @82 damageContext, @104 invulnerableTime=0, @120 hurt, @160 startCooldown**; VariableMobEffect#createEffectInstance **@7/@19 processadores, @64 constructor**; Exponential#calculate **@16 Math.pow**. [Âncoras/artefato](../EXACT-1.6.2-N2-EVIDENCE.json). N2 cobre essa cadeia estática. QA físico permanece separado: atacante nulo/projétil, HP abaixo do custo, absorption/imunidades, morte no custo, buff negado/merge, empate de equipamentos, cooldown na troca/save/reload e ordem com outros procs. Nenhuma perk mutadora ou PASS Survival é inferido.

[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L352-L365
[effects]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L261-L315
[non-treasure]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L1-L23
[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/berserkers_fury.json#L1-L109
[event]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L295-L298
[berserk]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/components/BerserkingComponent.java#L28-L60
[variable]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/components/BerserkingComponent.java#L65-L80
[highest]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/ApothEnchantmentHelper.java#L190-L217
[cooldown]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/util/MiscUtil.java#L85-L98
[exponential]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/values/ExponentialLevelBasedValue.java#L12-L25
[curse]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/curse.json#L1-L6
[damage]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/damage_type/corrupted.json#L1-L5
[bypass-armor]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/minecraft/tags/damage_type/bypasses_armor.json#L1-L6
[bypass-effects]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/minecraft/tags/damage_type/bypasses_effects.json#L1-L6
