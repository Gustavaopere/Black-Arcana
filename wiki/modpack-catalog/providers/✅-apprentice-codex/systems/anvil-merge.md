# Fusão de itens sem durabilidade

**Sistema compartilhado · chave documental** · `apprenticecodex:anvil_merge`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Regra da bigorna comum que combina encantamentos de dois exemplares elegíveis e calcula o custo.

## Ativação e consumidores

`NonDamageableAnvilMergeEvent.onAnvilUpdate(AnvilUpdateEvent)` obtém as duas entradas, nome e jogador. `NonDamageableAnvilMergeHelper.tryMergeSameItem` exige stacks não vazias do mesmo item participante de `NonDamageableAnvilMergeItem`, base sem desgaste e `supportsSameItemAnvilMerge`. O doador é recusado se tiver ajuste de calibração em algum slot ou pergaminho armazenado via `StoredSpellCalibrationImbueTarget`. Entre os consumidores estão Alchemist’s Flask, Mana Shield Charm e Enchanted Circlet.

A base é copiada. Para cada encantamento do doador, níveis iguais tentam subir um, níveis distintos usam o maior. O resultado fica limitado a `getMaxLevel`. `isAnvilMergeEnchantmentAllowed` e compatibilidade com os já acumulados decidem a inclusão. Havendo recusas sem qualquer encantamento aceito, o helper devolve nulo.

## Parâmetros e custos

Custo adicional igual à soma de `getAnvilCost × nível resultante` para os aceitos, mais um por conflito detectado e mais um para alteração ou remoção de nome. Sem custo adicional não produz proposta. Somam-se os dois `REPAIR_COST`. Só renomear limita a 39. Fora desse caso, valor ≥ 40 sem `instabuild` é recusado (comparações @552 e @563). O custo de material solicitado é 1. A penalidade futura toma o maior `REPAIR_COST` e aplica `AnvilMenu.calculateIncreasedRepairCost` salvo renomeação isolada.

## Autoria e ciclo de vida

`setOutput`, `setCost` e `setMaterialCost` configuram uma proposta do menu. O componente de custo e os encantamentos vão para a cópia. Somente a retirada efetiva pelo jogador confirma a transação. Sem dano, mana, área ou alvos de combate nesta operação.

## Contrato de integração

As regras do item e o evento do menu são observáveis. Não duplicar o merge em outra bigorna nem premiar Mastery pela atualização do resultado. Qualquer perk de custo precisaria preservar penalidades, recusa do doador e consumo nativo. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[NonDamageableAnvilMergeEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/NonDamageableAnvilMergeEvent.java) · `a6b2c26fc14163e2` · [NonDamageableAnvilMergeHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/NonDamageableAnvilMergeHelper.java) · `a8f39310d1ffb310` · [NonDamageableAnvilMergeItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/NonDamageableAnvilMergeItem.java) · `2ebf0ae8db208676`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.event.NonDamageableAnvilMergeEvent`

**NÃO VERIFICADO em jogo.** Combinar níveis iguais, conflitos parciais, doador com pergaminho e base com ajustes. Comparar renomeação com custos 39 e 40 e saída sem retirar o item.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
