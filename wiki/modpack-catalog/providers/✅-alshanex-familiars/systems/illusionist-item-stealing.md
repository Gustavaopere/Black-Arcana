# Illusionist Item Stealing

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `IllusionistPetEntity.registerGoals()V`, class SHA-256 `203cf5a066ebbb3c95eccc2d5ce1f7607e13dbdb9e36d8d583d325d5ea4f0c2e`, code SHA-256 `47b78521ac070fcb4560c422f929baa05b962fa730cee1bba6b7734b72f64222`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@29–44 registra FamiliarGoals$StealItemsWhenNotWatchedGoal(AbstractSpellCastingPet,double) com argumento 3,0, prioridade 3. Independente do DecoyGoal prioridade 2. Sem prova de unidade do double, alvo, inventário, cooldown, chance, aquisição ou destinação; o consumidor pertence à FamiliarsLib 2.1 e precisa de replay. Não supor furto sempre bem-sucedido.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.
