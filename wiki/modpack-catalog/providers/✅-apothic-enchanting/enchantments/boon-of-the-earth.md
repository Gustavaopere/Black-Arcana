# Boon of the Earth

**Dossiê técnico estático — 11/12/2026.** `technical_perk_dossier: 1`; taxonomia `enchantment`; escopo **N2 de identidade e mecânica delimitadas abaixo**. Mutação por perk `NOT_VERIFIED / CONDITIONED`; QA físico `NOT_TESTED`. **+0 spells e +0 novas identidades**: detalha encantamento já pertencente ao inventário do provider.

## Identidade, versão e dados padrão

Provider **Apothic Enchanting**, `mod_id=apothic_enchanting`; registry **`apothic_enchanting:boon_of_the_earth`**, nome de exibição separado do ID. JAR **`ApothicEnchanting-1.21.1-1.6.2.jar`**, versão 1.6.2/MC 1.21.1/NeoForge; inventário histórico e publicação com SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, SHA-256 **`652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6`**, 5.415.666 bytes, CurseForge **1063926/8797650**. Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`**. Registro/chave em `dev.shadowsoffire.apothic_enchanting.Ench.Enchantments`; efeito **`apothic_enchanting:earths_boon`**. [Chaves][keys], [recurso exato][resource].

O recurso `data/apothic_enchanting/enchantment/boon_of_the_earth.json` tem SHA-256 **`b726d2ad136fad0994f1d27b15ff173cfe6bde9c97abef6714fa94dd95c4fb59`** e bytes iguais entre o JAR consultado e o resource gerado do pin. As âncoras de bytecode abaixo foram conferidas no JAR; não equivalem a executar o modpack ou provar reprodutibilidade integral do build. [Escopo comum](../EXACT-1.6.2-N2-SCOPE.md) · [manifesto de evidência](../EXACT-1.6.2-N2-EVIDENCE.json). Prosa é factual/parafraseada; não importa código, assets ou traduções upstream.

| Campo do JSON padrão | Valor |
|---|---|
| Nível máximo / peso | 5 / 1 |
| Custo mínimo de seleção no nível L | 55+25×(L−1) |
| Custo máximo de seleção | 200+0×(L−1) |
| Anvil cost | 10 |
| Itens suportados / slots declarados | `#minecraft:pickaxes` / `mainhand` |

Esses custos são metadados de enchanting/anvil, **não mana, dano, cooldown ou débito por proc**. Tags/JSONs e limites efetivos carregados podem mudar por datapack/config; nível máximo padrão não prova um cap universal dos comandos/modifiers. O resource do provider inclui este ID em `minecraft:non_treasure`; isso não garante uma rota Survival nem a rolagem final de um item. [Dados][resource], [tag][non-treasure].

## Evento, chance e tabelas

`ApothEnchEvents#blockDrops(BlockDropsEvent)` roda em **HIGH** e chama `enchantments.components.BoonComponent#provideBenefits`. Retorna se breaker é null ou tool vazio. Percorre **todos** os encantamentos do tool do evento; para cada component EARTHS_BOON, percorre suas entries na ordem e usa somente a **primeira** cujo HolderSet contém o bloco quebrado. Não exige Player, creative/sneak, tag de ferramenta adicional ou dano a entidade. O slot/support do JSON é o contrato de aplicação padrão, não uma nova condição lida no handler. [Listener][event], [consumidor][boon].

| Ordem / bloco alvo padrão | Chance por evento no nível L | Chance L1→L5 | Loot table |
|---|---|---|---|
|1 / #minecraft:deepslate_ore_replaceables | .015×L | 1.5→7.5% |apothic_enchanting:boon_deepslate_drops |
|2 / #minecraft:stone_ore_replaceables | .01×L | 1→5% |apothic_enchanting:boon_stone_drops |
|3 / #minecraft:base_stone_nether | .01×L | 1→5% |apothic_enchanting:boon_netherrack_drops |

Chance vem de lista conditional/value effects, initial0; teste literal **`level.random.nextFloat()<=chance`**, sem clamp0..1. Quando tags sobrepõem, não soma suas chances. LootTable.EMPTY registra erro e interrompe aquela lista; não escolhe um segundo fallback. Sucesso gera os itens da tabela e os acrescenta **à lista de drops do evento**, com posição de algum drop já existente ou centro do bloco. Não substitui bloco por ore, não remove os drops normais nem dá item diretamente ao inventário. Retorno/destino final é do pipeline do evento/host. [Cálculo][boon].

`boonContext(ServerLevel,tool,breaker,origin,state)` inclui ORIGIN, TOOL, THIS_ENTITY e BLOCK_STATE e cria contexto ADVANCEMENT_LOCATION, não um cast. A avaliação de chance recebe explicitamente L; condições de loot não recebem um ENCHANTMENT_LEVEL específico por esse builder. A rolagem de chance usa RNG do level; os itens são solicitados ao LootContext/tabela, não a um seed por jogador/cast próprio. [Contexto][context].

As três tabelas exatas distinguem Silk Touch da ferramenta e possuem funções Fortune/binomial e entradas Placebo `stack_entry`; contagens resultantes dependem desses consumidores. Defaults documentados, sem prometer que toda chance bem-sucedida gera item:

| Tabela | Famílias de saída | Condição extra relevante |
|---|---|---|
|stone| Sem Silk: raw_copper/raw_iron/coal/raw_gold/lapis_lazuli/diamond; com Silk: ores correspondentes. |Pool adicional de emerald/emerald_ore em bioma #minecraft:is_mountain e Y≥32; inclui entrada vazia. |
|deepslate| Sem Silk: raw_iron/raw_gold/redstone/lapis_lazuli/diamond; com Silk: deepslate ores correspondentes. |Pool adicional redstone/diamond ou suas ores em Y≤−48; inclui entrada vazia. |
|netherrack| Sem Silk: quartz/raw_gold/glowstone_dust/ancient_debris; com Silk: nether_quartz_ore/nether_gold_ore/glowstone/ancient_debris. |Pool adicional de ancient_debris em 12≤Y≤18, com peso 3 contra vazio 97. |

Não presumir probabilidade final de ore/quantidade pela chance do enchant: cada tabela tem suas pools/weights, min/max, Fortune e condições. Resource/datapack efetivo pode substituir esses dados; física/codec Placebo 9.9.2 não foi executado nesta ficha. [Stone][loot-stone], [deepslate][loot-deep], [Nether][loot-nether].

## Limites, integração e autoria

| Eixo | Contrato e possibilidade de perk |
|---|---|
| Custo / nível / repetição | Sem custo adicional de mana/HP/cooldown próprio; ferramenta e quebra mantêm desgaste/custos nativos. Cada BlockDropsEvent elegível pode tentar de novo, inclusive de quebra indireta. Sem ledger “uma vez por mina/árvore”. |
| Target / alcance | Um estado de bloco e tool já fornecidos pelo evento; não faz scan, LOS ou seleção radial. Range de aquisição/efeito **N/A ao handler**. |
| Dano / geometria | Nenhum dano/heal/projétil/summon ou alteração de hitbox; ItemEntity de loot não é projétil ofensivo. **N/A** para escola/raio/cone. |
| Mutabilidade | **B / evento e data effect** reais; chance/targets/loot_table são dados globais. Setter de chance por perk/player e interface de loot terminal segura **NOT_VERIFIED / CONDITIONED**. |
| Deduplicação / mundo | Quebra→drops nativos→itens extras do provider. Não fazer segunda rolagem ou settlement Black Arcana nem atribuir cada ItemEntity a novo cast. WorldEffectPolicy não é automaticamente hook desse evento externo. |

Assinatura ocupada: loot bônus por mineração de tags de substrato, dependente de nível/tabela/tool. Não equivale a transmutação de terreno. Apothic possui o proc, registries externos/host o loot e equipamento; RPG possui somente progressão contratada e Black Arcana mantém seu runtime.

## Validação N2 e QA delimitada

JSON e três recursos de loot confrontados com o JAR. `provideBenefits` tem guards **@1 breaker/@8 tool**; `lambda$provideBenefits$2` confere table EMPTY **@98**, contexto **@145**, processValue **@159**, RNG **@175** e getRandomItems **@235**; `ApothEnchEvents#blockDrops` chama handler **@1** com anotação HIGH. [Selo](../EXACT-1.6.2-N2-EVIDENCE.json). N2 estático deste fluxo é verificável sem teste físico; permanecem QA de Silk/Fortune/alturas/biomas, tags sobrepostas/tabela ausente, ferramenta fora de supported_items, evento cancelado/modificado por outro mod, inventário/fakeplayer/Chainsaw e Placebo stack_entry. Não certifica aquisição Survival ou automação de loot por perk.

[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L352-L365
[effects]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L261-L315
[non-treasure]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L1-L23
[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/boon_of_the_earth.json#L1-L75
[event]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L273-L276
[boon]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/components/BoonComponent.java#L37-L91
[context]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/components/BoonComponent.java#L94-L108
[loot-stone]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/loot_table/boon_stone_drops.json#L1-L377
[loot-deep]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/loot_table/boon_deepslate_drops.json#L1-L375
[loot-nether]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/loot_table/boon_netherrack_drops.json#L1-L229
