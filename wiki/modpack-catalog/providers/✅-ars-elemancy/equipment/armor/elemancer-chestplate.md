# Elemancer · chestplate — Ars Elemancy 1.18.3

✅ **`ars_elemancy:elemancer_chestplate`** · `ars_elemancy-1.21.1-1.18.3.jar` · SHA-1 `f7e01437c86fc74e2abb2ad93554dc20c30b214b` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

Descrição técnica própria. [Registro, hashes e reprodução](../../EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Consumidores do host](../../HOST-CONSUMERS.md) · [Família Elemancer](../../EQUIPMENT-CATALOG.md).

A [ficha da família](../elemancer.md) relaciona os demais itens. Escolas da família em `SpellSchools.ELEMENTAL` (Air + Earth + Fire + Water).

## Peça pesada de torso

`ModItems.<clinit>` @564 cria `ArmorSet$Heavy`, que registra este item @47. O material `ars_elemancy:heavy_elemental` fornece **10 de proteção, 4 de tenacidade, 0,05 de resistência a empurrão e encantabilidade 30**. Durabilidade base `16 × 50 = 800` com desgaste condicionado a `UNBREAKING`. O ingrediente de reparo do material é vazio. A rotina do inventário e as perks são separadas.

### Equipar e conjurar

- `HeavyArmorE.getDefaultAttributeModifiers` parte de `ElemancyArmor` no grupo do slot `chestplate`. A comparação de identidade Elemental toma o retorno direto, sem percorrer fraquezas. Defesa líquida nominal desta peça em `ADD_VALUE` — **Elemental +75**. Poder +0,5 para Elemental. Defesa é entrada no cálculo do host, sem equivalência linear com dano. [Mapas e consumidores](../../HOST-CONSUMERS.md).
- A lista padrão substitui os bônus do pai de mesmo ID por **+100 de mana máxima e +4 no atributo de regeneração**. Os campos `armorMaxMana` (0–10 000) e `armorManaRegen` (0–100) são configuráveis. Componentes personalizados e eventos podem mudar a lista. Retirar a peça remove a contribuição do slot, sem segundo crédito.
- `ElemancyArmor.getManaDiscount` @2–8 pede `ceil(0,2 × soma dos getCastingCost elegíveis)` por peça. Uma ocorrência de custo 11 dá desconto 3. `IElementalArmor.applyItemModifiers` @1–22 soma 0,5 de amplificação por parte compatível. O resolver mantém a autoridade sobre custo e piso final. [Fluxo, tier e persistência](../../ARMOR.md).
- `DamageEventHandler.elementalDamageReduction` conta a peça uma vez havendo correspondência com a fonte. Ela contribui 1,5 antes de arredondar para baixo a soma dos pesos. Quatro correspondências desse peso dão P=6 antes dos bônus e fator 0,4 no ramo de mitigação com piso 0,1, dano original > 0,1 e sem bypass de encantamentos. Os efeitos da escola, mana, cura e os ajustes adicionais seguem os filtros do [conjunto](../../HOST-CONSUMERS.md). A vítima é o portador. Sem cast ativo, alvo secundário, AOE, projétil ou recarga da peça.

### Progressão

`ARMOR_PERKS` inicia com tier 0 e zero perks na pilha padrão. `getMinTier()` devolve 2 e o tooltip indica 5. `ArsNouveauRegistry.addPerkSlots` registra a grade **1/2/3** para os tiers 0–3 na modlist e **3/4/5** se `allthearcanistgear` estiver presente. `AlterationTile` verifica o próximo slot, limite de três e compatibilidade. O componente da pilha armazena as escolhas após remoção da mesa. Não converter slots em nós da árvore RPG.

## Obtenção de `ars_elemancy:elemancer_chestplate`

| JSON em `data/ars_elemancy/recipe/` | Tipo | Reagente central | Pedestais | Source |
| --- | --- | --- | --- | ---: |
| `elemancer_chestplate_1.json` | `sauce:armor_upgrade` | `ars_elemancy:tempest_chestplate` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:lava_chestplate` | 7000 |
| `elemancer_chestplate_2.json` | `sauce:armor_upgrade` | `ars_elemancy:lava_chestplate` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:tempest_chestplate` | 7000 |
| `elemancer_chestplate_3.json` | `sauce:armor_upgrade` | `ars_elemancy:cinder_chestplate` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:mire_chestplate` | 7000 |
| `elemancer_chestplate_4.json` | `sauce:armor_upgrade` | `ars_elemancy:mire_chestplate` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:cinder_chestplate` | 7000 |
| `elemancer_chestplate_5.json` | `sauce:armor_upgrade` | `ars_elemancy:silt_chestplate` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:vapor_chestplate` | 7000 |
| `elemancer_chestplate_6.json` | `sauce:armor_upgrade` | `ars_elemancy:vapor_chestplate` | `ars_elemental:mark_of_mastery` + 2 × `ars_elemancy:elemancer_essence` + `ars_elemancy:silt_chestplate` | 7000 |

O catalisador precisa apresentar tier 2. A montagem preserva seu patch e reinicia o dano, sem promoção explícita de tier. [Máquina, geometria, custo e recarga de dados](../../ACQUISITION.md).

## Integração e validação

Para estudar defesa, custo e potência, distinguir a lista de atributos, o arredondamento por peça e o evento do conjunto. Evitar somar o modificador substituído ou premiar absorção e dano como dois casts. [Limites das três integrações](../../INTEGRATION-RULES.md). O servidor resolve o estado. Na ausência do contrato, manter a integração desativada.

**Teste físico pendente.** Comparar torso isolado e conjunto completo, fonte compatível e bypass, custo fracionário, tier antes e depois do upgrade, troca e relog. Conferir atributos pelo par ID e slot.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
