# Summoner Shard

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O altar usa um Sniffer Egg no núcleo e entrega um ovo com o tipo do familiar Summoner. A colocação e a tentativa de eclosão usam a cama de familiar. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/summoner_shard` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/summoner_shard.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg` com `familiarslib:familiar_type=alshanex_familiars:summoner_pet` |
| Contagem da saída | O recurso omite `count`. O núcleo instala a pilha montada pelo codec de `ItemStack`. |
| Partícula | `minecraft:sculk_charge_pop` |
| SHA-256 do JSON | `09b2f0fdcfabd4e41f0c8e564d78622b3c949d7036db7a85f16aee82b87dcb5b` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:ruined_book` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:eldritch_manuscript` | 1 | `true` |
| `minecraft:sculk_catalyst` | 1 | `true` |

## Altar manual

`RitualHelper.getSurroundingPedestals` consulta quatro estátuas no mesmo Y, a dois blocos do núcleo nas direções cardeais. Os quatro ingredientes podem trocar de posição. `RitualRecipeType.matches` testa a pilha central e as quantidades periféricas. No ramo de conclusão, `clearItemsFromPedestals` limpa as pilhas das quatro estátuas e `completeRitual` substitui o Sniffer Egg pelo ovo tipado.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a montagem válida**, cerca de 5 s a 20 TPS. A perda de validade zera o contador. O núcleo persiste a pilha, as flags e o contador em NBT. A partícula declarada pertence à apresentação do rito. [Métodos e posições](../EXACT-5.1-RITUAL-ALTAR.md)

## Ovo e autoria

`EntityRegistry.<clinit> @46–56` registra `summoner_pet` em `SUMMONER_PET`. O bootstrap em `@48` vincula `lambda$static$2`, cuja fábrica chama `SummonerPetEntity.<init>(EntityType, Level)` e usa `AbstractFlyingSpellCastingPet`. O builder declara categoria `MONSTER`, dimensões **1,0 × 1,0** e parâmetro bruto de rastreamento `64`.

`FamiliarEggItem.useOn` resolve o tipo e registra o UUID do jogador que coloca o ovo na cama. O prazo nominal é **6.000 ticks de tempo do mundo**, com verificação a cada 20 ticks processados. `FamiliarEggHatching.tick` exige dono online no mesmo nível e aplica os limites do registro de familiares. `hatchNew` define impostor falso, atribui o dono e solicita inserção no mundo. Uma rejeição posterior pelo registro pode devolver o ovo à cama. [Consumidor do ovo](../EXACT-5.1-RITUAL-ALTAR.md#autoria-integração-e-alcance-da-prova)

## Atributos e IA nativa

`CommonSetup.onAttributeCreate @39–54` vincula o builder a `SUMMONER_PET`. A entidade declara vida 20, dano de ataque 3, knockback de ataque 0, `FOLLOW_RANGE` 24, velocidade de movimento 0,25 e velocidade de voo aproximadamente 0,10. `getPreferredPowerAttribute` devolve `ELDRITCH_SPELL_POWER`.

A seleção comum lê as tags de ataque, defesa, movimento e suporte e encaminha as listas a `WizardAttackGoal.setSpells`. `SummonerPetEntity.createAttackGoal @73–92` configura **Summon Shadows** em `PetSpellRegistry.SUMMON_SHADOW`, com atraso de 200 a 400 ticks, nível 1 a 4 e condição de uso único. [Summon Shadows no JAR 5.1](../EXACT-5.1-SUMMON-SHADOWS.md)

A autoria da colocação pertence ao fluxo do ovo. A IA e as habilidades usam seus próprios métodos, com validação em combate em aberto. O certificado cobre o altar manual e a rota nativa do ovo. Automação, recarga e aceitação da entidade em multiplayer seguem pendentes. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Evidência histórica 4.0.3

A receita conserva seu ID. No publisher 4.0.3 `1171602/8675568`, com SHA-1 `e5051c2385a426d05bf203ba8081a23d891f6686`, o JSON de SHA-256 `ca75dd95ebc2c96bf71ee9fcb99177816fd790c7ba6ae7e27d7bb54c6ca30445` tinha Familiar Soul no centro, Arcane Essence no segundo periférico e `alshanex_familiars:summoner_shard` como saída. A perda de um periférico pausava o relógio enquanto o núcleo continuasse válido. `ItemRegistry.SUMMONER_RUNE` registrava `SummonerShard`. O uso em bloco via `AbstractRuneItem.useOn` da FamiliarsLib 1.7.1 reduzia uma unidade e chamava `SummonerShard.spawnFamiliar`, que definia impostor falso, posicionava no centro do bloco mais uma unidade em Y com yaw negado do jogador e solicitava inserção no nível. Os contratos antigos do item, do altar e da automação continuam documentados na versão histórica. [Rituais históricos](../EXACT-4.0.3-REMAINING-RITUALS.md) · [Altar histórico](../EXACT-4.0.3-ARCHMAGE-RITUAL.md)
