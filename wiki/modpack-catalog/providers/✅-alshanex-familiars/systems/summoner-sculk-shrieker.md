# Summoner Sculk Shrieker

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `SummonerPetEntity.registerGoals()V`, class SHA-256 `2dee019a76d06e5d6bfadf83a3106b1114fc94c597b9002f838f99e7678bdb05`, code SHA-256 `880057cb2165d50a1ec99996a944b352fd0370d414b8bde4cf4b73ebc3a32d23`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@10–30 registra FamiliarGoals$DisableSculkShriekerGoal(AbstractSpellCastingPet,Supplier,int) prioridade 3, supplier via invokedynamic e argumento 10. Não inferir alcance ou unidade do inteiro, efeito em bloco, supressão de Warden, permissões ou consumo. O corpo do goal e o fornecedor devem ser confirmados antes da certificação.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.
