# Ars Elemancy 1.18.3 — Armaduras, atributos e progressão

[Prova binária](EXACT-BINARY-EQUIPMENT-1.18.3.md) · [Fichas](equipment/INDEX.md) · [Famílias](EQUIPMENT-CATALOG.md). Os offsets são locais a cada método antes de transformações de runtime. `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION`.

## Defesa de base e durabilidade das 84 peças

As sete famílias têm três pesos e quatro peças. A ordem dos vetores abaixo é capacete, peitoral, calças e botas. `ElemancyArmor$1` relaciona a escola e o peso ao material. A chave usa o ID de escola, com sufixo `_light`, vazio ou `_heavy`. Para Elemancer o ID de escola é `elemental`. `schoolToMaterial` @0–15 admite `MaterialRegistry.MEDIUM` como fallback. Os materiais próprios são `ars_elemancy:<peso>_<escola>`. A camada gráfica pode ter outro nome. `AAMaterials.java` L23–46 e L69–109 define a proteção, os parâmetros por material e `Ingredient.EMPTY` para o ingrediente de reparo.

| Peso | Proteção | Durabilidade | Encantabilidade | Tenacidade por peça | Resistência a empurrão por peça |
|---|---|---|---|---|---|
| `light` | 2 / 6 / 5 / 2 | 330 / 480 / 450 / 390 | 50 | 1 | 0 |
| `medium` | 3 / 8 / 6 / 3 | 385 / 560 / 525 / 455 | 40 | 2 | 0,025 para Cinder, Tempest e Vapor. 0,05 nas demais |
| `heavy` | 4 / 10 / 7 / 4 | 550 / 800 / 750 / 650 | 30 | 4 | 0,05 para Cinder, Tempest, Vapor e Elemancer. 0,1 nas demais |

`LightArmorE` e `HeavyArmorE` @17–22 e `MediumArmorE` @12–17 dos construtores passam 30, 50 e 35 respectivamente a `Type.getDurability`. A base vanilla em `ArmorItem$Type.<clinit>` @10/30/50/70 é 11/16/15/13, multiplicada @5. O construtor dos modificadores de `ArmorItem` agrega defesa @76, tenacidade @101 e, quando positiva, resistência a empurrão @148. `AnimatedMagicArmor.isDamageable` @0–15 também consulta `DataComponentRegistry.UNBREAKING`, que pode desabilitar o desgaste.

## Modificadores nativos por slot

No NeoForge, `IItemStackExtension.getAttributeModifiers` @6–46 prioriza uma lista não vazia em `DataComponents.ATTRIBUTE_MODIFIERS`. Com a lista vazia, consulta os padrões do item. @57 passa o resultado por `CommonHooks.computeModifiedAttributes` @0–24 e `ItemAttributeModifierEvent`. As contas abaixo descrevem a lista padrão antes de outros listeners, limites do atributo e efeitos externos.

- `AnimatedMagicArmor.getDefaultAttributeModifiers` @2–79 parte do item base e aplica perks com `slot.value`. Havendo holder, acrescenta `30 × (tier + 1)` a `MAX_MANA` @132 e `tier + 1` a `MANA_REGEN_BONUS` @182. `ElemancyArmor.getDefaultAttributeModifiers` @2 chama o pai e @56/110 grava os **mesmos pares de atributo e ID** com operação `ADD_VALUE` e `EquipmentSlotGroup.bySlot`. Os IDs são `ars_nouveau:max_mana_armor_<tipo>` e `ars_nouveau:mana_regen_armor_<tipo>`, com `<tipo>` dado por `ArmorItem.Type.getName()`.
- `ItemAttributeModifiers.withModifierAdded` @49–70 descarta a entrada anterior quando `Entry.matches` @0–29 reconhece o atributo e o ID, depois acrescenta a nova @73–85. Portanto prevalecem `armorMaxMana` e `armorManaRegen` de `ConfigHandler$Common.<init>` @187–216. Os padrões são **+100 e +4 por peça**, faixas 0–10 000 e 0–100. Quatro tipos distintos oferecem +400 e +16 antes de ajustes. O bônus do pai por tier já foi substituído.
- `ManaUtil.calcMaxMana` @92–169 lê o atributo e @171–219 passa por `MaxManaCalcEvent` e pela reserva. `ManaUtil$Mana.getRealMax` @0–14 calcula `(int)(max × (1 − reserve))`. `ManaUtil.getManaRegen` @84–188 consulta o atributo e `ManaRegenCalcEvent`. +4 é um modificador de atributo, sem garantia de quatro unidades por tick.
- No Sauce, `AttributeEventHandler.<clinit>` @90–162 e `linkSchoolToAttribute` @4/19 vinculam Air, Water, Earth, Fire e Elemental aos mapas de defesa e poder. Em `getDefaultAttributeModifiers` as três subclasses chamam o pai @2. Se a escola é `ELEMENTAL`, gravam diretamente defesa e poder de Elemental e retornam. Nas híbridas percorrem as subescolas diretas, pulando `ELEMENTAL`. `LightArmorE` e `HeavyArmorE` escrevem @70/126 no ramo Elemental e @237/291/345 no laço. `MediumArmorE` escreve @70/124 e @235/289/341.
- Cada peça aplica `ADD_VALUE` ao grupo do próprio slot. Os IDs gerados por `ArsElemental.prefix` são `ars_elemental:elemental_weakness_armor_<tipo>`, `ars_elemental:elemental_defense_armor_<tipo>` e `ars_elemental:elemental_power_armor_<tipo>`. `ArmorSet.<clinit>` @0–27 usa Fire → Water, Water → Air, Earth → Fire, Air → Earth para a coluna mapeada. `getOrDefault` recorre a Elemental quando falta a chave. A peça isolada já gera os modificadores.

| Peso | Defesa por subescola | Defesa mapeada por subescola | Poder por subescola | Elemancer, defesa / poder de Elemental |
|---|---|---|---|---|
| Leve | +12,5 | −25 | +2 | +12,5 / +2 |
| Médio | +25 | −12,5 | +1 | +25 / +1 |
| Pesado | +50 | **+25** | +0,5 | +75 / +0,5 |

Quando defesa própria e mapeada recaem sobre o mesmo atributo, os IDs diferentes preservam ambas. Isso ocorre em Silt para Earth, em Lava para Fire, em Vapor para Water e em Tempest para Air. A soma nominal nesse atributo por peça é −12,5, +12,5 ou +75, conforme o peso. Exemplo em Silt leve, Air recebe +12,5, Earth recebe +12,5 e −25 e Fire recebe −25. Cinder e Mire têm destinos mapeados fora do par original. Quatro slots do mesmo conjunto multiplicam essas contribuições brutas por quatro. O valor de defesa demanda o consumidor de dano para produzir um resultado em combate.

## Slots, tiers e persistência

`ModItems.ArmorProp` @3–23 prepara pilha unitária épica com `DataComponentRegistry.ARMOR_PERKS`. `ArmorPerkHolder.<init>()` @0–21 inicia **tier 0 e zero perks**. `ElemancyArmor.getMinTier` @0 devolve 2 e `appendHoverText` @12–20 exibe 5 quando há holder. Nenhum desses retornos grava o tier. Uma receita pode entregar uma pilha com componentes diferentes dos padrões.

`ArsElemancy.setup` @6 agenda `lambda$setup$0`, que chama `ArsNouveauRegistry.postInit` @0 e daí `addPerkSlots`. O teste `ModList.isLoaded("allthearcanistgear")` @0–8 segue para @1022 na ausência do mod na lista de referência. O ramo alternativo está em @61–1009. `PerkRegistry.registerPerkProvider` @0–10 registra por item e substitui o valor daquela chave. `makePerkList` @0–7 repete a mesma grade para os tiers 0, 1, 2 e 3. Cada tríade indica os valores dos três slots, na ordem usada para inserir perks.

| Condição | Leve cabeça/pés | Leve torso/pernas | Médio, todos | Pesado cabeça/pés | Pesado torso/pernas |
|---|---|---|---|---|---|
| Lista de referência, sete famílias | 1/2/3 | 2/2/3 | 1/2/3 | 1/2/2 | 1/2/3 |
| Com All the Arcanist Gear, híbridas | 2/3/4 | 3/3/4 | 2/3/4 | 2/3/3 | 2/3/4 |
| Com All the Arcanist Gear, Elemancer | 3/4/5 | 4/4/5 | 3/4/5 | 3/4/4 | 3/4/5 |

- `PerkUtil.getPerkHolder` @1–7 lê `ARMOR_PERKS`. `ArmorPerkHolder.getSlotsForTier` @1–49 busca por item, devolve lista vazia sem registro e usa `List.get(tier)` @22 sem limitar o índice. Copia e ordena por `PerkSlot.value`. `IPerkHolder.getPerkInstances` @14–100 associa slots e perks por índice até o menor comprimento.
- Na mesa, `AlterationTile.addPerkStack` @4–71 exige holder, menos de três perks e espaço na grade. `getAvailableSlot` @14–49 usa a contagem como próximo índice. O item precisa ser `PerkItem` e passar `IPerk.validForSlot` @121. A mesa separa uma unidade @135 e inicia `newPerkTimer` em 40 @152–154 quando o contador era não positivo. `removeArmorStack` @60–85 grava `setPerks` e `setPerkTags` no componente.
- `AnimatedMagicArmor.inventoryTick` @11–52 verifica servidor, entidade viva e índices 36–39 para a rotina de reparo. @53–129 encaminha `ITickablePerk.tick`. Para as melhorias do Ars Nouveau, `ArmorUpgradeRecipe.doesReagentMatch` @4–48 requer tier atual igual ao destino menos um. `assemble` @32–52 altera o tier na cópia. Em `data/ars_nouveau/recipe/`, `first_armor_upgrade.json` define tier 1, 2 500 Source e dois `#c:rods/blaze`. `second_armor_upgrade.json` define tier 2, 5 000 Source, duas `#c:ender_pearls` e uma fruta do coro. As condições de outra receita precisam ser conferidas no seu próprio serializador.

## Desconto e amplificação por peça

- `ElemancyArmor.getManaDiscount` @2/5/8 usa `spell.unsafeList()`, delega a `IElementalArmor.getDiscount` @0–63 e aplica `Mth.ceil` uma vez por peça. O somatório em `double` acumula `0,2 × parte.getCastingCost()` uma vez por ocorrência aceita por `getSchool().isPartOfSchool(parte)`. `SpellSchool.isPartOfSchool` @0–63 testa a escola e as subescolas imediatas. Um glifo que satisfaz dois testes na mesma peça continua contribuindo uma vez.
- `ManaUtil.getPlayerDiscounts` @0–206 devolve zero para caster nulo e soma em inteiro os descontos dos acessórios, armadura e ferramenta. Por exemplo, uma parte elegível de custo 11 rende `ceil(2,2) = 3` por peça, total 12 com quatro peças. `Spell.getCost` @0–96 também pode usar `AbstractAugment.getCostForPart` com a parte anterior que não seja augment. Assim a soma da armadura pode divergir de um percentual fixo do custo final.
- Se a injeção do Sauce estiver ativa, `ManaDiscountMixin` @0–218 em `TAIL` também contabiliza para jogador que não seja `FakePlayer` a parcela inteira do atributo global e, por parte, `ceil(custo × min(1, soma dos atributos de desconto das escolas declaradas))`. `SpellResolver.getExpendedCost` @7/28/31 desconta, @33–50 publica `SpellCostCalcEvent$Post` e @56–66 retorna `max(0, custoAtual)`.
- `SpellStats$Builder.addItemsFromEntity` @7–105 inclui Curios e `getAllSlots`. `build` @46 e @94–143 chama `applyItemModifiers` por unidade de pilha e publica `SpellModifierEvent` @168. `IElementalArmor.applyItemModifiers` @1–22 soma **0,5 de amplificação** por peça compatível com a parte em avaliação. Quatro peças oferecem +2 nominais antes do evento. O efeito sobre duração, distância ou dano depende do consumidor da parte. Não duplicar esse acréscimo ao calcular poder por atributo ou bônus de foco.

Para reproduzir a base vanilla antes das transformações do modpack, use o [cliente oficial 1.21.1](https://piston-data.mojang.com/v1/objects/30c73b1c5da787909b2f73340419fdf13b9def88/client.jar) e [mapeamentos](https://piston-data.mojang.com/v1/objects/2244b6f072256667bcd9a73df124d6c58de77992/client.txt), com SHA-1 nos respectivos URLs. Em `javap -p -c -classpath client.jar csf 'csf$a' cxn 'cxn$b'`, os nomes correspondem a `ArmorItem`, `ArmorItem$Type`, `ItemAttributeModifiers` e `ItemAttributeModifiers$Entry`. Os offsets acima são decimais e locais ao método. A confirmação em servidor deve medir peça isolada e conjunto, troca de peso no mesmo slot, componente personalizado, alterações de tier e custo fracionário após os eventos.
