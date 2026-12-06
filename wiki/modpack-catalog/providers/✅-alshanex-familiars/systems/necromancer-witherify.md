# Necromancer Witherify

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `NecromancerPetEntity.registerGoals()V`, class SHA-256 `7dda952d7bd05bedfc5ea0d27691542f609d82e87618052603d0a5361e6728b8`, code SHA-256 `0032abad776ef558a50e9162020b11cfc2bd093d42c18f2dec38110229a01cc1`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@37–50 registra FamiliarGoals$WitherifyGoal(AbstractSpellCastingPet) prioridade 10, independente de UndeadChaosGoal prioridade 2. Sem corpo consumidor; não inferir conversão, efeito Wither, dano, tipo de alvo, condição/custo ou persistência pelo nome.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.
