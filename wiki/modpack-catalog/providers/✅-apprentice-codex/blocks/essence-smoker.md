# Essence Smoker

**`apprenticecodex:essence_smoker`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.essence_smoker`). Interpretação funcional em português — transforma até oito unidades de materiais com um catalisador e guarda experiência para a coleta.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/essence_smoker.json` produz 1 por operação. Padrão `A A/FEF/DCD` com A = `minecraft:amethyst_shard`, C = `minecraft:campfire`, D = `minecraft:polished_deepslate`, E = `irons_spellbooks:arcane_essence`, F = `#minecraft:wooden_fences`.

Na mão principal, `EssenceSmoker.useItemOn` insere primeiro uma unidade de catalisador aceito no slot 0 e depois uma unidade de material compatível por uso nos slots 1–8. Rejeita outra pilha igual ao catalisador, lotação e pares sem receita. O cliente antecipa a interação. O servidor reduz a mão apenas após inserção, salvo `instabuild`. Antes de acender, sem item, devolve o último material e só depois o catalisador. Isqueiro solicita `ignite` e perde um de durabilidade somente no sucesso fora de `instabuild`. [Catch Flame](../fire/catch-flame.md) também chama `ignite` após suas guardas de proteção.

`canIgnite` exige catalisador, ao menos um material e receita para todos os ocupados, sem processamento nem resultado pendente. O prazo é tempo do mundo +1200 ticks. Interação fica bloqueada durante o processo. O servidor repara prazo futuro anômalo e, ao atingir o tempo, chama `finishProcessing`. Acumula dois pontos de XP por unidade de entrada (até 16 no lote regular), transforma cada slot, consome o catalisador e marca conclusão. A quantidade de saída é `max(1, contagem do material) × contagem do modelo`. Tanto essa quantidade quanto a XP acumulada saturam em 2147483647. Se a consulta final não achar receita ou produto, conserva cópia do material nesse slot.

### Receitas e entrega

`RecipeRegistry.ESSENCE_SMOKER_RECIPE_TYPE` usa `apprenticecodex:essence_smoker`. Vale a primeira receita compatível após `ProcessingRecipeDenylist` (lista `essenceSmokerRecipeDenylist` vazia por padrão). Há cache por RecipeManager e por catalisador. A consulta com o mesmo catalisador pode reutilizar a lista anterior ao reload. As dez receitas em `data/apprenticecodex/recipe/essence_smoker/` dão uma unidade por material.

| Receita | Catalisador | Material | Produto |
|---|---|---|---|
| `blaze_bonemeal_to_gunpowder` | `minecraft:blaze_powder` | `minecraft:bone_meal` | `minecraft:gunpowder` |
| `infuse_charcoal_to_arcane_cinder` | `irons_spellbooks:cinder_essence` | `minecraft:charcoal` | `apprenticecodex:arcane_cinder` |
| `infuse_cinder_to_netherite` | `irons_spellbooks:cinder_essence` | `minecraft:netherite_ingot` | `apprenticecodex:emberstained_netherite_ingot` |
| `infuse_coal_to_arcane_cinder` | `irons_spellbooks:cinder_essence` | `minecraft:coal` | `apprenticecodex:arcane_cinder` |
| `infuse_scroll_to_diamond` | `irons_spellbooks:scroll` | `minecraft:diamond` | `apprenticecodex:spellstained_diamond` |
| `infuse_scroll_to_ingot` | `irons_spellbooks:scroll` | `irons_spellbooks:arcane_ingot` | `apprenticecodex:spellstained_arcane_ingot` |
| `purify_potato` | `irons_spellbooks:divine_pearl` | `minecraft:poisonous_potato` | `minecraft:potato` |
| `purify_rotten_flesh_to_leather` | `irons_spellbooks:divine_pearl` | `minecraft:rotten_flesh` | `minecraft:leather` |
| `taint_eye` | `irons_spellbooks:blood_vial` | `minecraft:spider_eye` | `minecraft:fermented_spider_eye` |
| `taint_potato` | `irons_spellbooks:blood_vial` | `minecraft:potato` | `minecraft:poisonous_potato` |

Na coleta manual do lote concluído, entrega no inventário ou solta excedente. Com saída não vazia solicita `ExperienceOrb.award` na posição do coletor e zera a XP guardada. Não vincula ao autor da ignição. A automação lateral insere catalisador pelas faces horizontais e materiais por cima, um por slot, e só extrai resultado por baixo. Drenar tudo libera a máquina e preserva XP para coleta manual posterior. Simulação do `IItemHandler` não altera pilhas.

Persistem `Catalyst`, `Materials` com Slot, `Processing`, `Completed`, `ProcessFinishGameTime` e `StoredExperience` na entidade, replicados por atualização de bloco. A quebra inclui catalisador ainda presente e materiais ou produtos correntes nos drops. Não há concessão de XP nessa rotina.

Dano, alvo vivo, nível de magia, mana, recarga, duração de status e projétil próprios são N/A nesta operação de inventário.

## Interoperabilidade

A API de receitas controla o modelo de saída. Uma perk de rendimento ou experiência teria de separar `resolveProcessedResult` de `accumulateProcessingExperience`. Para Mastery considerar uma conclusão por lote com autoria demonstrada, sem somar XP de coletas automáticas anteriores ao cast de ignição. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [EssenceSmoker](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/essencesmoker/EssenceSmoker.java) · `useItemOn(ItemStack, BlockState, Level, BlockPos, Player, InteractionHand, BlockHitResult)` · 167 → `ignite`, 188 → `damageIgniter`, 248 → `setCatalyst`, 420 → `addMaterial`.
- [EssenceSmokerBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/essencesmoker/EssenceSmokerBlockEntity.java) · `finishProcessing()` · 9 → `accumulateProcessingExperience`, 30 → `transformMaterialsToResults`, 37 → `setCatalystInternal`.
- [EssenceSmokerBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/essencesmoker/EssenceSmokerBlockEntity.java) · `resolveProcessedResult(ItemStack)` · 6 → `findMatchingRecipe`, 79 → `setCount`.
- [EssenceSmokerBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/essencesmoker/EssenceSmokerBlockEntity.java) · `awardStoredExperience(Player)` · 37 → `award`.

Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Conferir lote misto, reload de receita, retirada parcial por funil, retomada e coleta por terceiro.
