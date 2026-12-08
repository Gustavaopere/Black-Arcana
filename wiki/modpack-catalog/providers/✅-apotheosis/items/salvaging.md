# Salvaging

- Identidade: `apotheosis:salvaging` / Salvaging Table; 28 receitas geradas + 1 integração condicional
- Provider: Apotheosis 8.9.0; Minecraft 1.21.1 / NeoForge; fonte `7dd7cec26830074f1745529eb8f1f533092733d0`.
- Artefato anteriormente documentado: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; modlist publicada ainda declara 8.8.0. Não há nova equivalência binária ou confirmação da instalação.
- Contrato estático Nível 2; `NO_MUTATION`; hook `NOT_VERIFIED`; QA física `NOT_TESTED`.

## Comportamento e targeting

Ação de inventário, não dano ou magia. SalvagingMenu possui 12 slots de entrada, máximo 1 por slot, e 6 de saída do tile. `clickMenuButton(Player,int):boolean` id 0 chama salvageAll, toca três sons. `salvageAll():void` percorre entradas, calcula getSalvageResults, limpa cada slot e tenta inserir outputs nos seis slots; excedente retorna ao inventário de ServerPlayer ou é dropado se morto/desconectado. O slot é limpo mesmo se não houver saída; não garantir retorno mínimo além das receitas válidas. removed limpa o inventário de entrada no servidor. A saída é persistida no NBT output do tile.

`findMatch(Level,ItemStack)` consulta todas as receitas compatíveis, não apenas a primeira. AffixItemIngredient.test exige pelo menos um afixo, holder de raridade vinculado e identidade do holder igual à receita. GemIngredient.test exige holder vinculado, pureza efetiva igual e lista de gemas opcional; stock usa qualquer gema daquela pureza. Outras receitas são ingredientes específicos de materiais. Um equipamento que satisfaça receitas de afixo e material pode acumular resultados. Nenhum alvo vivo, alcance ofensivo, duração, XP, mana ou cooldown explícito.

## Parâmetros e fórmula

OutputData: stack, min_count 0..99, max_count 1..99 (codec não valida relação min<=max). Para item damageable e maxDamage>0, teto = max(min, Math.round(max * (maxDamage-damageValue) / maxDamage)); operandos da divisão são inteiros em Java (truncamento antes de round). Para maxDamage<=0 registra aviso e usa intervalo original. Para não damageable não escala. `getSalvageCount(OutputData,ItemStack,RandomSource):int` usa nextInt(min,teto+1), intervalo inclusivo; getBestPossibleSalvageResults usa teto. Cada output copia stack e substitui count. Nenhuma garantia de retorno se mínimo 0. Consome a entrada; não presumir devolução de gemas encaixadas.

| Receita / categoria | Material de saída | min..max antes de durabilidade |
|---|---|---|
| affix common/uncommon/rare/epic/mythic | respectivamente mysterious_scrap_metal/timeworn_fabric/luminous_crystal_shard/arcane_sands/godforged_pearl | 1..4 cada |
| gem cracked/chipped/flawed/normal/flawless/perfect | gem_dust | respectivamente 1..2 / 1..3 / 2..4 / 3..5 / 4..7 / 5..10 |
| horse armor leather/iron/golden/diamond | leather/iron_ingot/gold_ingot/diamond | 3..8 |
| wolf armor | armadillo_scute | 1..3 |
| wooden/stone/gold/iron/diamond tools | oak_planks/cobblestone/gold_ingot/iron_ingot/diamond | 0..1 |
| netherite tools | netherite_scrap | 0..2 |
| leather/chain/gold/iron/diamond armor | leather/chain/gold_ingot/iron_ingot/diamond | 1..3 |
| netherite armor | netherite_scrap | 0..2 |
| compressed iron armor (condicional pneumaticcraft) | leather e pneumaticcraft:ingot_iron_compressed | 0..2 e 1..3 |

As duas primeiras linhas usam materiais apotheosis; outras saídas sem namespace indicado são minecraft. Os conjuntos tools incluem espada, picareta, machado, pá e enxada; armor inclui capacete, peitoral, calça e botas. A receita pneumaticcraft exige mod_loaded, não comprova presença na instalação.

## Produtor, consumidores e integração

ApothRecipeProvider.addAffixSalvaging/addGemSalvaging/addOtherSalvaging; SalvagingRecipe.matches(SingleRecipeInput,Level):boolean, SalvagingMenu.getSalvageResults(Level,ItemStack):List<ItemStack>, SalvagingTableTile.SalvagingItemHandler. Automação: slot 0 virtual de entrada, slots 1..6 de saída; insertItem calcula saídas aleatórias inclusive em simulate, simula capacidade (skipSlots), retorna stack original se não couber; se execução real, insere resultados e retorna copyWithCount(count-1) quando completa. A própria implementação assume outputs sem repetição de item para pré-checagem; não há rollback explícito de inserção parcial inesperada. Não tratar simulate como leitura pura nem repetir geração/consumo. Autoridade do menu/handler nativo; não interceptar para duplicação de drops, nem escrever NBT sem homologação. Fronteiras de consulta são receitas, parâmetros e resultados já calculados; não há hook mutador aprovado.

## Validação

Fonte pinada, datagen integral dos 28 registros gerados, amostras JSON e integração condicional lida; tabela de caminhos/blobs em [EVIDENCE-8.9.0-GEM-CUTTING-SALVAGING.md](../EVIDENCE-8.9.0-GEM-CUTTING-SALVAGING.md). Variações de receitas agrupadas por ação comum, sem inflar universo com 29 fichas de mesma semântica. QA física não realizada; configuração/data carregados no pack permanecem não verificados.

## Versão declarada 8.8.0 — contrato estático ativo

141/141 receitas geradas iguais, incluindo 28 de salvaging; classes de menu, tile, recipe e ingredientes invariantes. Receita condicional compressed_iron_armor 8.8.0 confirmada blob 5fb83bf516d1617d6aa62a98f6e4fbab87e3b7f2. Registro da mesa e serializer SALVAGING confirmado; condição pneumaticcraft não presumida.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
