# Foco e família Silt — Ars Elemancy 1.18.3

✅ **`ars_elemancy:silt_focus`** · `ars_elemancy-1.21.1-1.18.3.jar` · SHA-1 `f7e01437c86fc74e2abb2ad93554dc20c30b214b` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

Descrição técnica própria. [Registro, hashes e reprodução](../EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Consumidores do host](../HOST-CONSUMERS.md) · [Família Silt](../EQUIPMENT-CATALOG.md).

## O que o foco altera

`ModItems.<clinit>` @35 registra o foco de `ModRegistry`, Air + Earth na tag `curios:an_focus`. A identidade híbrida aceita cada uma dessas bases. Pilha única épica resistente ao fogo. A escola filtra as partes já escolhidas pelo caster. Os efeitos do foco acompanham a execução de Ars Nouveau.

- **Parte a parte**, `SpellStats$Builder.build` reúne os modificadores do caster, inclusive equipamentos e Curios. `ElemancyFocus.applyItemModifiers` @5–20 acrescenta `2 × silt_focus_buff` por parte compatível, padrão +2 de amplificação. Uma parte de duas bases elegíveis recebe uma contribuição desta unidade. Dano, alcance, duração e geometria resultantes dependem do consumidor do glifo.
- **Custo da magia**, `Events.focusDiscount` @0–107 usa o primeiro foco das mãos ou o primeiro Curio elegível do jogador no servidor. Basta uma parte compatível. Se esse for o foco escolhido, pede `int(custoAtual − elemental_maj_focus_discount × Spell.getCost())` com truncamento para zero, padrão 0,25 em [0, 0,99]. Há consultas de prévia e de pagamento, com piso zero no resolver. Não promover cada consulta a gasto ou Mastery.
- **Ambiente**, `curioTick` @7–68 exige jogador no servidor, `regen_bonus` ativo por padrão e `tickCount % 20 == 0`. `applyEnvironmentalEffects` visita subescolas. A aplicação pode ser recusada ou substituída. A retirada interrompe a renovação sem apagar o tempo residual.

| Base | Pedido ambiental no portador | Outros consumidores condicionais |
| --- | --- | --- |
| Air | Sob Shocked, solicita Mana Regen e Spell Damage por 60 ticks, amplificador 1. Sem Shocked, Y > 200 dá Mana Regen por 120 ticks, amplificador 0. | Queda com Levitation ×1,25 nos alvos elegíveis, teste de imunidade a queda, colisão com parede ×0,2 e lobo com Shocked 100/1. |
| Earth | Y < 0 solicita Mana Regen 120 ticks, amplificador 0. O atributo de resistência a empurrão +0,2 vem do slot independentemente da altitude. | Cura do jogador ×1,5 com veto posterior por Frozen. Montaria Camel e lobo com veneno 100/0. |

Os eventos de dano e de invocação seguem filtros independentes do tick. `DamageEvents` exige causador vivo e vítima jogador ou `EntityMageBase` para os multiplicadores ofensivos, com testes próprios para cada fonte. `SummonEvents` usa o dono nas rotas de lobo e pode substituir uma montaria uma vez, sem ordem garantida entre escolas. Consulte [os predicados e limites](../HOST-CONSUMERS.md) e [o reconhecimento por glifo, inclusive foco adicional](../MIXIN.md). Os alvos pertencem ao cast ou evento original. N/A para projétil, AOE, cooldown ou recurso próprio.

## Demais itens de Silt

| Papel | Fichas individuais |
| --- | --- |
| Aquisição e acessório | [`silt_essence`](essences/silt-essence.md) · [`silt_bangle`](bangles/silt-bangle.md) |
| Leve | [`silt_hood`](armor/silt-hood.md) · [`silt_tunic`](armor/silt-tunic.md) · [`silt_pants`](armor/silt-pants.md) · [`silt_shoes`](armor/silt-shoes.md) |
| Média | [`silt_hat`](armor/silt-hat.md) · [`silt_robes`](armor/silt-robes.md) · [`silt_leggings`](armor/silt-leggings.md) · [`silt_boots`](armor/silt-boots.md) |
| Pesada | [`silt_helmet`](armor/silt-helmet.md) · [`silt_chestplate`](armor/silt-chestplate.md) · [`silt_leggings_heavy`](armor/silt-leggings-heavy.md) · [`silt_boots_heavy`](armor/silt-boots-heavy.md) |

[Slots e atributos](../CURIOS.md) · [Armaduras](../ARMOR.md) · [Braceletes](../BANGLES.md). Os itens têm contratos separados. Não atribuir a um foco o bônus da armadura ou a reação do bracelete.

### Fonte fixada complementar

[ModItems / foci](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/registry/ModItems.java#L24-L31) · [ModItems / bangles](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/registry/ModItems.java#L68-L75) · [ArmorSet / IDs](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/ArmorSet.java#L40-L72); [ModRegistry / escolas](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/registry/ModRegistry.java#L42-L54); [ElemancyFocus / amplify, ambiente e knockback](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/foci/ElemancyFocus.java#L34-L116); [ElemancyBangle / atributos e clima](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/bangles/ElemancyBangle.java#L30-L68); [ArmorSet / weaknessMap](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/ArmorSet.java#L20-L32); [LightArmorE](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/LightArmorE.java#L24-L43); [MediumArmorE](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/MediumArmorE.java#L23-L37); [HeavyArmorE](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/HeavyArmorE.java#L28-L42); [ElemancyArmor / mana](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/common/items/armor/ElemancyArmor.java#L209-L212); [ConfigHandler](https://github.com/Lyrellion/Ars-Elemancy/blob/dfb18286106aca1ca39a9b0053d64a1ef5041751/src/main/java/lyrellion/ars_elemancy/ConfigHandler.java#L26-L47).

## Obtenção de `ars_elemancy:silt_focus`

| JSON em `data/ars_elemancy/recipe/` | Tipo | Reagente central | Pedestais | Source |
| --- | --- | --- | --- | ---: |
| `silt_focus.json` | `ars_nouveau:enchanting_apparatus` | `ars_elemancy:silt_essence` | `ars_elemental:earth_focus` + `ars_elemental:air_focus` | 0 |

A essência no centro e os dois focos dos pedestais dão uma unidade. O aparato não copia os componentes do reagente. [Máquina, geometria, custo e recarga de dados](../ACQUISITION.md).

## Integração e validação

O builder, o evento de custo e os testes do resolver permitem observar amplitude, preço e transmutação de efeitos em pontos distintos. Conservar o caster e a atribuição do dano inclusive com invocações. [Limites das três integrações](../INTEGRATION-RULES.md). O servidor resolve o estado. Na ausência do contrato, manter a integração desativada.

**Teste físico pendente.** Comparar uma parte compatível e uma externa, duas bases na mesma parte, foco secundário na mão e em Curios, antes e após a retirada no tick 20. Registrar a prévia, o débito final e os efeitos aceitos.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
