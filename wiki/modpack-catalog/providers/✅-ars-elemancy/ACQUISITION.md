# Ars Elemancy 1.18.3 — obtenção dos equipamentos

A unidade de consulta é o ID de saída. Os 250 JSON de `data/ars_elemancy/recipe/` produzem 105 itens. Há 249 receitas distintas ao comparar os JSON normalizados. A diferença é explicada por `lava_hood_1`. Contar nomes de arquivos como itens ocultaria a troca de resultado.

| Saída | Rotas | Source por operação | Condição relevante |
| --- | ---: | ---: | --- |
| 7 essências | 7 | 3.000 | Imbuement Chamber, insumo central e pedestais |
| 7 focos | 9 | 0 | Enchanting Apparatus, essência e par de focos. Sem cópia do estado do reagente |
| 7 braceletes | 18 | 7.000 | Enchanting Apparatus, cópia dos componentes do reagente |
| 84 peças | 216 | 7.000 | Upgrade, peça central com tier 2. O resultado preserva o patch do reagente e reinicia o dano |

Os custos são valores dos dados distribuídos. A resolução do servidor após recarga de datapacks é soberana. Source é do processo de fabricação. Não há custo de mana de cast, entidade-alvo, projétil ou recarga pessoal decorrente da receita.

## Rotas que exigem atenção

- `elemancer_focus` admite os pares Lava + Tempest, Vapor + Silt e Cinder + Mire. Cada par representa uma receita alternativa. Não são seis focos simultâneos.
- `lava_hood_1` é igual a `lava_hat_1` e produz `lava_hat`. O chapéu médio tem três entradas físicas. Só `lava_hood_2` produz o capuz leve. Um validador deve ler a saída de cada JSON antes de agrupar.
- Para `cinder_boots_2`, o tipo é `ars_elemancy:armor_upgrade` com `keepNbtOfReagent=true`. Nas 215 demais rotas de armadura o tipo é `sauce:armor_upgrade`. Ambos chegam ao serializer de Sauce. O comportamento de cópia vem do construtor e do método de montagem. A presença literal desse campo não é o critério.
- Nos pares invertidos, a peça central fornece o estado a copiar. Trocar o centro pelo item do pedestal pode alterar o resultado efetivo mesmo quando o ID de saída coincide. Nas peças de Water, distinguir o prefixo `aqua_` do identificador `water_bangle`.

## Essências e pedestais

Em Ars Nouveau 5.14.0, `IPedestalMachine.pedestalList` @9–95 percorre o cubo fechado ao redor da máquina e coleta `ArcanePedestalTile`. O raio por eixo é 1 em `ImbuementTile.getNearbyPedestals` @5–10 e 3 em `EnchantingApparatusTile.pedestalList` @5–10. As caixas têm 3³ e 7³ posições respectivamente. São volumes de busca de blocos. `ImbuementRecipe.matches` @6–23 verifica centro e itens de pedestal via `EnchantingApparatusRecipe.doItemsMatch` @12–64, incluindo tamanho e `RecipeMatcher.findMatches`.

`ImbuementTile.tick` @318–449 espera 20 ticks na falha de correspondência e inicializa o contador de produção em 100 quando encontra a receita. No servidor, nos múltiplos de 20 do tempo do mundo, se o saldo fica abaixo do custo e a máquina aceita Source, @450–664 consulta `SourceUtil.takeSourceMultiple` com raio 2 e quantidade `min(200, custo)`. O retorno não nulo leva a `addSource(200)` @552. O caminho nulo soma 10 @642. `AbstractSourceMachine.addSource` @2–7 encaminha saldo + delta ao setter. Com contador esgotado e saldo suficiente, @664–706 monta o resultado central e desconta o custo. Esse trecho não retira explicitamente os itens dos pedestais. Os 100 ticks não garantem duração total com saldo baixo.

## Aparato e upgrades

`ModRegistry.<clinit>` @261–284 associa tipo e serializer locais. `ArsNouveauRegistry.postInit` @6–18 e o homônimo em Sauce @17–29 incluem os tipos na consulta de encantamento. `ElementalArmorRecipe$Serializer.lambda$static$1` @0–109 lê reagente, saída, itens de pedestal, Source e tier com padrão 3. Os upgrades empacotados omitem o tier. `ElementalArmorRecipe.matches` @4–40 exige `ArmorPerkHolder.getTier() == tier − 1` no catalisador antes do teste comum. `getType` e `getSerializer` devolvem os registros de Sauce.

`ArsNouveauAPI.getEnchantingApparatusRecipes` @13–86 reúne receitas por tipo. `IEnchantingRecipe.getRecipe` @4–50 seleciona a primeira compatível. Para custo positivo, `EnchantingApparatusTile.craftingPossible` @145–184 consulta Source no raio 10. `attemptCraft` @12–58 solicita a retirada com partículas, descarta o retorno @55 e marca a operação ativa. Não inferir atomicidade dessa sequência. `tick` @331–418 revalida a receita, usa o limiar de 210 ticks, monta a saída e limpa itens. `clearItems` @64–81 considera o remanescente para `APPARATUS_PRESERVES`.

`EnchantingApparatusRecipe.assemble` @4–49 copia o resultado, aplica o patch de componentes da pilha central quando habilitado e reinicia o dano se presente. `ElementalArmorRecipe.<init>` @6–7 ativa a cópia e `assemble` @3–34 reaplica o patch não vazio e reinicia o dano. Não há promoção explícita de tier nesse trecho. Para Mastery, a seleção da receita e a tentativa de débito não comprovam entrega. Verificar o resultado no servidor uma única vez e preservar as decisões do provider.

## Validação futura

Comparar no servidor os dois nomes de chapéu de Lava, as três alternativas do foco Elemancer, os dois serializers de Cinder, tier 1/2/3 e a inversão do reagente com componentes distintos. Observar saldo, dano, slots, itens remanescentes e recarga de datapack. `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.


## Localização das rotas

[Catálogo de produtos](EQUIPMENT-CATALOG.md) · [Verificação dos recursos](EXACT-BINARY-EQUIPMENT-1.18.3.md). Todas as fichas registram os JSON do produto, com centro, pedestais e Source. O gerador `AEApparatusProvider` cobre explicitamente armaduras médias. Os recursos de produção também incluem leves e pesadas. O comentário sobre receita de Mark of Mastery no fonte não insere tal produção no JAR.
