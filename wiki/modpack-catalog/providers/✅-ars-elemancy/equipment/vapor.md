# Foco e família Vapor — Ars Elemancy 1.18.3

✅ **`ars_elemancy:vapor_focus`** · `ars_elemancy-1.21.1-1.18.3.jar` · SHA-1 `f7e01437c86fc74e2abb2ad93554dc20c30b214b` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

Descrição técnica própria. [Registro, hashes e reprodução](../EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Consumidores do host](../HOST-CONSUMERS.md) · [Família Vapor](../EQUIPMENT-CATALOG.md).

## O que o foco altera

`ModItems.<clinit>` @99 registra o foco de `ModRegistry`, Fire + Water na tag `curios:an_focus`. A identidade híbrida aceita cada uma dessas bases. Pilha única épica resistente ao fogo. A escola filtra as partes já escolhidas pelo caster. Os efeitos do foco acompanham a execução de Ars Nouveau.

- **Parte a parte**, `SpellStats$Builder.build` reúne os modificadores do caster, inclusive equipamentos e Curios. `ElemancyFocus.applyItemModifiers` @5–20 acrescenta `2 × vapor_focus_buff` por parte compatível, padrão +2 de amplificação. Uma parte de duas bases elegíveis recebe uma contribuição desta unidade. Dano, alcance, duração e geometria resultantes dependem do consumidor do glifo.
- **Custo da magia**, `Events.focusDiscount` @0–107 usa o primeiro foco das mãos ou o primeiro Curio elegível do jogador no servidor. Basta uma parte compatível. Se esse for o foco escolhido, pede `int(custoAtual − elemental_maj_focus_discount × Spell.getCost())` com truncamento para zero, padrão 0,25 em [0, 0,99]. Há consultas de prévia e de pagamento, com piso zero no resolver. Não promover cada consulta a gasto ou Mastery.
- **Ambiente**, `curioTick` @7–68 exige jogador no servidor, `regen_bonus` ativo por padrão e `tickCount % 20 == 0`. `applyEnvironmentalEffects` visita subescolas. A aplicação pode ser recusada ou substituída. A retirada interrompe a renovação sem apagar o tempo residual.

| Base | Pedido ambiental no portador | Outros consumidores condicionais |
| --- | --- | --- |
| Fire | Em chamas ou lava, Spell Damage 200 ticks, amplificador 1. | Teste de imunidade a fogo. A montaria candidata é Strider e o lobo pede 100 ticks de fogo. |
| Water | Em água, chuva ou coluna de bolhas, Mana Regen 120 ticks. Nadando, amplificador 1 e Dolphin’s Grace 200/1. Sem nadar, amplificador 0. | Com congelamento > 75%, dano de congelamento ×1,25 nos alvos elegíveis. Montaria Dolphin e lobo com Freezing 100/1. |

Os eventos de dano e de invocação seguem filtros independentes do tick. `DamageEvents` exige causador vivo e vítima jogador ou `EntityMageBase` para os multiplicadores ofensivos, com testes próprios para cada fonte. `SummonEvents` usa o dono nas rotas de lobo e pode substituir uma montaria uma vez, sem ordem garantida entre escolas. Consulte [os predicados e limites](../HOST-CONSUMERS.md) e [o reconhecimento por glifo, inclusive foco adicional](../MIXIN.md). Os alvos pertencem ao cast ou evento original. N/A para projétil, AOE, cooldown ou recurso próprio.

## Demais itens de Vapor

| Papel | Fichas individuais |
| --- | --- |
| Aquisição e acessório | [`vapor_essence`](essences/vapor-essence.md) · [`vapor_bangle`](bangles/vapor-bangle.md) |
| Leve | [`vapor_hood`](armor/vapor-hood.md) · [`vapor_tunic`](armor/vapor-tunic.md) · [`vapor_pants`](armor/vapor-pants.md) · [`vapor_shoes`](armor/vapor-shoes.md) |
| Média | [`vapor_hat`](armor/vapor-hat.md) · [`vapor_robes`](armor/vapor-robes.md) · [`vapor_leggings`](armor/vapor-leggings.md) · [`vapor_boots`](armor/vapor-boots.md) |
| Pesada | [`vapor_helmet`](armor/vapor-helmet.md) · [`vapor_chestplate`](armor/vapor-chestplate.md) · [`vapor_leggings_heavy`](armor/vapor-leggings-heavy.md) · [`vapor_boots_heavy`](armor/vapor-boots-heavy.md) |

[Slots e atributos](../CURIOS.md) · [Armaduras](../ARMOR.md) · [Braceletes](../BANGLES.md). Os itens têm contratos separados. Não atribuir a um foco o bônus da armadura ou a reação do bracelete.

### Fonte fixada complementar

[ModItems / foci](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/registry/ModItems.java#L24-L31) · [ModItems / bangles](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/registry/ModItems.java#L68-L75) · [ArmorSet / IDs](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/ArmorSet.java#L40-L72); [ModRegistry / escolas](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/registry/ModRegistry.java#L42-L54); [ElemancyFocus / amplify, ambiente e knockback](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/foci/ElemancyFocus.java#L34-L116); [ElemancyBangle / atributos e clima](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/bangles/ElemancyBangle.java#L30-L68); [ArmorSet / weaknessMap](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/ArmorSet.java#L20-L32); [LightArmorE](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/LightArmorE.java#L24-L43); [MediumArmorE](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/MediumArmorE.java#L23-L37); [HeavyArmorE](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/HeavyArmorE.java#L28-L42); [ElemancyArmor / mana](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/ElemancyArmor.java#L209-L212); [ConfigHandler](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/ConfigHandler.java#L26-L47).

## Obtenção de `ars_elemancy:vapor_focus`

| JSON em `data/ars_elemancy/recipe/` | Tipo | Reagente central | Pedestais | Source |
| --- | --- | --- | --- | ---: |
| `vapor_focus.json` | `ars_nouveau:enchanting_apparatus` | `ars_elemancy:vapor_essence` | `ars_elemental:fire_focus` + `ars_elemental:water_focus` | 0 |

A essência no centro e os dois focos dos pedestais dão uma unidade. O aparato não copia os componentes do reagente. [Máquina, geometria, custo e recarga de dados](../ACQUISITION.md).

## Integração e validação

O builder, o evento de custo e os testes do resolver permitem observar amplitude, preço e transmutação de efeitos em pontos distintos. Conservar o caster e a atribuição do dano inclusive com invocações. [Limites das três integrações](../INTEGRATION-RULES.md). O servidor resolve o estado. Na ausência do contrato, manter a integração desativada.

**Teste físico pendente.** Comparar uma parte compatível e uma externa, duas bases na mesma parte, foco secundário na mão e em Curios, antes e após a retirada no tick 20. Registrar a prévia, o débito final e os efeitos aceitos.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
