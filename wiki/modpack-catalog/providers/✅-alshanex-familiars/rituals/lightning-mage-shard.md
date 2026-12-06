# Lightning Mage Shard

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O ritual usa um Sniffer Egg no núcleo e entrega um ovo tipado de Lightning Mage. O uso posterior do ovo segue a rota de colocação e eclosão em uma cama de familiar. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/lightning_mage_shard` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/lightning_mage_shard.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg` com `familiarslib:familiar_type=alshanex_familiars:mage_pet` |
| Contagem da saída | O JSON omite `count`. O núcleo instala a pilha montada com a contagem do codec de `ItemStack`. |
| Partícula | `irons_spellbooks:electricity` |
| SHA-256 do JSON | `a06a8ee5b5bf7a99d0c90b41b14adc6e27902aed43619e75f613ab744304cce0` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:lightning_bottle` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:lightning_rune` | 1 | `true` |
| `minecraft:lightning_rod` | 1 | `true` |

## Execução no altar manual

`RitualHelper.getSurroundingPedestals` consulta quatro estátuas na mesma altura do núcleo, a dois blocos nas direções cardeais. Os quatro ingredientes distintos podem trocar de posição. `RitualRecipeType.matches` valida o núcleo e as quantidades periféricas em cópias das pilhas. Ao concluir, `clearItemsFromPedestals` limpa as quatro pilhas participantes, e `completeRitual` instala o ovo tipado no lugar do Sniffer Egg.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a receita válida**, cerca de 5 s a 20 TPS. A perda de validade zera o contador. O núcleo persiste a pilha central, as flags e o contador em NBT. A partícula de eletricidade pertence à apresentação do ritual. [Métodos, posições e reprodução](../EXACT-5.1-RITUAL-ALTAR.md)

## Ovo, autoria e integração

`EntityRegistry.<clinit> @14–24` vincula `mage_pet` a `MAGE_PET`. O bootstrap em `@16` aponta a `lambda$static$0`, cuja fábrica chama `MagePetEntity.<init>(EntityType, Level)`. O builder registra a categoria `MONSTER`, as dimensões **1,0 × 1,0** e o parâmetro bruto de rastreamento `64`. O construtor delega a `AbstractFlyingSpellCastingPet` e chama `setRandomImpostor @7`. O ramo de eclosão tipada usa `setIsImpostor(false) @105–109` antes de atribuir dono e solicitar inserção da entidade.

`FamiliarEggItem.useOn` resolve o tipo e registra o UUID do jogador que coloca o ovo na cama. A cama usa prazo nominal de **6.000 ticks de tempo do mundo** e verifica a tentativa a cada 20 ticks processados. `FamiliarEggHatching.tick` exige o dono online no mesmo nível e aplica os limites do registro de familiares. Uma rejeição posterior pelo registro pode devolver o ovo à cama. [Consumidor do ovo tipado](../EXACT-5.1-RITUAL-ALTAR.md#autoria-integração-e-alcance-da-prova)

`CommonSetup.onAttributeCreate @1–16` vincula `MagePetEntity.prepareAttributes` a `MAGE_PET`. O builder declara vida 20, dano de ataque 3, knockback de ataque 0, `FOLLOW_RANGE` 24, velocidade de voo 0,15 e velocidade de movimento 0,25. `getPreferredPowerAttribute` devolve `LIGHTNING_SPELL_POWER`. O compêndio apresenta o Lightning Mage como especialista em magia elétrica contra múltiplos alvos. A auditoria da magia documenta o slot de conjuração do familiar e o consumidor de Megido, incluindo os valores de alcance e dano. [Megido e seleção do familiar](../EXACT-5.1-MEGIDO.md)

O certificado cobre o altar manual e a rota nativa do ovo. O custo, o relógio, a posse e a execução de cada magia têm métodos próprios para integração. Automator, recarga, confirmação da inserção em multiplayer e comportamento de combate seguem em QA. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Evidência histórica

Na 4.0.3, o mesmo ID de receita usava Familiar Soul no núcleo e Arcane Essence no segundo requisito periférico. A saída era `alshanex_familiars:lightning_mage_shard`. A perda de um periférico pausava o contador com o centro ainda elegível. O item `MageShard`, registrado em `ItemRegistry.MAGE_RUNE`, estendia `AbstractRuneItem` da FamiliarsLib 1.7.1 e solicitava a criação direta do familiar no bloco clicado. O JSON histórico tem SHA-256 `476e89f5d13c4ce133435b11eb78e670a50db132e6ad67c00e3d423b2a8aff96`. [Rituais históricos](../EXACT-4.0.3-REMAINING-RITUALS.md) · [Altar histórico](../EXACT-4.0.3-ARCHMAGE-RITUAL.md)
