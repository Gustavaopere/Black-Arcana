# Alchemy Brewer

**`apprenticecodex:alchemy_brewer`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.alchemy_brewer`). Interpretação funcional em português — prepara doses de poção por receita e abastece caldeirões próximos em um ciclo independente.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/alchemy_brewer.json` produz 1 por operação. Padrão `BMA/SSS/FWF` com A = `minecraft:amethyst_cluster`, B = `minecraft:decorated_pot`, F = `#minecraft:wooden_fences`, M = `irons_spellbooks:magic_cloth`, S = `#minecraft:wooden_slabs`, W = `minecraft:water_bucket`.

`AlchemyBrewer.useWithoutItem` abre o menu por posição para ServerPlayer. O botão 0 válido alterna `autoBrewing` (inicialmente falso) no servidor e zera a espera. Há 12 posições. A 0 recebe garrafa vazia ou `AbstractPotionFlaskItem` com espaço, 1–10 aceitam ingredientes das receitas carregadas e 11 é saída. O handler lateral aceita inserções válidas e só permite extração da saída por baixo. Lado nulo não fornece handler.

### Escolha e processamento

Em `serverTick`, após o abastecimento de água, o bloco avança um trabalho em curso, tenta envasar a cada 10 ticks e calcula o próximo candidato. É preciso tanque vazio, nenhum trabalho e poção final registrada. O par base e ingrediente pode dividir uma pilha com duas unidades. Para cada par o modificador é opcional e usa apenas saldo livre. Vence o menor índice de slot seguido de maior prioridade e menor ID textual. Entre pares vale, em ordem crescente, o menor slot do par, o maior slot, o negativo da prioridade base e o ID textual da receita base. A prévia não consome. Com modo automático ativo e candidato estável por 20 ticks incluindo o primeiro, `reserveAndStart` reconta e extrai uma unidade por papel. Mudar materiais reinicia a espera. Desligar o modo não interrompe trabalho reservado. Ao atingir `totalTicks`, `finishJob` substitui a reserva pelo líquido no tanque.

Os tipos `apprenticecodex:alchemy_brewer` e `apprenticecodex:alchemy_brewer_modifier` usam `RecipeRegistry`. O construtor de `AlchemyBrewerRecipe` exige 250–1000 mB em múltiplos de 250 e 1–32767 ticks. Nos JSON em `data/apprenticecodex/recipe/alchemy_brewer/`, os seis pares se repetem com as tags de item `alchemy_brewer/fast_bases` (glow_lichen, 750 mB em 100 ticks) e `alchemy_brewer/high_efficiency_bases` (nether_wart, 1000 mB em 200 ticks). As 12 receitas e os 8 modificadores em `recipe/alchemy_brewer_modifier/` têm prioridade 0. IDs sem namespace na tabela pertencem a Minecraft. As variantes conservam tempo e volume.

| Ingrediente | Poção | Com redstone | Com glowstone_dust |
|---|---|---|---|
| magma_cream | fire_resistance | long_fire_resistance | — |
| glistering_melon_slice | healing | — | strong_healing |
| irons_spellbooks:arcane_essence | irons_spellbooks:instant_mana_one | — | irons_spellbooks:instant_mana_two |
| apprenticecodex:comfort_berries | apprenticecodex:meditation | apprenticecodex:long_meditation | apprenticecodex:strong_meditation |
| golden_carrot | night_vision | long_night_vision | — |
| sugar | swiftness | long_swiftness | strong_swiftness |

### Entrega e água

O tanque armazena até 1000 mB. `extractTankPotion` exige o ID correto e retira o mínimo entre pedido e estoque, ambos arredondados para baixo a doses inteiras de 250 mB. A mão principal pode retirar uma garrafa ou preencher todas as doses compatíveis que caibam no frasco. O cliente antecipa sucesso. O servidor exige débito integral para entregar o item. Automaticamente entra uma dose por tentativa, com validação da poção e de `canAcceptRepresentativeForAutomaticFill`. O frasco parcial fica na entrada. Garrafa ou frasco cheio requer saída livre ou pilha idêntica com espaço. A [Atelier Station](atelier-station.md) também pode retirar líquido. A máquina não aplica os efeitos de ingestão.

O ciclo de água independe da receita e do tanque. Redstone vizinha suspende esse ciclo. `AlchemyBrewerServerConfig` fornece `waterSupplyIntervalTicks` = 20 (10–2147483647), fase igual a `floorMod(Long.hashCode(pos.asLong()), intervalo)` comparada ao tempo do mundo módulo intervalo. `AlchemyBrewerWaterSupply.trySupply` busca no cubo inclusivo ±2, exclui a origem e chunks ausentes, prefere menor distância quadrática e desempata por Y, Z, X. Só tenta o primeiro elegível. Caldeirão vazio ou de água incompleto recebe +1 nível (configurável 0–3, teto 3). O de alquimista de Iron's, vazio ou só com água abaixo de 1000 mB, recebe pedido de 250 mB (0–1000). Zero desativa o respectivo ramo. No vanilla a rotina retorna sucesso após solicitar a escrita sem conferir seu booleano. No de Iron's exige preenchimento positivo. O pacote visual `AlchemyBrewerWaterSupplyEffectPacket` alcança 48 blocos.

### Estado

Sem dono na entidade de bloco. Persistem `Inventory`, `AutoBrewing`, `TankPotion`, `TankAmountMb` limitado a 0–1000 e `ActiveJob` com IDs, resultado, volume, tempo e itens reservados. O carregamento exige IDs de base e resultado analisáveis e duração positiva, limita o progresso à duração e o volume a 250–1000. A reserva mantém a decisão anterior ao reload. Espera e contador de envase são transitórios. A prévia viaja na atualização do bloco e o menu usa sete valores. A remoção solta inventário e reserva, sem converter o tanque em itens.

Dano, alvo vivo, nível de magia, mana, recarga, duração de status e projétil próprios são N/A nesta operação de inventário.

## Interoperabilidade

A API de receitas e o IItemHandler expõem dados e transporte. Uma perk de rendimento teria de respeitar as unidades de `finishJob` e os consumidores de `extractTankPotion`. Contar no máximo um lote concluído, sem atribuir ao último visitante o preparo automático ou a retirada por terceiros. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [AlchemyBrewerBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/alchemybrewer/AlchemyBrewerBlockEntity.java) · `serverTick(Level, BlockPos, BlockState, AlchemyBrewerBlockEntity)` · 22 → `trySupplyWater`, 70 → `finishJob`, 103 → `fillContainer`, 110 → `findCandidate`, 190 → `reserveAndStart`.
- [AlchemyBrewerBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/alchemybrewer/AlchemyBrewerBlockEntity.java) · `reserveAndStart(AlchemyBrewerBlockEntity$Candidate)` · 112 → `extractItem`.
- [AlchemyBrewer](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/alchemybrewer/AlchemyBrewer.java) · `useItemOn(ItemStack, BlockState, Level, BlockPos, Player, InteractionHand, BlockHitResult)` · 119 → `extractTankPotion`, 144 → `setItemInHand`, 289 → `extractTankPotion`, 307 → `setItemInHand`.
- [AlchemyBrewerWaterSupply](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/alchemybrewer/AlchemyBrewerWaterSupply.java) · `supply(ServerLevel, BlockPos, AlchemyBrewerServerConfig$Values)` · 55 → `setBlockAndUpdate`, 132 → `setBlockAndUpdate`, 186 → `fillWater`.

Cenários de referência em `ApprenticeCodexAlchemyBrewerGameTests`. Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Reproduzir conflito de ingredientes, saída cheia, redstone, retomada de reserva e disputa com a estação.
