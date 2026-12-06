# Cleric Support

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `ClericPetEntity.registerGoals()V`, class SHA-256 `34199d69981a9ab9ebb27a85da0b5762bbb16bf6a02cdf6bce93eec00e467b67`, code SHA-256 `6170c4ae835cf69e274ebd67c0bccca290ee8af50ecdb32be90e4bf6651b2775`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@4–14 obtém listas CLERIC_HEALING_SPELLS e CLERIC_BUFFING_SPELLS; @19–44 registra WizardSupportGoal prioridade 2, speed 1,25, argumentos de intervalo 100 e 180, setSpells com duas listas. @48–49 registra ataque na prioridade 2 em separado. @86–119 cria supportTargetSelector, FindSupportableTargetGoal prioridade 0, argumento boolean true e predicado via invokedynamic. Falta consumidor WizardSupportGoal, predicado, classe literal do alvo, tick e fórmula de nível/custo. Não tratar como cura de valor fixo nem dois casts por tick.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.
