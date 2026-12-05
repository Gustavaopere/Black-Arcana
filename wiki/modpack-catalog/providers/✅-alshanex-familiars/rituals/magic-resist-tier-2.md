# Magic Resist Tier 2

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O altar transforma o consumível de tier 1 em **Magic Resist Essence**, nome usado pelo guia em inglês. A FamiliarsLib aplica o aumento de `SPELL_RESIST` depois, na interação com o familiar. [Relatório técnico do altar](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração ou valor verificado |
|---|---|
| ID da receita | `alshanex_familiars:ritual_recipes/magic_resist_tier_2` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `alshanex_familiars:magic_resist_tier_1` |
| Saída | `alshanex_familiars:magic_resist_tier_2`. O recurso declara só o ID e a contagem vem do codec de `ItemStack`. |
| Partícula da receita | `irons_spellbooks:unstable_ender` |
| SHA-256 do recurso | `cb6635b9812bfc828d52e474917ce55dd74b0fd28161a5c93e77be8a8daf2d04` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `minecraft:ghast_tear` | 1 | `true` |
| `irons_spellbooks:cinder_essence` | 1 | `true` |
| `minecraft:warped_fungus` | 1 | `true` |
| `irons_spellbooks:hogskin` | 1 | `true` |

## Montagem e duração

O núcleo consulta as quatro estátuas à mesma altura e a dois blocos, nas direções cardeais. Os quatro ingredientes distintos podem trocar de posição entre as estátuas. O matching trabalha sobre cópias das pilhas. O débito limpa os quatro periféricos.

A conclusão exige **100 ticks processados com a montagem válida**. Perder a validade reinicia o contador. `RitualCorePedestalEntity.completeRitual` solicita o débito periférico e instala no núcleo a pilha montada, substituindo o item central. O componente do consumível vem das propriedades padrão do item registrado. [Métodos e offsets do altar](../EXACT-5.1-RITUAL-ALTAR.md)

## Aplicação ao familiar

`ItemRegistry.<clinit> @1108–1119` registra o item com bootstrap 62 para `lambda$static$40`. A fábrica declara `RARE`, pilha de até 64 e o componente persistente e sincronizado `familiarslib:familiar_consumable` com tipo `SPELL_RESIST` e tier 2.

`AbstractSpellCastingPet.mobInteract` consulta o item na mão da interação em `@2`. A rota do familiar alojado verifica o dono do armazenamento em `@64` e chama o consumidor em `@87`. A rota em que o familiar está solto verifica o UUID do dono e chama o consumidor em `@352`. O alvo desse uso é o familiar com acesso de dono.

Para o acumulado `C` de `SPELL_RESIST`, o servidor exige **`C < 30`** e consulta `getMaxUsableTier`. O seletor parte do tier mais alto e procura um teto acima de `C`. Com os tetos stock de 15, 30 e 45, a condição do próprio tier 2 permite inclusive `C = 0`. No ramo aceito, o consumidor grava **`min(C + 5, 30)`**, reaplica os modificadores e só então reduz a pilha em uma unidade.

O sistema remove os modificadores de consumível anteriores por ID e, quando o atributo existe e o total final é positivo, instala o modificador permanente `familiarslib:consumable_spell_resist` com o total dividido por 100 e operação `ADD_MULTIPLIED_BASE`. Partindo de zero, uma aplicação produz o valor `0,05` para essa operação. O cache usa o UUID do familiar. O acumulado `consumableSpellResist` fica em `FamiliarConsumableData` nos dados persistentes da entidade. O carregamento restaura o acumulado e reaplica os modificadores.

## Consumidor no Iron’s e integração

No Iron’s 3.16.4, `DamageSources.applyDamage` usa a resistência de alvo vivo quando a fonte é `SpellDamageSource`. Depois de consultar o valor ajustado por `SpellDamageEvent`, multiplica por `2 − softCap(SPELL_RESIST × resistênciaDaEscola)` antes de solicitar `LivingEntity.hurt`. O fator escolar vale 1 quando não há escola ou atributo escolar disponível. `softCap(x)` retorna `x` até 1,5 e `2 − 0,25 / (x − 1)` acima disso. O efeito final depende da fonte, das condições de fogo amigo e do restante do pipeline de dano.

O craft e a aplicação do item têm custos e gatilhos próprios. A certificação cobre o altar manual e o fluxo nativo do consumível nos três JARs publicados. Automação, aceitação em jogo e integração executável com perks ficam pendentes. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Evidência histórica 4.0.3

O recurso tem os mesmos bytes nos dois publishers. Na 4.0.3, perder um periférico com o item central ainda elegível pausava o relógio, e o núcleo criava uma pilha a partir do item de saída. As rotas históricas de montagem e uso ficam nos relatórios da versão. [Consumíveis 4.0.3](../EXACT-4.0.3-REMAINING-RITUALS.md#consumíveis-de-familiar) · [Altar 4.0.3](../EXACT-4.0.3-ARCHMAGE-RITUAL.md)
