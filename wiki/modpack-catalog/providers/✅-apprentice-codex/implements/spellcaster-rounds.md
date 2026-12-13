# Spellcaster Rounds — recursos de conjuração

**Economia compartilhada de itens mágicos** · `apprenticecodex:rapid_spellcaster_round` · `apprenticecodex:basic_spellcaster_round` · `apprenticecodex:arcane_spellcaster_round` · `apprenticecodex:advanced_spellcaster_round` · `apprenticecodex:spell_dominator_round` · `apprenticecodex:multi_purpose_spell_round` · `apprenticecodex:fullauto_spell_casting_round`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Um sistema de estoque e restituição por cast. Os IDs de insumos e vazios são componentes do mesmo ciclo. Dano, alvo, área, velocidade, nível e duração próprios são N/A porque o efeito vem da magia paga.

## Ativação e consumidores

`SpellGunCastEvent.countAvailableAmmo` soma itens do tipo exato em bolsas acessíveis, inventário principal e mão secundária. `hasAmmo` exige soma positiva para um primeiro cast normal, inclusive com conservação garantida. Não há reserva nessa consulta. O consumidor `consumeAmmo` procura nessa ordem, reduz **uma** unidade na primeira origem válida e só então tenta devolver uma unidade vazia. No JAR, o ramo privado de `consumeAmmo` chama `consumeAmmoFromAccessiblePouches` em `@2` e `tryGiveEmptyCasing` resolve `getEmptyCasingItem` em `@19`. Se o recurso desapareceu entre a consulta e o evento, esse método de retorno `void` termina sem débito e sem reverter o efeito.

Os sete pares abaixo usam o namespace `apprenticecodex` e a associação explícita em `ItemRegistry`. A quantidade é a saída de cada JSON de `recipe/spellcaster_workbench/<id>` e de sua variante `_recycle`. A classificação de raridade vem de `SpellData.getRarity()` da stack, antes do nível ajustado do jogador.

| ID consumido | ID devolvido sob condição | Consumidor | Saída da bancada |
|---|---|---|---:|
| `rapid_spellcaster_round` | `empty_rapid_spellcaster_casing` | Iron | 16 |
| `basic_spellcaster_round` | `empty_basic_spellcaster_casing` | Gold até Epic inclusive | 12 |
| `arcane_spellcaster_round` | `empty_arcane_spellcaster_casing` | Gold acima de Epic | 10 |
| `advanced_spellcaster_round` | `empty_advanced_spellcaster_casing` | Copper e Diamond até Epic inclusive | 12 |
| `spell_dominator_round` | `empty_spell_dominator_casing` | Copper e Diamond acima de Epic, Malignant sempre | 10 |
| `multi_purpose_spell_round` | `empty_multi_purpose_spell_casing` | Multipurpose | 16 |
| `fullauto_spell_casting_round` | `empty_fullauto_spell_casting_casing` | Fullauto | 24 |

Há ainda a receita `recipe/rapid_spellcaster_round.json` com saída 12 e sete sequências em `recipe/create/sequenced_assembly/`, uma por ID consumível, cada qual com `loops=1` e uma saída sem `count` explícito. `arcane_propellant_charge`, `spell_bullet_head`, `spell_bullet_mold`, `spell_casing_mold` e `incomplete_spellcaster_round` são materiais `RoundIncompleteMaterialItem`, com aviso adicional sem Create. Não são aceitos como pagamento pelos sete consumidores. Os sete vazios têm fornecedor de retorno nulo. Disponibilidade efetiva das receitas depende do carregamento de Create e dos datapacks.

## Parâmetros e custos

Em `SpellOnCastEvent` de servidor, criativo e recast já identificado pulam o débito. `SpellgunAmmoConsumption.consumeChance` atualiza o capuz e lê `p = clamp(apprenticecodex:spellgun_ammo_conservation, 0, 1)`. Apesar do nome, é a chance **de consumir**. Base 1. `shouldSkip` conserva sempre se `p ≤ 0`, nunca se `p = 1`, ou quando `nextDouble() ≥ p` nos demais casos. O capuz Magi Agent aplica `ADD_MULTIPLIED_TOTAL` com contribuição `−ammoNoConsumeChance`, padrão 0,5 em [0,1]. Sem outros modificadores resulta `p=0,5`. A opção `skipStaffrifleManaCostWhenAmmoNotConsumed` começa verdadeira e afeta o custo de Fullauto quando essa conservação sucede.

Após o débito, `EmptyCasingReturnPolicy.shouldReturnEmptyCasing` testa `nextFloat() < q`, com `q=0,9` se `SpellcasterAmmoPouch.isEquippedBy`, senão `0,2`. Bolsa somente acessível e bolsa equipada são condições distintas. O retorno vai para as bolsas acessíveis, depois inventário e por fim a sobra cai no mundo. Mantidas as condições, o retorno por cast elegível com saldo disponível tem probabilidade nominal `p × q`.

## Autoria e ciclo de vida

O servidor altera o inventário do jogador que conjurou. O modificador transitório do capuz é atualizado também em `PlayerTickEvent.Post`, login, respawn e troca de dimensão. O estoque persiste nas stacks e nos recipientes nativos. O HUD é uma projeção. O sorteio ou a queda do vazio não introduzem outro cast.

## Contrato de integração

Candidatos para perks são o atributo registrado e a política de retorno. `SpellOnCastEvent` é observável, `tryGiveEmptyCasing` é ponto interno. Contabilizar o débito real uma vez por ação impede duplicidade por transferência, efeito secundário ou captura da sobra. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SpellGunCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellGunCastEvent.java) · `e06ea1be5cd04647` · [SpellcasterRoundItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/SpellcasterRoundItem.java) · `b167256490571c71` · [RoundIncompleteMaterialItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/RoundIncompleteMaterialItem.java) · `3fb5fc890d76d4e7` · [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) · `c1ffe791d657174b` · [SpellgunAmmoConsumption](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellgunAmmoConsumption.java) · `4fd34bbf50429716` · [ApprenticeAttributeRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ApprenticeAttributeRegistry.java) · `aa600c91a694e8b8` · [EmptyCasingReturnPolicy](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/ammo/EmptyCasingReturnPolicy.java) · `85b3743087c81801` · [MagicArmorServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagicArmorServerConfig.java) · `6b98b20214b3b767` · [SpellcasterAmmoPouch](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellcasterammopouch/SpellcasterAmmoPouch.java) · `85617353f4fe8fb1`

- `data/apprenticecodex/recipe/rapid_spellcaster_round.json` · SHA-256 `ffc696f18b262970a5581ae86a61a3017034c3724fc67fb3e6e67763ee37f5af`
- `data/apprenticecodex/recipe/create/sequenced_assembly/fullauto_spell_casting_round.json` · SHA-256 `36463be3a27fd8653296619b4d2b959f3263cb42a596d04f378bee4cf6b80b8a`
- `data/apprenticecodex/recipe/spellcaster_workbench/advanced_spellcaster_round_recycle.json` · SHA-256 `2bb95987aa413973050f7dda86c7ad52008ecea06037a69f31f14606368f2aba`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.spellgun.SpellGunCastEvent`

**NÃO VERIFICADO em jogo.** Usar os cenários de `SpellgunAmmoConsumptionGameTests` como roteiro ainda sem resultado local. Cobrir `p=0/1`, capuz, bolsa equipada versus acessível, inventário cheio e troca de slot entre início e efeito.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
